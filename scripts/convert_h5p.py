#!/usr/bin/env python3
"""Convert supported H5P embeds in MyST Markdown to TeachBooks Questions."""

# The experimental converter reads public TU Delft H5P embeds and proposes
# TeachBooks Questions directives. Python 3 and internet access are required:
#
#   python scripts\convert_h5p.py book\shear\lesoefening1.md
#
# By default this prints a diff without changing the file. Add --write to
# update the specified files after reviewing the preview. Multiple Markdown
# files can be passed as arguments. If an embed cannot be converted, it is left
# unchanged and the reason is reported; other embeds are still converted. The
# command exits with a nonzero status if any conversion fails.
#
# The converter supports basic H5P Blanks, MultiChoice and QuestionSet content
# without embedded media; unsupported features are reported for manual work.
# An exercise containing only an H5P embed becomes standalone TeachBooks
# questions. Exercises with other content or options retain their wrapper and
# use inline questions.
#
# Blanks with unambiguous decimal numbers use M for mathematical matching;
# other blanks use text matching. Consecutive single-gap paragraphs are formatted
# as a list. The original answer values are retained without adding rounding
# tolerances. Manually check the values and rounding, and choose a tolerance
# where appropriate. Also review feedback, formatting and image references:
# H5P scoring, navigation, automatic checking and other interaction details
# are not necessarily reproduced. The generated comment retains the source URL
# for comparison.
#
# Run the tests with:
#   python -m unittest discover -s scripts -p "test_convert_h5p.py"

import argparse
import difflib
import json
import re
import sys
from html.parser import HTMLParser
from itertools import groupby
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen


EMBED = re.compile(
    r"(?m)^(?P<indent> {0,3})```{h5p}[ \t]+"
    r"(?P<url>https://tudelft\.h5p\.com/content/[0-9]+/embed)"
    r"[ \t]*\r?\n(?P=indent)```[ \t]*(?=\r?$)"
)
LIBRARY = re.compile(r"^(H5P\.[A-Za-z]+) (\d+)\.(\d+)$")
SUPPORTED = {
    "H5P.Blanks": (1, 14),
    "H5P.MultiChoice": (1, 16),
    "H5P.QuestionSet": (1, 21),
}
INLINE = re.compile(r"\\\(.*?\\\)|\\\[.*?\\\]|\*([^*]*)\*", re.DOTALL)
NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)")


class ConversionError(Exception):
    """Content cannot be safely converted."""


