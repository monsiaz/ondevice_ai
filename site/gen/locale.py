"""Strings and number formats of one language."""
import json
from datetime import date
from pathlib import Path

I18N = Path(__file__).resolve().parent.parent / "i18n"
NBSP = " "


class Locale:
    def __init__(self, code):
        self.code = code
        self.strings = json.loads((I18N / f"{code}.json").read_text(encoding="utf-8"))

    def t(self, key, **values):
        text = self.strings[key]
        return text.format(**values) if values else text

    def number(self, value, decimals=0):
        text = f"{value:,.{decimals}f}"
        if self.code == "fr":
            return text.replace(",", NBSP).replace(".", ",")
        return text

    def size(self, byte_count):
        if byte_count < 1_000_000_000:
            return f"{self.number(byte_count / 1_000_000)}{NBSP}{self.t('unit.mb')}"
        return f"{self.number(byte_count / 1_000_000_000, 2)}{NBSP}{self.t('unit.gb')}"

    def gibibytes(self, byte_count):
        value = byte_count / 2**30
        decimals = 0 if value == int(value) else 1
        return f"{self.number(value, decimals)}{NBSP}{self.t('unit.gb')}"

    def gigabytes(self, count):
        return f"{self.number(count)}{NBSP}{self.t('unit.gb')}"

    def tokens(self, count):
        return f"{self.number(count)}{NBSP}{self.t('unit.tokens')}"

    def speed(self, tokens_per_second, decimals=0):
        return f"{self.number(tokens_per_second, decimals)}{NBSP}{self.t('unit.tokens_per_second')}"

    def day(self, iso):
        parsed = date.fromisoformat(iso)
        month = self.strings["months"][parsed.month - 1]
        return f"{parsed.day} {month} {parsed.year}"

    def month(self, iso):
        parsed = date.fromisoformat(iso)
        return f"{self.strings['months'][parsed.month - 1]} {parsed.year}"

    def sentence_list(self, items):
        items = list(items)
        if len(items) < 2:
            return "".join(items)
        return f"{', '.join(items[:-1])} {self.t('list.and')} {items[-1]}"
