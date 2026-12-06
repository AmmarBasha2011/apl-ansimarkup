"""مولّد تلقائياً — مكتبة ansimarkup لـ APL.

مكتبة ansimarkup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ansimarkup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANSIMARKUP_FUNCS = {
    "انسيماركوب_انسي_انسي_يكستينديد_ستيل": "ansimarkup.ansi.AnsiExtendedStyle",
    "انسيماركوب_لوجفورماتير_انسي_ماركوب_فورماتير": "ansimarkup.logformatter.AnsiMarkupFormatter",
    "انسيماركوب_لوجفورماتير_انسي_ماركوب_فورماتير_فورمات": "ansimarkup.logformatter.AnsiMarkupFormatter.format",
    "انسيماركوب_ماركوب_انسي_ماركوب": "ansimarkup.markup.AnsiMarkup",
    "انسيماركوب_ماركوب_انسي_ماركوب_امسح_تاج": "ansimarkup.markup.AnsiMarkup.clear_tag",
    "انسيماركوب_ماركوب_انسي_ماركوب_انسيبرينت": "ansimarkup.markup.AnsiMarkup.ansiprint",
    "انسيماركوب_ماركوب_انسي_ماركوب_انسيسترينج": "ansimarkup.markup.AnsiMarkup.ansistring",
    "انسيماركوب_ماركوب_انسي_ماركوب_بارس": "ansimarkup.markup.AnsiMarkup.parse",
    "انسيماركوب_ماركوب_انسي_ماركوب_خطأ": "ansimarkup.markup.AnsiMarkupError",
    "انسيماركوب_ماركوب_انسي_ماركوب_راو_نص": "ansimarkup.markup.AnsiMarkupRawString",
    "انسيماركوب_ماركوب_انسي_ماركوب_ستريب": "ansimarkup.markup.AnsiMarkup.strip",
    "انسيماركوب_ماركوب_انسي_ماركوب_سوب_تاج": "ansimarkup.markup.AnsiMarkup.sub_tag",
    "انسيماركوب_ماركوب_انسي_ماركوب_كومبيل_تاج_ريجيكس": "ansimarkup.markup.AnsiMarkup.compile_tag_regex",
    "انسيماركوب_ماركوب_انسي_ماركوب_نص": "ansimarkup.markup.AnsiMarkupString",
    "انسيماركوب_ماركوب_ميسماتشيد_تاج": "ansimarkup.markup.MismatchedTag",
    "انسيماركوب_ماركوب_هيكس_إلى_رجب": "ansimarkup.markup.hex_to_rgb",
    "انسيماركوب_ماركوب_ونبالانسيد_تاج": "ansimarkup.markup.UnbalancedTag",
}

ANSIMARKUP_CONSTS = {
    "انسيماركوب_انسي_انسي_يكستينديد_ستيل_BLINK": "ansimarkup.ansi.AnsiExtendedStyle.BLINK",
    "انسيماركوب_انسي_انسي_يكستينديد_ستيل_HIDE": "ansimarkup.ansi.AnsiExtendedStyle.HIDE",
    "انسيماركوب_انسي_انسي_يكستينديد_ستيل_اعكس": "ansimarkup.ansi.AnsiExtendedStyle.REVERSE",
    "انسيماركوب_انسي_انسي_يكستينديد_ستيل_ستريك": "ansimarkup.ansi.AnsiExtendedStyle.STRIKE",
    "انسيماركوب_انسي_انسي_يكستينديد_ستيل_ونديرلين": "ansimarkup.ansi.AnsiExtendedStyle.UNDERLINE",
    "انسيماركوب_انسي_انسي_يكستينديد_ستيل_يتاليك": "ansimarkup.ansi.AnsiExtendedStyle.ITALIC",
}

IMPORT_MODULES = ['ansimarkup', 'ansimarkup.ansi', 'ansimarkup.logformatter', 'ansimarkup.markup']
IMPORT_CHECK = r"(?<![\w.])(?:ansimarkup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANSIMARKUP_HELP = [
    "# ansimarkup - مكتبة ansimarkup للغة APL",
]

_ANSIMARKUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ansimarkup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANSIMARKUP_CONSTS:
        return ANSIMARKUP_CONSTS[word]
    if word in ANSIMARKUP_FUNCS:
        return ANSIMARKUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANSIMARKUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANSIMARKUP_TOKEN.sub(_ansimarkup_replace, text)