class SimpleHTML(HTMLParser):
    """Render the simple paragraph markup used by supported H5P content."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if attrs:
            raise ConversionError(f"HTML attributes on <{tag}> require manual conversion")
        if tag in ("p", "div"):
            self.parts.append("\n\n")
        elif tag == "br":
            self.parts.append("\n")
        else:
            raise ConversionError(f"unsupported HTML element <{tag}>")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag not in ("p", "div", "br"):
            raise ConversionError(f"unsupported HTML element </{tag}>")

    def handle_data(self, data):
        self.parts.append(data)

    def handle_comment(self, data):
        raise ConversionError(f"HTML comment ({len(data)} characters) requires manual conversion")


def plain_html(value):
    if not isinstance(value, str):
        raise ConversionError("expected HTML text")
    parser = SimpleHTML()
    parser.feed(value)
    parser.close()
    text = re.sub(r"\n{3,}", "\n\n", "".join(parser.parts)).strip()
    if "```" in text or "{gap}" in text or any(
        line.strip() in ("---", "^^^", "?") for line in text.splitlines()
    ):
        raise ConversionError("text contains a Markdown directive delimiter")
    return text


def math_to_myst(text):
    def replace(match):
        value = match.group()
        if value.startswith(r"\("):
            return "$" + value[2:-2].strip() + "$"
        if value.startswith(r"\["):
            return "$$" + value[2:-2].strip() + "$$"
        return value

    return INLINE.sub(replace, text)


def check_media(data):
    media = data.get("media") or {}
    if not isinstance(media, dict) or any(
        value for key, value in media.items() if key != "disableImageZooming"
    ):
        raise ConversionError("embedded media requires manual conversion")


def check_overall_feedback(data):
    feedback = data.get("overallFeedback") or []
    if isinstance(feedback, dict):
        feedback = [feedback]
    if not isinstance(feedback, list) or not all(isinstance(item, dict) for item in feedback):
        raise ConversionError("invalid score-based feedback")
    if any(item.get("feedback") for item in feedback):
        raise ConversionError("score-based feedback requires manual conversion")


def directive(kind, options, body):
    option_text = "".join(f":{name}: {value}\n" if value else f":{name}:\n"
                          for name, value in options)
    return f"```{{{kind}}}\n{option_text}\n{body}\n```"


def format_gap_structure(text):
    def is_gap_paragraph(paragraph):
        return (
            paragraph.count("{gap}") == 1
            and "\n" not in paragraph
            and not re.match(r"\s*(?:[-+*]\s|[0-9]+[.)]\s|>|#{1,6}\s|\$\$)", paragraph)
        )

    sections = []
    for is_gap, paragraphs in groupby(text.split("\n\n"), key=is_gap_paragraph):
        paragraphs = list(paragraphs)
        if is_gap and len(paragraphs) > 1:
            sections.append("\n".join(f"- {paragraph}" for paragraph in paragraphs))
        else:
            sections.extend(paragraphs)
    return "\n\n".join(sections)


def convert_blanks(data, standalone=False):
    check_media(data)
    check_overall_feedback(data)
    behaviour = data.get("behaviour") or {}
    if not isinstance(behaviour, dict):
        raise ConversionError("invalid fill-in-the-blanks settings")
    if behaviour.get("acceptSpellingErrors"):
        raise ConversionError("fuzzy answer checking requires manual conversion")
    questions = data.get("questions")
    if not isinstance(questions, list) or not questions:
        raise ConversionError("missing fill-in-the-blanks questions")
    text = "\n\n".join(plain_html(question) for question in questions)
    answers = []
    rendered = []
    position = 0
    for match in INLINE.finditer(text):
        before = text[position:match.start()]
        if "*" in before:
            raise ConversionError("unmatched or unsupported asterisk in question")
        rendered.append(before)
        token = match.group()
        if token.startswith(r"\(") or token.startswith(r"\["):
            rendered.append(math_to_myst(token))
        else:
            answer = match.group(1)
            if not answer or not re.fullmatch(r"[\w .,+\-]+", answer):
                raise ConversionError("unsupported blank answer, alternatives, or hint")
            if NUMBER.fullmatch(answer.strip()):
                mode = "M"
                answer = answer.strip()
            else:
                mode = "T" if behaviour.get("caseSensitive") else "TI"
            answers.append(f"{mode}[{answer}]")
            rendered.append("{gap}")
        position = match.end()
    if "*" in text[position:]:
        raise ConversionError("unmatched or unsupported asterisk in question")
    rendered.append(text[position:])
    if not answers:
        raise ConversionError("no fill-in-the-blanks answers found")
    prompt = math_to_myst(plain_html(data.get("text", "")))
    body = (prompt + "\n\n" if prompt else "") + "---\n"
    body += "\n".join(answers) + "\n^^^\n?\n" + format_gap_structure("".join(rendered)) + "\n---"
    options = [("variant", "gaps")]
    if behaviour.get("enableSolutionsButton"):
        options.append(("showanswer", ""))
    name = "question-short-answer" if standalone else "question-short-answer-inline"
    return directive(name, options, body)


def convert_multiple_choice(data, standalone=False):
    check_media(data)
    check_overall_feedback(data)
    question = math_to_myst(plain_html(data.get("question", "")))
    answers = data.get("answers")
    if not question or not isinstance(answers, list) or not answers:
        raise ConversionError("missing multiple-choice question or options")
    behaviour = data.get("behaviour") or {}
    if not isinstance(behaviour, dict) or not all(isinstance(answer, dict) for answer in answers):
        raise ConversionError("invalid multiple-choice settings or options")
    kind = behaviour.get("type", "auto")
    if kind not in ("auto", "single", "multi"):
        raise ConversionError(f"unsupported multiple-choice mode: {kind}")
    correct = sum(answer.get("correct") is True for answer in answers)
    if not correct or (kind == "single" and correct != 1):
        raise ConversionError("invalid number of correct multiple-choice answers")
    variant = "multiple-select" if kind == "multi" or (kind == "auto" and correct > 1) else "single-select"
    options = [("variant", variant), ("columns", "1")]
    if behaviour.get("enableSolutionsButton"):
        options.append(("showanswer", ""))
    lines = []
    for answer in answers:
        if not isinstance(answer.get("correct"), bool):
            raise ConversionError("missing option correctness")
        feedback = answer.get("tipsAndFeedback") or {}
        if not isinstance(feedback, dict):
            raise ConversionError("invalid multiple-choice feedback")
        if feedback.get("tip") or feedback.get("notChosenFeedback"):
            raise ConversionError("option tips or unselected feedback require manual conversion")
        text = math_to_myst(plain_html(answer.get("text", "")))
        if not text or "\n" in text:
            raise ConversionError("empty or multiline answer option")
        lines.append(("[x] " if answer["correct"] else "[ ] ") + text)
        chosen = math_to_myst(plain_html(feedback.get("chosenFeedback", "")))
        if chosen:
            feedback_lines = chosen.splitlines()
            lines.append("> " + feedback_lines[0])
            for line in feedback_lines[1:]:
                if line.startswith(("[x]", "[ ]", ">", "&")):
                    line = " " + line
                lines.append(line)
    body = question + "\n\n---\n" + "\n".join(lines) + "\n---"
    name = "question-multiple-choice" if standalone else "question-multiple-choice-inline"
    return directive(name, options, body)


def convert(library, data, standalone=False):
    match = LIBRARY.fullmatch(library)
    if not match or SUPPORTED.get(match.group(1)) != (int(match.group(2)), int(match.group(3))):
        raise ConversionError(f"unsupported H5P library: {library}")
    if not isinstance(data, dict):
        raise ConversionError("invalid H5P content")
    kind = match.group(1)
    if kind == "H5P.Blanks":
        return convert_blanks(data, standalone)
    if kind == "H5P.MultiChoice":
        return convert_multiple_choice(data, standalone)
    intro = data.get("introPage") or {}
    if not isinstance(intro, dict):
        raise ConversionError("invalid question set introduction")
    if data.get("randomQuestions") or intro.get("showIntroPage"):
        raise ConversionError("randomized or introductory question sets require manual conversion")
    questions = data.get("questions")
    if not isinstance(questions, list) or not questions:
        raise ConversionError("empty question set")
    if not all(isinstance(question, dict) for question in questions):
        raise ConversionError("invalid question in question set")
    return "\n\n".join(
        convert(question["library"], question["params"], standalone) for question in questions
    )


def fetch_content(url):
    request = Request(url, headers={"User-Agent": "CTB1310 H5P converter"})
    with urlopen(request, timeout=30) as response:
        page = response.read().decode("utf-8")
    match = re.search(r"\bH5PIntegration\s*=\s*", page)
    if not match:
        raise ConversionError("H5PIntegration not found in embed")
    integration, _ = json.JSONDecoder().raw_decode(page, match.end())
    if not isinstance(integration, dict):
        raise ConversionError("invalid H5PIntegration data")
    contents = integration.get("contents", {})
    if not isinstance(contents, dict) or len(contents) != 1:
        raise ConversionError("expected exactly one H5P content item")
    item = next(iter(contents.values()))
    if not isinstance(item, dict):
        raise ConversionError("invalid H5P content item")
    return item["library"], json.loads(item["jsonContent"])


def convert_document(text, fetch=None):
    if fetch is None:
        fetch = fetch_content
    errors = []
    converted = []

    replacements = []
    for match in EMBED.finditer(text):
        url = match.group("url")
        opening = re.search(
            r"(?m)^(?P<indent> {0,3})(?P<fence>:{3,})\{exercise\}[ \t]*\r?\n"
            r"(?:[ \t]*\r?\n)*\Z",
            text[:match.start()],
        )
        closing = re.match(
            r"\r?\n(?:[ \t]*\r?\n)*(?P<indent> {0,3})(?P<fence>:{3,})[ \t]*(?=\r?$)",
            text[match.end():],
            re.MULTILINE,
        )
        standalone = bool(
            opening and closing
            and opening.group("indent") == match.group("indent") == closing.group("indent")
            and opening.group("fence") == closing.group("fence")
        )
        try:
            library, data = fetch(url)
            result = convert(library, data, standalone)
        except (ConversionError, URLError, OSError, ValueError, KeyError, TypeError) as error:
            errors.append(f"{url}: {error}")
            continue
        converted.append(url)
        newline = "\r\n" if "\r\n" in match.group() else "\n"
        indent = match.group("indent")
        result = f"<!-- Converted from {url}; review before publishing. -->\n" + result
        result = newline.join(indent + line if line else "" for line in result.split("\n"))
        if standalone and opening is not None and closing is not None:
            start = opening.start()
            end = match.end() + closing.end()
        else:
            start, end = match.span()
        replacements.append((start, end, result))

    for start, end, result in reversed(replacements):
        text = text[:start] + result + text[end:]
    return text, converted, errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="MyST Markdown files to process")
    parser.add_argument("--write", action="store_true", help="write changes (default: show diff only)")
    args = parser.parse_args(argv)
    failed = False
    for path in args.files:
        try:
            with path.open(encoding="utf-8", newline="") as file:
                original = file.read()
            updated, converted, errors = convert_document(original)
            for error in errors:
                print(f"{path}: {error}", file=sys.stderr)
            if errors:
                failed = True
                print(f"{path}: {len(errors)} embed(s) could not be converted and were left unchanged",
                      file=sys.stderr)
            if converted:
                print(f"{path}: {len(converted)} embed(s) converted; review answers, rounding, "
                      "formatting, scoring and interaction before publishing", file=sys.stderr)
                if args.write:
                    with path.open("w", encoding="utf-8", newline="") as file:
                        file.write(updated)
                else:
                    sys.stdout.writelines(difflib.unified_diff(
                        original.splitlines(keepends=True),
                        updated.splitlines(keepends=True),
                        fromfile=str(path), tofile=str(path),
                    ))
            elif not errors:
                print(f"{path}: no supported H5P embed directives found", file=sys.stderr)
        except OSError as error:
            failed = True
            print(f"{path}: {error}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
