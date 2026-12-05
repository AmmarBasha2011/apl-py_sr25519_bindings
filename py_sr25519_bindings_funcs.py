"""مولّد تلقائياً — مكتبة py_sr25519_bindings لـ APL.

مكتبة sr25519 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sr25519، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_SR25519_BINDINGS_FUNCS = {
    "سر_25519_سر_25519_بوبليك_فروم_سيكريت_مفتاح": "sr25519.sr25519.public_from_secret_key",
    "سر_25519_سر_25519_ديريف_بوبكي": "sr25519.sr25519.derive_pubkey",
    "سر_25519_سر_25519_ديريف_كيبير": "sr25519.sr25519.derive_keypair",
    "سر_25519_سر_25519_زوج_فروم_سيد": "sr25519.sr25519.pair_from_seed",
    "سر_25519_سر_25519_زوج_فروم_يد_25519_سيكريت_مفتاح": "sr25519.sr25519.pair_from_ed25519_secret_key",
    "سر_25519_سر_25519_سيجن": "sr25519.sr25519.sign",
    "سر_25519_سر_25519_فيريفي": "sr25519.sr25519.verify",
    "سر_25519_سر_25519_كونفيرت_سيكريت_مفتاح_إلى_يد_25519": "sr25519.sr25519.convert_secret_key_to_ed25519",
    "سر_25519_سر_25519_هارد_ديريف_كيبير": "sr25519.sr25519.hard_derive_keypair",
}

PY_SR25519_BINDINGS_CONSTS = {
}

IMPORT_MODULES = ['sr25519', 'sr25519.sr25519']
IMPORT_CHECK = r"(?<![\w.])(?:sr25519)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_SR25519_BINDINGS_HELP = [
    "# py_sr25519_bindings - مكتبة sr25519 للغة APL",
]

_PY_SR25519_BINDINGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_sr25519_bindings_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_SR25519_BINDINGS_CONSTS:
        return PY_SR25519_BINDINGS_CONSTS[word]
    if word in PY_SR25519_BINDINGS_FUNCS:
        return PY_SR25519_BINDINGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_SR25519_BINDINGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_SR25519_BINDINGS_TOKEN.sub(_py_sr25519_bindings_replace, text)
