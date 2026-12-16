import contextlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SCRIPT = Path(__file__).resolve().with_name("convert_h5p.py")
SPEC = importlib.util.spec_from_file_location("convert_h5p", SCRIPT)
converter = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(converter)

URL = "https://tudelft.h5p.com/content/1292775929941797377/embed"
BLANKS = {
    "text": "<p>Check je resultaten.</p>",
    "questions": [r"<p>\( A = \) *78750* \(\rm{mm}^2\)</p><p>\( I \approx \) *10.93*</p>"],
    "behaviour": {"caseSensitive": True, "enableSolutionsButton": True},
    "media": {"disableImageZooming": False},
}
CHOICE = {
    "question": "<p>Waar?</p>",
    "answers": [
        {"correct": True, "text": "<div>Links</div>", "tipsAndFeedback": {}},
        {"correct": True, "text": "<div>Rechts</div>", "tipsAndFeedback": {}},
        {"correct": False, "text": "<div>Midden</div>",
         "tipsAndFeedback": {"chosenFeedback": "<div>Probeer opnieuw.</div>"}},
    ],
    "behaviour": {"type": "multi", "enableSolutionsButton": True},
}


class ConversionTests(unittest.TestCase):
    def test_blanks_use_math_and_preserve_answers_and_units(self):
        result = converter.convert("H5P.Blanks 1.14", BLANKS)
        self.assertIn("M[78750]\nM[10.93]", result)
        self.assertIn(
            "?\n- $A =$ {gap} $\\rm{mm}^2$\n- $I \\approx$ {gap}\n---",
            result,
        )
        self.assertIn(":showanswer:", result)

    def test_list_format_preserves_other_text_and_inline_gaps(self):
        data = {
            **BLANKS,
            "questions": [
                "<p>Context.</p><p>First: *1*</p><p>Second: *2*</p>"
                "<p>Then *3* and *4* together.</p><p>Final: *5*</p>"
            ],
        }
        result = converter.convert("H5P.Blanks 1.14", data)
        self.assertIn(
            "?\nContext.\n\n- First: {gap}\n- Second: {gap}\n\n"
            "Then {gap} and {gap} together.\n\nFinal: {gap}\n---",
            result,
        )
        self.assertIn("M[1]\nM[2]\nM[3]\nM[4]\nM[5]", result)

    def test_existing_list_items_are_not_nested(self):
        data = {**BLANKS, "questions": ["<p>- First: *1*</p><p>- Second: *2*</p>"]}
        result = converter.convert("H5P.Blanks 1.14", data)
        self.assertIn("?\n- First: {gap}\n\n- Second: {gap}\n---", result)

    def test_math_and_text_gaps_use_appropriate_answer_modes(self):
        data = {
            **BLANKS,
            "questions": ["<p>*-0.24* *0* *.50* *omhoog* *1,5*</p>"],
            "behaviour": {"caseSensitive": False},
        }
        result = converter.convert("H5P.Blanks 1.14", data)
        self.assertIn("M[-0.24]\nM[0]\nM[.50]\nTI[omhoog]\nTI[1,5]", result)

    def test_choice_preserves_multiple_correct_answers_and_feedback(self):
        result = converter.convert("H5P.MultiChoice 1.16", CHOICE)
        self.assertIn(":variant: multiple-select", result)
        self.assertIn("[x] Links\n[x] Rechts\n[ ] Midden\n> Probeer opnieuw.", result)

    def test_choice_preserves_multiline_feedback(self):
        choice = {**CHOICE, "answers": [
            {"correct": True, "text": "Ja", "tipsAndFeedback": {
                "chosenFeedback": "<div>Eerste.</div><div>Tweede.</div>"
            }}
        ]}
        result = converter.convert("H5P.MultiChoice 1.16", choice)
        self.assertIn("> Eerste.\n\nTweede.", result)

    def test_question_set_converts_nested_questions(self):
        data = {"questions": [
            {"library": "H5P.MultiChoice 1.16", "params": CHOICE},
            {"library": "H5P.MultiChoice 1.16", "params": CHOICE},
        ]}
        result = converter.convert("H5P.QuestionSet 1.21", data)
        self.assertEqual(result.count("```{question-multiple-choice-inline}"), 2)

    def test_unsupported_content_leaves_original_embed(self):
        source = f"Before\n```{{h5p}} {URL}\n```\nAfter\n"
        data = {**BLANKS, "questions": ["<p>*one/two*</p>"]}
        result, converted, errors = converter.convert_document(
            source, lambda url: ("H5P.Blanks 1.14", data)
        )
        self.assertEqual(result, source)
        self.assertFalse(converted)
        self.assertIn("alternatives", errors[0])

    def test_media_and_unselected_feedback_are_not_silently_dropped(self):
        with self.assertRaisesRegex(converter.ConversionError, "media"):
            converter.convert("H5P.Blanks 1.14", {**BLANKS, "media": {"type": {"path": "image.png"}}})
        choice = {**CHOICE, "answers": [
            {"correct": True, "text": "Ja", "tipsAndFeedback": {"notChosenFeedback": "Tip"}}
        ]}
        with self.assertRaisesRegex(converter.ConversionError, "unselected"):
            converter.convert("H5P.MultiChoice 1.16", choice)

    def test_invalid_source_data_is_reported(self):
        with self.assertRaisesRegex(converter.ConversionError, "settings or options"):
            converter.convert("H5P.MultiChoice 1.16", {**CHOICE, "answers": ["invalid"]})

    def test_crlf_and_indented_directive(self):
        source = f"  ```{{h5p}} {URL}\r\n  ```\r\n"
        result, converted, errors = converter.convert_document(
            source, lambda url: ("H5P.Blanks 1.14", BLANKS)
        )
        self.assertFalse(errors)
        self.assertEqual(converted, [URL])
        self.assertIn("\r\n  ```{question-short-answer-inline}\r\n", result)
        self.assertNotIn("\n", result.replace("\r\n", ""))

    def test_only_embed_replaces_exercise_with_standalone_question(self):
        source = f"Before\n:::::{{exercise}}\n\n```{{h5p}} {URL}\n```\n\n:::::\nAfter\n"
        result, converted, errors = converter.convert_document(
            source, lambda url: ("H5P.Blanks 1.14", BLANKS)
        )
        self.assertFalse(errors)
        self.assertEqual(converted, [URL])
        self.assertTrue(result.startswith("Before\n"))
        self.assertTrue(result.endswith("\nAfter\n"))
        self.assertIn("```{question-short-answer}\n", result)
        self.assertNotIn("{exercise}", result)
        self.assertNotIn("question-short-answer-inline", result)

    def test_wrapper_with_other_content_or_options_stays_inline(self):
        for before, after in [
            ("Prompt\n\n", ""),
            ("", "\n\nMore text"),
            (":label: example\n\n", ""),
        ]:
            with self.subTest(before=before, after=after):
                source = f":::::{{exercise}}\n{before}```{{h5p}} {URL}\n```{after}\n:::::\n"
                result, _, errors = converter.convert_document(
                    source, lambda url: ("H5P.Blanks 1.14", BLANKS)
                )
                self.assertFalse(errors)
                self.assertIn(":::::{exercise}", result)
                self.assertIn("```{question-short-answer-inline}", result)
                self.assertTrue(result.endswith("\n:::::\n"))

    def test_standalone_question_set_and_crlf(self):
        data = {"questions": [
            {"library": "H5P.MultiChoice 1.16", "params": CHOICE},
            {"library": "H5P.MultiChoice 1.16", "params": CHOICE},
        ]}
        source = f"  :::{{exercise}}\r\n\r\n  ```{{h5p}} {URL}\r\n  ```\r\n\r\n  :::\r\n"
        result, _, errors = converter.convert_document(
            source, lambda url: ("H5P.QuestionSet 1.21", data)
        )
        self.assertFalse(errors)
        self.assertEqual(result.count("  ```{question-multiple-choice}\r\n"), 2)
        self.assertNotIn("{exercise}", result)
        self.assertNotIn("\n", result.replace("\r\n", ""))

    def test_failed_standalone_conversion_preserves_wrapper(self):
        source = f":::::{{exercise}}\n\n```{{h5p}} {URL}\n```\n\n:::::\n"
        result, converted, errors = converter.convert_document(
            source, lambda url: ("H5P.Unsupported 1.0", {})
        )
        self.assertEqual(result, source)
        self.assertFalse(converted)
        self.assertTrue(errors)

    def test_partial_conversion_preview_and_write_preserve_failed_embed(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "chapter.md"
            unsupported_url = "https://tudelft.h5p.com/content/1292757750575012567/embed"
            failed = f":::::{{exercise}}\n\n```{{h5p}} {unsupported_url}\n```\n\n:::::"
            source = f"Before\n```{{h5p}} {URL}\n```\n\n{failed}\nAfter\n"
            path.write_text(source, encoding="utf-8")

            def fetch(url):
                if url == URL:
                    return "H5P.Blanks 1.14", BLANKS
                return "H5P.Unsupported 1.0", {}

            with patch.object(converter, "fetch_content", side_effect=fetch):
                with contextlib.redirect_stdout(io.StringIO()) as preview, contextlib.redirect_stderr(io.StringIO()) as errors:
                    self.assertEqual(converter.main([str(path)]), 1)
                self.assertIn("+M[78750]", preview.getvalue())
                self.assertIn(unsupported_url, errors.getvalue())
                self.assertEqual(path.read_text(encoding="utf-8"), source)
                with contextlib.redirect_stderr(io.StringIO()) as errors:
                    self.assertEqual(converter.main(["--write", str(path)]), 1)
                self.assertIn(unsupported_url, errors.getvalue())
            updated = path.read_text(encoding="utf-8")
            self.assertIn("M[78750]", updated)
            self.assertIn(failed, updated)
            self.assertTrue(updated.startswith("Before\n"))
            self.assertTrue(updated.endswith("\nAfter\n"))

    def test_failed_only_file_remains_unchanged(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "chapter.md"
            source = f"```{{h5p}} {URL}\n```\n"
            path.write_text(source, encoding="utf-8")
            with patch.object(converter, "fetch_content", return_value=("H5P.Unsupported 1.0", {})), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(converter.main(["--write", str(path)]), 1)
            self.assertEqual(path.read_text(encoding="utf-8"), source)

    def test_preview_and_write_preserve_surrounding_content(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "chapter.md"
            source = f"Before\n```{{h5p}} {URL}\n```\nAfter\n"
            path.write_text(source, encoding="utf-8")
            with patch.object(converter, "fetch_content", return_value=("H5P.Blanks 1.14", BLANKS)):
                with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()) as preview:
                    self.assertEqual(converter.main([str(path)]), 0)
                self.assertEqual(path.read_text(encoding="utf-8"), source)
                self.assertIn("+M[78750]", preview.getvalue())
                with contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(converter.main(["--write", str(path)]), 0)
            result = path.read_text(encoding="utf-8")
            self.assertTrue(result.startswith("Before\n"))
            self.assertTrue(result.endswith("\nAfter\n"))
            self.assertIn("M[78750]", result)


if __name__ == "__main__":
    unittest.main()
