"use strict";

const panel = document.querySelector("#catalog-panel");
const input = document.querySelector("#license-search");
const list = document.querySelector("#license-list");
const count = document.querySelector("#result-count");
const empty = document.querySelector("#empty-result");
const toggle = document.querySelector("#show-all");
const featuredCount = 6;
let expanded = false;

function createLicenseCard(license) {
  const item = document.createElement("li");
  const link = document.createElement("a");
  const label = document.createElement("span");
  const name = document.createElement("strong");
  const reference = document.createElement("small");
  const arrow = document.createElement("span");
  link.className = "license-card";
  link.href = panel.dataset.licenseRoot + encodeURIComponent(license.file);
  name.textContent = license.name;
  reference.textContent = panel.dataset.reference + " · " + license.reference;
  arrow.className = "arrow";
  arrow.setAttribute("aria-hidden", "true");
  arrow.textContent = "↗";
  label.append(name, reference);
  link.append(label, arrow);
  item.append(link);
  return item;
}

function renderCatalog() {
  const terms = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  const searching = terms.length > 0;
  const matches = licenseCatalog.filter((license) => {
    const haystack = [license.name, license.reference, license.identifier].join(" ").toLowerCase();
    return terms.every((term) => haystack.includes(term));
  });
  const visible = searching || expanded ? matches : matches.slice(0, featuredCount);
  list.replaceChildren(...visible.map(createLicenseCard));
  const plural = new Intl.PluralRules(document.documentElement.lang).select(matches.length);
  const pluralForms = {
    one: panel.dataset.countOne,
    few: panel.dataset.countFew,
    many: panel.dataset.countMany,
    other: panel.dataset.countOther,
  };
  const totalLabel = (pluralForms[plural] || panel.dataset.countMany).replace("{count}", matches.length);
  count.textContent = visible.length === matches.length ? totalLabel :
    panel.dataset.partialCount.replace("{shown}", visible.length).replace("{total}", totalLabel);
  empty.hidden = matches.length > 0;
  toggle.hidden = searching || matches.length <= featuredCount;
  toggle.setAttribute("aria-expanded", String(expanded));
  const arrow = document.createElement("span");
  arrow.setAttribute("aria-hidden", "true");
  arrow.textContent = expanded ? "↑" : "↓";
  const label = expanded ? panel.dataset.showFeatured : panel.dataset.showAll.replace("{count}", matches.length);
  toggle.replaceChildren(label + " ", arrow);
}

const languageMenu = document.querySelector(".language-menu");
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && languageMenu.open) {
    languageMenu.open = false;
    languageMenu.querySelector("summary").focus();
  }
});
document.addEventListener("click", (event) => {
  if (languageMenu.open && !languageMenu.contains(event.target)) languageMenu.open = false;
});

if (typeof licenseCatalog !== "undefined") {
  input.addEventListener("input", renderCatalog);
  toggle.addEventListener("click", () => {
    expanded = !expanded;
    renderCatalog();
    if (expanded) {
      list.children[featuredCount]?.querySelector("a").focus();
    } else {
      input.focus();
    }
  });
  renderCatalog();
  panel.hidden = false;
}
