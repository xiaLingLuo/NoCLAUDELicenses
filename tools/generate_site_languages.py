"""Build the six localized static pages from the English website."""

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "noanthropic.org"
LANGUAGES = {
    "zh-CN": "中文",
    "zh-TW": "正體中文",
    "ru": "Русский",
    "fr": "Français",
    "de": "Deutsch",
    "ja": "日本語",
}


def main():
    source = (SITE / "index.html").read_text(encoding="utf-8")
    translations = {lang: {} for lang in LANGUAGES}
    table = Path(__file__).with_name("site-translations.txt")
    for number, line in enumerate(table.read_text(encoding="utf-8").splitlines(), 1):
        if not line or line.startswith("#"):
            continue
        english, *localized = line.split("|")
        if len(localized) != len(LANGUAGES) or not all(localized) or english not in source:
            raise ValueError(f"Invalid translation on line {number}: {english!r}")
        for lang, text in zip(LANGUAGES, localized, strict=True):
            translations[lang][english] = text

    for lang, label in LANGUAGES.items():
        directory = lang.lower()
        messages = translations[lang]
        pattern = re.compile("|".join(re.escape(text) for text in sorted(messages, key=len, reverse=True)))
        page = pattern.sub(lambda match: messages[match[0]], source)
        page = page.replace('<html lang="en">', f'<html lang="{lang}">')
        page = page.replace('>English</summary>', f'>{label}</summary>')
        page = page.replace(' aria-current="page"', '')
        page = page.replace(f'hreflang="{lang}">{label}', f'hreflang="{lang}" aria-current="page">{label}')
        page = re.sub(r'\b(href|src|data-license-root)="\./', r'\1="../', page)
        for prefix in ('rel="canonical" href', 'property="og:url" content'):
            page = page.replace(f'{prefix}="https://noanthropic.org/"', f'{prefix}="https://noanthropic.org/{directory}/"')
        if lang == "ru":
            page = page.replace('data-count-many="{count} лицензий"', 'data-count-many="{count} лицензий" data-count-few="{count} лицензии" data-count-other="{count} лицензии"')
        dest = SITE / directory
        dest.mkdir(exist_ok=True)
        (dest / "index.html").write_bytes(page.encode("utf-8"))
    print("Generated six static pages alongside English.")


if __name__ == "__main__":
    main()
