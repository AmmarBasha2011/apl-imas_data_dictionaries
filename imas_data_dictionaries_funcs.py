"""مولّد تلقائياً — مكتبة imas_data_dictionaries لـ APL.

مكتبة imas_data_dictionaries للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية imas_data_dictionaries، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMAS_DATA_DICTIONARIES_FUNCS = {
    "يماس_بيانات_ديكتيوناريس_بارس_د_فيرسيون": "imas_data_dictionaries.parse_dd_version",
    "يماس_بيانات_ديكتيوناريس_جلب_د_كسمل": "imas_data_dictionaries.get_dd_xml",
    "يماس_بيانات_ديكتيوناريس_جلب_د_كسمل_كرك": "imas_data_dictionaries.get_dd_xml_crc",
    "يماس_بيانات_ديكتيوناريس_جلب_يدينتيفير_كسمل": "imas_data_dictionaries.get_identifier_xml",
    "يماس_بيانات_ديكتيوناريس_ونكنون_DD_فيرسيون": "imas_data_dictionaries.UnknownDDVersion",
}

IMAS_DATA_DICTIONARIES_CONSTS = {
}

IMPORT_MODULES = ['imas_data_dictionaries']
IMPORT_CHECK = r"(?<![\w.])(?:imas_data_dictionaries)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMAS_DATA_DICTIONARIES_HELP = [
    "# imas_data_dictionaries - مكتبة imas_data_dictionaries للغة APL",
]

_IMAS_DATA_DICTIONARIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _imas_data_dictionaries_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMAS_DATA_DICTIONARIES_CONSTS:
        return IMAS_DATA_DICTIONARIES_CONSTS[word]
    if word in IMAS_DATA_DICTIONARIES_FUNCS:
        return IMAS_DATA_DICTIONARIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMAS_DATA_DICTIONARIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMAS_DATA_DICTIONARIES_TOKEN.sub(_imas_data_dictionaries_replace, text)
