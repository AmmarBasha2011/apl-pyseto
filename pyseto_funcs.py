"""مولّد تلقائياً — مكتبة pyseto لـ APL.

مكتبة pyseto للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyseto، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSETO_FUNCS = {
    "بيسيتو_باسيتو_باسيتو": "pyseto.paseto.Paseto",
    "بيسيتو_باسيتو_باسيتو_جديد": "pyseto.paseto.Paseto.new",
    "بيسيتو_باسيتو_باسيتو_ديكود": "pyseto.paseto.Paseto.decode",
    "بيسيتو_باسيتو_باسيتو_ينكود": "pyseto.paseto.Paseto.encode",
    "بيسيتو_بيسيتو_ديكود": "pyseto.pyseto.decode",
    "بيسيتو_بيسيتو_ينكود": "pyseto.pyseto.encode",
    "بيسيتو_توكين_توكين": "pyseto.token.Token",
    "بيسيتو_توكين_توكين_جديد": "pyseto.token.Token.new",
    "بيسيتو_فيرسيونس_ف_1_V_1_بوبليك": "pyseto.versions.v1.V1Public",
    "بيسيتو_فيرسيونس_ف_1_V_1_بوبليك_إلى_باسيرك": "pyseto.versions.v1.V1Public.to_paserk",
    "بيسيتو_فيرسيونس_ف_1_V_1_بوبليك_إلى_باسيرك_يد": "pyseto.versions.v1.V1Public.to_paserk_id",
    "بيسيتو_فيرسيونس_ف_1_V_1_بوبليك_إلى_بير_باسيرك_يد": "pyseto.versions.v1.V1Public.to_peer_paserk_id",
    "بيسيتو_فيرسيونس_ف_1_V_1_بوبليك_سيجن": "pyseto.versions.v1.V1Public.sign",
    "بيسيتو_فيرسيونس_ف_1_V_1_بوبليك_فروم_باسيرك": "pyseto.versions.v1.V1Public.from_paserk",
    "بيسيتو_فيرسيونس_ف_1_V_1_بوبليك_فيريفي": "pyseto.versions.v1.V1Public.verify",
    "بيسيتو_فيرسيونس_ف_1_V_1_لوكال": "pyseto.versions.v1.V1Local",
    "بيسيتو_فيرسيونس_ف_1_V_1_لوكال_إلى_باسيرك_يد": "pyseto.versions.v1.V1Local.to_paserk_id",
    "بيسيتو_فيرسيونس_ف_1_V_1_لوكال_ديكريبت": "pyseto.versions.v1.V1Local.decrypt",
    "بيسيتو_فيرسيونس_ف_1_V_1_لوكال_ينكريبت": "pyseto.versions.v1.V1Local.encrypt",
    "بيسيتو_فيرسيونس_ف_2_V_2_بوبليك": "pyseto.versions.v2.V2Public",
    "بيسيتو_فيرسيونس_ف_2_V_2_بوبليك_إلى_باسيرك_يد": "pyseto.versions.v2.V2Public.to_paserk_id",
    "بيسيتو_فيرسيونس_ف_2_V_2_بوبليك_إلى_بير_باسيرك_يد": "pyseto.versions.v2.V2Public.to_peer_paserk_id",
    "بيسيتو_فيرسيونس_ف_2_V_2_بوبليك_سيجن": "pyseto.versions.v2.V2Public.sign",
    "بيسيتو_فيرسيونس_ف_2_V_2_بوبليك_فيريفي": "pyseto.versions.v2.V2Public.verify",
    "بيسيتو_فيرسيونس_ف_2_V_2_لوكال": "pyseto.versions.v2.V2Local",
    "بيسيتو_فيرسيونس_ف_2_V_2_لوكال_إلى_باسيرك_يد": "pyseto.versions.v2.V2Local.to_paserk_id",
    "بيسيتو_فيرسيونس_ف_2_V_2_لوكال_ديكريبت": "pyseto.versions.v2.V2Local.decrypt",
    "بيسيتو_فيرسيونس_ف_2_V_2_لوكال_ينكريبت": "pyseto.versions.v2.V2Local.encrypt",
    "بيسيتو_فيرسيونس_ف_3_V_3_بوبليك": "pyseto.versions.v3.V3Public",
    "بيسيتو_فيرسيونس_ف_3_V_3_بوبليك_إلى_باسيرك": "pyseto.versions.v3.V3Public.to_paserk",
    "بيسيتو_فيرسيونس_ف_3_V_3_بوبليك_إلى_باسيرك_يد": "pyseto.versions.v3.V3Public.to_paserk_id",
    "بيسيتو_فيرسيونس_ف_3_V_3_بوبليك_إلى_بير_باسيرك_يد": "pyseto.versions.v3.V3Public.to_peer_paserk_id",
    "بيسيتو_فيرسيونس_ف_3_V_3_بوبليك_سيجن": "pyseto.versions.v3.V3Public.sign",
    "بيسيتو_فيرسيونس_ف_3_V_3_بوبليك_فروم_باسيرك": "pyseto.versions.v3.V3Public.from_paserk",
    "بيسيتو_فيرسيونس_ف_3_V_3_بوبليك_فروم_بوبليك_بايتات": "pyseto.versions.v3.V3Public.from_public_bytes",
    "بيسيتو_فيرسيونس_ف_3_V_3_بوبليك_فيريفي": "pyseto.versions.v3.V3Public.verify",
    "بيسيتو_فيرسيونس_ف_3_V_3_لوكال": "pyseto.versions.v3.V3Local",
    "بيسيتو_فيرسيونس_ف_3_V_3_لوكال_إلى_باسيرك_يد": "pyseto.versions.v3.V3Local.to_paserk_id",
    "بيسيتو_فيرسيونس_ف_3_V_3_لوكال_ديكريبت": "pyseto.versions.v3.V3Local.decrypt",
    "بيسيتو_فيرسيونس_ف_3_V_3_لوكال_ينكريبت": "pyseto.versions.v3.V3Local.encrypt",
    "بيسيتو_فيرسيونس_ف_4_V_4_بوبليك": "pyseto.versions.v4.V4Public",
    "بيسيتو_فيرسيونس_ف_4_V_4_بوبليك_إلى_باسيرك_يد": "pyseto.versions.v4.V4Public.to_paserk_id",
    "بيسيتو_فيرسيونس_ف_4_V_4_بوبليك_إلى_بير_باسيرك_يد": "pyseto.versions.v4.V4Public.to_peer_paserk_id",
    "بيسيتو_فيرسيونس_ف_4_V_4_بوبليك_سيجن": "pyseto.versions.v4.V4Public.sign",
    "بيسيتو_فيرسيونس_ف_4_V_4_بوبليك_فيريفي": "pyseto.versions.v4.V4Public.verify",
    "بيسيتو_فيرسيونس_ف_4_V_4_لوكال": "pyseto.versions.v4.V4Local",
    "بيسيتو_فيرسيونس_ف_4_V_4_لوكال_إلى_باسيرك_يد": "pyseto.versions.v4.V4Local.to_paserk_id",
    "بيسيتو_فيرسيونس_ف_4_V_4_لوكال_ديكريبت": "pyseto.versions.v4.V4Local.decrypt",
    "بيسيتو_فيرسيونس_ف_4_V_4_لوكال_ينكريبت": "pyseto.versions.v4.V4Local.encrypt",
    "بيسيتو_مفتاح_سوديوم_سوديوم_مفتاح": "pyseto.key_sodium.SodiumKey",
    "بيسيتو_مفتاح_سوديوم_سوديوم_مفتاح_إلى_باسيرك": "pyseto.key_sodium.SodiumKey.to_paserk",
    "بيسيتو_مفتاح_سوديوم_سوديوم_مفتاح_فروم_باسيرك": "pyseto.key_sodium.SodiumKey.from_paserk",
    "بيسيتو_مفتاح_مفتاح": "pyseto.key.Key",
    "بيسيتو_مفتاح_مفتاح_جديد": "pyseto.key.Key.new",
    "بيسيتو_مفتاح_مفتاح_فروم_اسيميتريك_مفتاح_بارامس": "pyseto.key.Key.from_asymmetric_key_params",
    "بيسيتو_مفتاح_مفتاح_فروم_باسيرك": "pyseto.key.Key.from_paserk",
    "بيسيتو_مفتاح_نيست_NIST_مفتاح": "pyseto.key_nist.NISTKey",
    "بيسيتو_مفتاح_نيست_NIST_مفتاح_إلى_باسيرك": "pyseto.key_nist.NISTKey.to_paserk",
    "بيسيتو_مفتاح_نيست_NIST_مفتاح_فروم_باسيرك": "pyseto.key_nist.NISTKey.from_paserk",
    "بيسيتو_مفتاح_ينتيرفاك_مفتاح_ينتيرفاك": "pyseto.key_interface.KeyInterface",
    "بيسيتو_مفتاح_ينتيرفاك_مفتاح_ينتيرفاك_إلى_باسيرك": "pyseto.key_interface.KeyInterface.to_paserk",
    "بيسيتو_مفتاح_ينتيرفاك_مفتاح_ينتيرفاك_إلى_باسيرك_يد": "pyseto.key_interface.KeyInterface.to_paserk_id",
    "بيسيتو_مفتاح_ينتيرفاك_مفتاح_ينتيرفاك_إلى_بير_باسيرك_يد": "pyseto.key_interface.KeyInterface.to_peer_paserk_id",
    "بيسيتو_مفتاح_ينتيرفاك_مفتاح_ينتيرفاك_ديكريبت": "pyseto.key_interface.KeyInterface.decrypt",
    "بيسيتو_مفتاح_ينتيرفاك_مفتاح_ينتيرفاك_سيجن": "pyseto.key_interface.KeyInterface.sign",
    "بيسيتو_مفتاح_ينتيرفاك_مفتاح_ينتيرفاك_فيريفي": "pyseto.key_interface.KeyInterface.verify",
    "بيسيتو_مفتاح_ينتيرفاك_مفتاح_ينتيرفاك_ينكريبت": "pyseto.key_interface.KeyInterface.encrypt",
    "بيسيتو_وتيلس_أساس_64_ورل_ديكود": "pyseto.utils.base64url_decode",
    "بيسيتو_وتيلس_أساس_64_ورل_ينكود": "pyseto.utils.base64url_encode",
    "بيسيتو_وتيلس_باي": "pyseto.utils.pae",
    "بيسيتو_وتيلس_وس_2_يب": "pyseto.utils.os2ip",
    "بيسيتو_وتيلس_ي_2_وسب": "pyseto.utils.i2osp",
    "بيسيتو_وتيلس_يك_بوبليك_مفتاح_كومبريس": "pyseto.utils.ec_public_key_compress",
    "بيسيتو_يكسيبتيونس_بيسيتو_خطأ": "pyseto.exceptions.PysetoError",
    "بيسيتو_يكسيبتيونس_ديكريبت_خطأ": "pyseto.exceptions.DecryptError",
    "بيسيتو_يكسيبتيونس_سيجن_خطأ": "pyseto.exceptions.SignError",
    "بيسيتو_يكسيبتيونس_فيريفي_خطأ": "pyseto.exceptions.VerifyError",
    "بيسيتو_يكسيبتيونس_نوت_سوبورتيد_خطأ": "pyseto.exceptions.NotSupportedError",
    "بيسيتو_يكسيبتيونس_ينكريبت_خطأ": "pyseto.exceptions.EncryptError",
}

PYSETO_CONSTS = {
}

IMPORT_MODULES = ['pyseto', 'pyseto.exceptions', 'pyseto.key', 'pyseto.key_interface', 'pyseto.key_nist', 'pyseto.key_sodium', 'pyseto.paseto', 'pyseto.pyseto', 'pyseto.token', 'pyseto.utils', 'pyseto.versions.v1', 'pyseto.versions.v2', 'pyseto.versions.v3', 'pyseto.versions.v4']
IMPORT_CHECK = r"(?<![\w.])(?:pyseto)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSETO_HELP = [
    "# pyseto - مكتبة pyseto للغة APL",
]

_PYSETO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyseto_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSETO_CONSTS:
        return PYSETO_CONSTS[word]
    if word in PYSETO_FUNCS:
        return PYSETO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSETO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSETO_TOKEN.sub(_pyseto_replace, text)
