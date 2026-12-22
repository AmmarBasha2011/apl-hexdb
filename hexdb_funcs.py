"""مولّد تلقائياً — مكتبة hexdb لـ APL.

مكتبة hexdb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hexdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HEXDB_FUNCS = {
    "باي_موجة_ثالثة_تدفق": "hexdb.Stream",
    "باي_موجة_ثالثة_تدفق_استهلك": "hexdb.Stream.consume",
    "باي_موجة_ثالثة_تدفق_اقرأ": "hexdb.Stream.read",
    "باي_موجة_ثالثة_تدفق_بوبليش": "hexdb.Stream.publish",
    "باي_موجة_ثالثة_تدفق_كوميت": "hexdb.Stream.commit",
    "باي_موجة_ثالثة_تيسيلاتيون": "hexdb.Tessellation",
    "باي_موجة_ثالثة_تيسيلاتيون_أدرج": "hexdb.Tessellation.insert",
    "باي_موجة_ثالثة_تيسيلاتيون_أدرج_كثير": "hexdb.Tessellation.insert_many",
    "باي_موجة_ثالثة_تيسيلاتيون_اجريجات": "hexdb.Tessellation.aggregate",
    "باي_موجة_ثالثة_تيسيلاتيون_احذف": "hexdb.Tessellation.delete",
    "باي_موجة_ثالثة_تيسيلاتيون_احذف_وهير": "hexdb.Tessellation.delete_where",
    "باي_موجة_ثالثة_تيسيلاتيون_باتش": "hexdb.Tessellation.patch",
    "باي_موجة_ثالثة_تيسيلاتيون_جلب": "hexdb.Tessellation.get",
    "باي_موجة_ثالثة_تيسيلاتيون_حدّث_وهير": "hexdb.Tessellation.update_where",
    "باي_موجة_ثالثة_تيسيلاتيون_ديتوكينيز": "hexdb.Tessellation.detokenize",
    "باي_موجة_ثالثة_تيسيلاتيون_ريبلاك": "hexdb.Tessellation.replace",
    "باي_موجة_ثالثة_تيسيلاتيون_عدد": "hexdb.Tessellation.count",
    "باي_موجة_ثالثة_تيسيلاتيون_كرر": "hexdb.Tessellation.iterate",
    "باي_موجة_ثالثة_تيسيلاتيون_كويري": "hexdb.Tessellation.query",
    "باي_موجة_ثالثة_تيسيلاتيون_وبسيرت": "hexdb.Tessellation.upsert",
    "باي_موجة_ثالثة_فيليس": "hexdb.Files",
    "باي_موجة_ثالثة_فيليس_إنشاء": "hexdb.Files.create",
    "باي_موجة_ثالثة_فيليس_اقرأ_مدى": "hexdb.Files.read_range",
    "باي_موجة_ثالثة_فيليس_بورج": "hexdb.Files.purge",
    "باي_موجة_ثالثة_فيليس_تراش": "hexdb.Files.trash",
    "باي_موجة_ثالثة_فيليس_ثومبنيل": "hexdb.Files.thumbnail",
    "باي_موجة_ثالثة_فيليس_حالة": "hexdb.Files.stat",
    "باي_موجة_ثالثة_فيليس_دونلود": "hexdb.Files.download",
    "باي_موجة_ثالثة_فيليس_دونلود_إلى": "hexdb.Files.download_to",
    "باي_موجة_ثالثة_فيليس_ريستور": "hexdb.Files.restore",
    "باي_موجة_ثالثة_فيليس_ريستور_فيرسيون": "hexdb.Files.restore_version",
    "باي_موجة_ثالثة_فيليس_ريكستراكت": "hexdb.Files.reextract",
    "باي_موجة_ثالثة_فيليس_سيرتش": "hexdb.Files.search",
    "باي_موجة_ثالثة_فيليس_فيرسيونس": "hexdb.Files.versions",
    "باي_موجة_ثالثة_فيليس_قائمة": "hexdb.Files.list",
    "باي_موجة_ثالثة_فيليس_وبلود": "hexdb.Files.upload",
    "باي_موجة_ثالثة_كونيكتيون_وري_بارس_كونيكتيون_وري": "hexdb.connection_uri.parse_connection_uri",
    "باي_موجة_ثالثة_كونيكتيون_وري_كونيكتيون_وري": "hexdb.connection_uri.ConnectionUri",
    "باي_موجة_ثالثة_كونيكتيون_وري_هل_كونيكتيون_وري": "hexdb.connection_uri.is_connection_uri",
    "باي_موجة_ثالثة_هيكس_DB": "hexdb.HexDB",
    "باي_موجة_ثالثة_هيكس_DB_بورج_ديليتيس": "hexdb.HexDB.purge_deletes",
    "باي_موجة_ثالثة_هيكس_DB_تدفق": "hexdb.HexDB.stream",
    "باي_موجة_ثالثة_هيكس_DB_ترانساكتيون": "hexdb.HexDB.transaction",
    "باي_موجة_ثالثة_هيكس_DB_تشانجيس": "hexdb.HexDB.changes",
    "باي_موجة_ثالثة_هيكس_DB_تيسيلاتيون": "hexdb.HexDB.tessellation",
    "باي_موجة_ثالثة_هيكس_DB_تيسيلاتيونس": "hexdb.HexDB.tessellations",
    "باي_موجة_ثالثة_هيكس_DB_جرافقل": "hexdb.HexDB.graphql",
    "باي_موجة_ثالثة_هيكس_DB_خطأ": "hexdb.HexDBError",
    "باي_موجة_ثالثة_هيكس_DB_ديليتيس": "hexdb.HexDB.deletes",
    "باي_موجة_ثالثة_هيكس_DB_ريستور_ديليتيس": "hexdb.HexDB.restore_deletes",
    "باي_موجة_ثالثة_هيكس_DB_ريكويست": "hexdb.HexDB.request",
    "باي_موجة_ثالثة_هيكس_DB_ريكويست_راو": "hexdb.HexDB.request_raw",
    "باي_موجة_ثالثة_هيكس_DB_ستاتوس": "hexdb.HexDB.status",
    "باي_موجة_ثالثة_هيكس_DB_شغّل_فونكتيون": "hexdb.HexDB.run_function",
    "باي_موجة_ثالثة_هيكس_DB_فيليس": "hexdb.HexDB.files",
    "باي_موجة_ثالثة_هيكس_DB_لوجاوت": "hexdb.HexDB.logout",
    "باي_موجة_ثالثة_هيكس_DB_لوجين": "hexdb.HexDB.login",
    "باي_موجة_ثالثة_هيكس_DB_هيلث": "hexdb.HexDB.health",
}

HEXDB_CONSTS = {
    "باي_موجة_ثالثة_PART": "hexdb.PART",
    "باي_موجة_ثالثة_ريسومابل_FROM": "hexdb.RESUMABLE_FROM",
}

IMPORT_MODULES = ['hexdb', 'hexdb.connection_uri']
IMPORT_CHECK = r"(?<![\w.])(?:hexdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HEXDB_HELP = [
    "# hexdb - مكتبة hexdb للغة APL",
]

_HEXDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hexdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HEXDB_CONSTS:
        return HEXDB_CONSTS[word]
    if word in HEXDB_FUNCS:
        return HEXDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HEXDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HEXDB_TOKEN.sub(_hexdb_replace, text)
