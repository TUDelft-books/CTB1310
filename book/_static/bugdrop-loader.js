(function () {
  if (window.__ctb1310BugDropLoader) return;
  window.__ctb1310BugDropLoader = true;

  var feedbackIconUrl = new URL("icon_bugdrop.png", document.currentScript.src).href;
  var stylesheetUrl = new URL("bugdrop.css", document.currentScript.src).href;
  var flows = {};
  var categories = [
    {
      id: "bug",
      label: "Fout",
      description: "Er klopt iets niet in het boek.",
      detailLabel: "Wat klopt er niet?",
      detailPlaceholder: "Beschrijf wat er misging en wat u had verwacht."
    },
    {
      id: "feature",
      label: "Suggestie",
      description: "Ik heb een idee om het boek te verbeteren.",
      detailLabel: "Wat zou u willen verbeteren?",
      detailPlaceholder: "Beschrijf uw idee en waarom het zou helpen."
    }
  ];
  var FEEDBACK_SVG =
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="1em" height="1em" ' +
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" ' +
    'aria-hidden="true" class="bugdrop-feedback-icon">' +
    '<path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>' +
    '<line x1="12" y1="7" x2="12" y2="11"/><line x1="12" y1="14" x2="12.01" y2="14"/></svg>';

  function registerFlows() {
    categories.forEach(function (category) {
      ["light", "dark"].forEach(function (theme) {
        flows[category.id + "-" + theme] = window.BugDrop.registerFlow({
          configVersion: 1,
          id: "ctb1310-feedback-" + category.id + "-" + theme,
          presentation: { kind: "modal" },
          appearance: { theme: theme, accentColor: "#0076a3" },
          content: {
            successTitle: "Feedback verstuurd!",
            successMessage: "Uw feedback is succesvol verstuurd.",
            cancelLabel: "Annuleren"
          },
          forms: [{
            id: "report",
            title: "Feedback versturen: " + category.label,
            fields: [
              { id: "title", type: "shortText", label: "Titel", required: true, maxLength: 256,
                placeholder: "Beschrijf kort uw feedback" },
              { id: "location", type: "shortText", label: "Locatie op deze pagina",
                placeholder: "Bijvoorbeeld oefening 2, figuur 3 of een paragraaf",
                helpText: "De link naar deze pagina wordt automatisch meegestuurd." },
              { id: "description", type: "longText", label: category.detailLabel, required: true,
                rows: 5, maxLength: 5000, placeholder: category.detailPlaceholder,
                helpText: "Uw feedback en bijlagen worden openbaar op GitHub. Deel geen persoonlijke gegevens." },
              { id: "attachments", type: "attachments", label: "Bijlagen",
                helpText: "Optioneel: maximaal 5 afbeeldingen, pdf's of video's van 5 MB per bestand." }
            ]
          }],
          screens: [{ id: "report", type: "form", form: "report", continueLabel: "Versturen" }],
          issue: {
            classification: category.id,
            title: "{{report.title}}",
            sections: [
              { heading: "Locatie op de pagina", answer: "report.location", omitWhenEmpty: true },
              { heading: "Omschrijving", answer: "report.description", omitWhenEmpty: true }
            ]
          },
          evidence: { attachments: "report.attachments" }
        });
      });
    });
  }

  function createCategoryDialog() {
    var dialog = document.createElement("dialog");
    dialog.className = "bugdrop-dialog bugdrop-category-dialog";
    dialog.setAttribute("aria-labelledby", "bugdrop-category-title");
    dialog.innerHTML =
      '<form method="dialog">' +
      '<h2 id="bugdrop-category-title">Feedback versturen</h2>' +
      '<p>Kies eerst waarover u feedback wilt geven.</p>' +
      '<fieldset><legend>Categorie</legend><div class="bugdrop-category-options"></div></fieldset>' +
      '<div class="bugdrop-dialog-actions">' +
      '<button type="button" class="bugdrop-category-cancel">Annuleren</button>' +
      '<button type="submit" class="bugdrop-category-continue">Doorgaan</button></div></form>';

    var options = dialog.querySelector(".bugdrop-category-options");
    categories.forEach(function (category, index) {
      var label = document.createElement("label");
      var option = document.createElement("input");
      var text = document.createElement("span");
      var title = document.createElement("strong");
      var description = document.createElement("span");
      option.type = "radio";
      option.name = "bugdrop-category";
      option.value = category.id;
      option.checked = index === 0;
      title.textContent = category.label;
      description.textContent = category.description;
      text.appendChild(title);
      text.appendChild(description);
      label.appendChild(option);
      label.appendChild(text);
      options.appendChild(label);
    });
    dialog.querySelector(".bugdrop-category-cancel").addEventListener("click", function () {
      dialog.close();
    });
    dialog.addEventListener("keydown", closeDialogOnEscape);
    dialog.querySelector("form").addEventListener("submit", function (event) {
      event.preventDefault();
      var category = dialog.querySelector('input[name="bugdrop-category"]:checked').value;
      var theme = document.documentElement.dataset.theme;
      if (theme !== "light" && theme !== "dark") {
        theme = window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
      }
      var flow = flows[category + "-" + theme];
      dialog.close();
      var opened = flow.open();
      opened.result.then(function (outcome) {
        if (outcome.status === "submitted") {
          opened.close();
          showSuccess(outcome.result);
        } else if (outcome.status === "busy") {
          console.warn("[BugDrop] Another feedback form is already open.");
        }
      });
    });
    document.body.appendChild(dialog);
    return dialog;
  }

  function closeDialogOnEscape(event) {
    if (event.key === "Escape") {
      event.preventDefault();
      event.stopPropagation();
      event.currentTarget.close();
    }
  }

  function showSuccess(result) {
    var dialog = document.createElement("dialog");
    dialog.className = "bugdrop-dialog";
    dialog.setAttribute("aria-labelledby", "bugdrop-success-title");
    dialog.innerHTML =
      '<h2 id="bugdrop-success-title">Feedback verstuurd!</h2>' +
      '<p>Uw feedback is succesvol verstuurd.</p>' +
      '<div class="bugdrop-dialog-actions">' +
      '<button type="button">Klaar</button>' +
      '<a class="bugdrop-dialog-primary" target="_blank" rel="noopener noreferrer" ' +
      'aria-label="Bekijk de GitHub-issue (opent in een nieuw tabblad)">Bekijk op GitHub</a></div>';
    var link = dialog.querySelector("a");
    if (result.isPublic) link.href = result.issueUrl;
    else link.remove();
    dialog.querySelector("button").addEventListener("click", function () {
      dialog.close();
    });
    dialog.addEventListener("keydown", closeDialogOnEscape);
    dialog.addEventListener("close", function () {
      dialog.remove();
    });
    document.body.appendChild(dialog);
    dialog.showModal();
  }

  function loadBugDrop() {
    var s = document.createElement("script");
    s.src = "https://bugdrop.neonwatty.workers.dev/widget.v1.js";
    s.dataset.repo = "TUDelft-books/CTB1310";
    s.dataset.locale = "nl";
    s.dataset.button = "false"; // hide floating pill; we open from menu
    s.addEventListener("error", function () {
      console.error("[BugDrop] Could not load the feedback widget.");
    });
    document.body.appendChild(s);
  }

  function swapGithubDropdownIcon() {
    // Replace the icon on the GitHub dropdown toggle button
    var icon =
      document.querySelector(".dropdown-source-buttons .fa-github") ||
      document.querySelector(".menu-dropdown-source-repository .fa-github") ||
      document.querySelector(".dropdown-buttons-trigger .fa-github");

    if (!icon || document.querySelector(".bugdrop-feedback-icon")) return;

    var wrap = document.createElement("span");
    wrap.innerHTML = FEEDBACK_SVG;
    icon.parentNode.replaceChild(wrap.firstChild, icon);
  }

  function addFeedbackItem(dialog) {
    if (document.querySelector(".btn-bugdrop-button")) return true;

    // Clone existing "open issue" item to preserve theme classes
    var issueBtn = document.querySelector(".btn-source-issues-button");
    var li = issueBtn && issueBtn.closest("li");
    if (!li) return false;

    var item = li.cloneNode(true);
    var a = item.querySelector("a");
    a.href = "#";
    a.removeAttribute("target");
    a.classList.remove("btn-source-issues-button");
    a.classList.add("btn-bugdrop-button");
    a.title = "Feedback versturen";
    a.setAttribute("data-bs-original-title", "Feedback versturen");

    var text = a.querySelector(".btn__text-container");
    if (text) text.textContent = "Feedback versturen";
    else a.textContent = "Feedback versturen";

    // Try to find existing icon container used by the theme
    var iconContainer = a.querySelector(".btn__icon-container");
    if (!iconContainer) {
    iconContainer = document.createElement("span");
    iconContainer.className = "btn__icon-container";
    a.insertBefore(iconContainer, a.firstChild);
    }

    // Replace icon content
    iconContainer.innerHTML = "";
    var img = document.createElement("img");
    img.src = feedbackIconUrl;
    img.alt = "";
    img.setAttribute("aria-hidden", "true");
    img.style.width = "1em";
    img.style.height = "1em";
    img.style.objectFit = "contain";
    img.style.verticalAlign = "text-bottom";
    iconContainer.appendChild(img);

    a.addEventListener("click", function (e) {
      e.preventDefault();
      dialog.showModal();
    });

    li.parentNode.insertBefore(item, li.nextSibling);
    return true;
  }

  function initMenuIntegration(dialog) {
    swapGithubDropdownIcon();

    var fallback = document.querySelector(".bugdrop-fallback-button");
    if (addFeedbackItem(dialog)) {
      if (fallback) fallback.remove();
    } else if (!fallback) {
      fallback = document.createElement("button");
      fallback.type = "button";
      fallback.className = "bugdrop-fallback-button";
      fallback.textContent = "Feedback versturen";
      fallback.addEventListener("click", function () {
        dialog.showModal();
      });
      document.body.appendChild(fallback);
    }
  }

  function start() {
    var stylesheet = document.createElement("link");
    stylesheet.rel = "stylesheet";
    stylesheet.href = stylesheetUrl;
    stylesheet.addEventListener("error", function () {
      console.error("[BugDrop] Could not load the feedback stylesheet.");
    });
    document.head.appendChild(stylesheet);
    window.addEventListener("bugdrop:ready", function () {
      registerFlows();
      var dialog = createCategoryDialog();
      initMenuIntegration(dialog);
      // theme may render header a bit later
      setTimeout(function () { initMenuIntegration(dialog); }, 400);
      setTimeout(function () { initMenuIntegration(dialog); }, 1200);
    });
    loadBugDrop();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
