"""مولّد تلقائياً — مكتبة lunarcalendar لـ APL.

مكتبة lunarcalendar للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lunarcalendar، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LUNARCALENDAR_FUNCS = {
    "لوناركاليندار_باسيفيستيفال_زه_طبّق": "lunarcalendar.basefestival.zh_map",
    "لوناركاليندار_باسيفيستيفال_فيستيفال": "lunarcalendar.basefestival.Festival",
    "لوناركاليندار_باسيفيستيفال_فيستيفال_جلب_لانج": "lunarcalendar.basefestival.Festival.get_lang",
    "لوناركاليندار_باسيفيستيفال_فيستيفال_جلب_لانج_قائمة": "lunarcalendar.basefestival.Festival.get_lang_list",
    "لوناركاليندار_كولور_ماك_كولور": "lunarcalendar.color.make_color",
    "لوناركاليندار_كوماند_إنشاء_بارسير": "lunarcalendar.command.create_parser",
    "لوناركاليندار_كوماند_برينت_قائمة": "lunarcalendar.command.print_list",
    "لوناركاليندار_كوماند_جد": "lunarcalendar.command.find",
    "لوناركاليندار_كوماند_فورمات_اوتبوت": "lunarcalendar.command.format_output",
    "لوناركاليندار_كوماند_مين": "lunarcalendar.command.main",
    "لوناركاليندار_كونفيرتير_تاريخ_نوت_يكسيست": "lunarcalendar.converter.DateNotExist",
    "لوناركاليندار_كونفيرتير_جلب_بيت_صحيح": "lunarcalendar.converter.GetBitInt",
    "لوناركاليندار_كونفيرتير_سولار": "lunarcalendar.converter.Solar",
    "لوناركاليندار_كونفيرتير_سولار_إلى_تاريخ": "lunarcalendar.converter.Solar.to_date",
    "لوناركاليندار_كونفيرتير_سولار_إلى_صحيح": "lunarcalendar.converter.SolarToInt",
    "لوناركاليندار_كونفيرتير_سولار_فروم_تاريخ": "lunarcalendar.converter.Solar.from_date",
    "لوناركاليندار_كونفيرتير_سولار_فروم_صحيح": "lunarcalendar.converter.SolarFromInt",
    "لوناركاليندار_كونفيرتير_كونفيرتير": "lunarcalendar.converter.Converter",
    "لوناركاليندار_كونفيرتير_كونفيرتير_سولار_2_لونار": "lunarcalendar.converter.Converter.Solar2Lunar",
    "لوناركاليندار_كونفيرتير_كونفيرتير_لونار_2_سولار": "lunarcalendar.converter.Converter.Lunar2Solar",
    "لوناركاليندار_كونفيرتير_لونار": "lunarcalendar.converter.Lunar",
    "لوناركاليندار_كونفيرتير_لونار_إلى_تاريخ": "lunarcalendar.converter.Lunar.to_date",
    "لوناركاليندار_كونفيرتير_لونار_فروم_تاريخ": "lunarcalendar.converter.Lunar.from_date",
}

LUNARCALENDAR_CONSTS = {
    "لوناركاليندار_فيستيفال_مونثلي": "lunarcalendar.festival.MONTHLY",
    "لوناركاليندار_كوماند_ديسكريبتيون": "lunarcalendar.command.DESCRIPTION",
    "لوناركاليندار_كوماند_يبيلوج": "lunarcalendar.command.EPILOG",
}

IMPORT_MODULES = ['lunarcalendar', 'lunarcalendar.basefestival', 'lunarcalendar.color', 'lunarcalendar.command', 'lunarcalendar.converter', 'lunarcalendar.festival']
IMPORT_CHECK = r"(?<![\w.])(?:lunarcalendar)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LUNARCALENDAR_HELP = [
    "# lunarcalendar - مكتبة lunarcalendar للغة APL",
]

_LUNARCALENDAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lunarcalendar_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LUNARCALENDAR_CONSTS:
        return LUNARCALENDAR_CONSTS[word]
    if word in LUNARCALENDAR_FUNCS:
        return LUNARCALENDAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LUNARCALENDAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LUNARCALENDAR_TOKEN.sub(_lunarcalendar_replace, text)
