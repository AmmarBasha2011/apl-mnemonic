"""مولّد تلقائياً — مكتبة mnemonic لـ APL.

مكتبة mnemonic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mnemonic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MNEMONIC_FUNCS = {
    "منيمونيك_منيمونيك_ب_58_ينكود": "mnemonic.mnemonic.b58encode",
    "منيمونيك_منيمونيك_كونفيجوراتيون_خطأ": "mnemonic.mnemonic.ConfigurationError",
    "منيمونيك_منيمونيك_منيمونيك": "mnemonic.mnemonic.Mnemonic",
    "منيمونيك_منيمونيك_منيمونيك_إلى_سيد": "mnemonic.mnemonic.Mnemonic.to_seed",
    "منيمونيك_منيمونيك_منيمونيك_إلى_منيمونيك": "mnemonic.mnemonic.Mnemonic.to_mnemonic",
    "منيمونيك_منيمونيك_منيمونيك_إلى_هد_ماستير_مفتاح": "mnemonic.mnemonic.Mnemonic.to_hd_master_key",
    "منيمونيك_منيمونيك_منيمونيك_إلى_ينتروبي": "mnemonic.mnemonic.Mnemonic.to_entropy",
    "منيمونيك_منيمونيك_منيمونيك_تشيك": "mnemonic.mnemonic.Mnemonic.check",
    "منيمونيك_منيمونيك_منيمونيك_جينيرات": "mnemonic.mnemonic.Mnemonic.generate",
    "منيمونيك_منيمونيك_منيمونيك_ديتيكت_لانجواج": "mnemonic.mnemonic.Mnemonic.detect_language",
    "منيمونيك_منيمونيك_منيمونيك_قائمة_لانجواجيس": "mnemonic.mnemonic.Mnemonic.list_languages",
    "منيمونيك_منيمونيك_منيمونيك_نورماليز_نص": "mnemonic.mnemonic.Mnemonic.normalize_string",
    "منيمونيك_منيمونيك_منيمونيك_يكسباند": "mnemonic.mnemonic.Mnemonic.expand",
    "منيمونيك_منيمونيك_منيمونيك_يكسباند_كلمة": "mnemonic.mnemonic.Mnemonic.expand_word",
    "منيمونيك_منيمونيك_مين": "mnemonic.mnemonic.main",
}

MNEMONIC_CONSTS = {
    "منيمونيك_منيمونيك_بكدف2_راوندس": "mnemonic.mnemonic.PBKDF2_ROUNDS",
}

IMPORT_MODULES = ['mnemonic', 'mnemonic.mnemonic']
IMPORT_CHECK = r"(?<![\w.])(?:mnemonic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MNEMONIC_HELP = [
    "# mnemonic - مكتبة mnemonic للغة APL",
]

_MNEMONIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mnemonic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MNEMONIC_CONSTS:
        return MNEMONIC_CONSTS[word]
    if word in MNEMONIC_FUNCS:
        return MNEMONIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MNEMONIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MNEMONIC_TOKEN.sub(_mnemonic_replace, text)
