"""مولّد تلقائياً — مكتبة timple لـ APL.

مكتبة timple للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية timple، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIMPLE_FUNCS = {
    "تيمبل_باتشيس_جلب_باتشيد_تاريخ_2_نوم": "timple.patches.get_patched_date2num",
    "تيمبل_باتشيس_جلب_باتشيد_ريجيستري": "timple.patches.get_patched_registry",
    "تيمبل_باتشيس_جلب_باتشيد_هل_ناتيفيلي_سوبورتيد": "timple.patches.get_patched_is_natively_supported",
    "تيمبل_فرق_زمني_اوتو_فرق_زمني_فورماتير": "timple.timedelta.AutoTimedeltaFormatter",
    "تيمبل_فرق_زمني_اوتو_فرق_زمني_فورماتير_فورمات_تيكس": "timple.timedelta.AutoTimedeltaFormatter.format_ticks",
    "تيمبل_فرق_زمني_اوتو_فرق_زمني_لوكاتور": "timple.timedelta.AutoTimedeltaLocator",
    "تيمبل_فرق_زمني_اوتو_فرق_زمني_لوكاتور_تيك_قيم": "timple.timedelta.AutoTimedeltaLocator.tick_values",
    "تيمبل_فرق_زمني_اوتو_فرق_زمني_لوكاتور_جلب_لوكاتور": "timple.timedelta.AutoTimedeltaLocator.get_locator",
    "تيمبل_فرق_زمني_اوتو_فرق_زمني_لوكاتور_نونسينجولار": "timple.timedelta.AutoTimedeltaLocator.nonsingular",
    "تيمبل_فرق_زمني_ثابت_فرق_زمني_لوكاتور": "timple.timedelta.FixedTimedeltaLocator",
    "تيمبل_فرق_زمني_ثابت_فرق_زمني_لوكاتور_تيك_قيم": "timple.timedelta.FixedTimedeltaLocator.tick_values",
    "تيمبل_فرق_زمني_ثابت_فرق_زمني_لوكاتور_نونسينجولار": "timple.timedelta.FixedTimedeltaLocator.nonsingular",
    "تيمبل_فرق_زمني_سترفتدنوم": "timple.timedelta.strftdnum",
    "تيمبل_فرق_زمني_سترفتيميديلتا": "timple.timedelta.strftimedelta",
    "تيمبل_فرق_زمني_فرق_زمني_2_نوم": "timple.timedelta.timedelta2num",
    "تيمبل_فرق_زمني_فرق_زمني_فورماتير": "timple.timedelta.TimedeltaFormatter",
    "تيمبل_فرق_زمني_فرق_زمني_فورماتير_جلب_وفسيت": "timple.timedelta.TimedeltaFormatter.get_offset",
    "تيمبل_فرق_زمني_فرق_زمني_فورماتير_فورمات_تيكس": "timple.timedelta.TimedeltaFormatter.format_ticks",
    "تيمبل_فرق_زمني_فرق_زمني_كونفيرتير": "timple.timedelta.TimedeltaConverter",
    "تيمبل_فرق_زمني_فرق_زمني_كونفيرتير_اكسيسينفو": "timple.timedelta.TimedeltaConverter.axisinfo",
    "تيمبل_فرق_زمني_فرق_زمني_كونفيرتير_كونفيرت": "timple.timedelta.TimedeltaConverter.convert",
    "تيمبل_فرق_زمني_فرق_زمني_لوكاتور": "timple.timedelta.TimedeltaLocator",
    "تيمبل_فرق_زمني_فرق_زمني_لوكاتور_داتاليم_إلى_تد": "timple.timedelta.TimedeltaLocator.datalim_to_td",
    "تيمبل_فرق_زمني_فرق_زمني_لوكاتور_فيوليم_إلى_تد": "timple.timedelta.TimedeltaLocator.viewlim_to_td",
    "تيمبل_فرق_زمني_فرق_زمني_لوكاتور_نونسينجولار": "timple.timedelta.TimedeltaLocator.nonsingular",
    "تيمبل_فرق_زمني_كونسيس_فرق_زمني_فورماتير": "timple.timedelta.ConciseTimedeltaFormatter",
    "تيمبل_فرق_زمني_كونسيس_فرق_زمني_فورماتير_جلب_وفسيت": "timple.timedelta.ConciseTimedeltaFormatter.get_offset",
    "تيمبل_فرق_زمني_كونسيس_فرق_زمني_فورماتير_فورمات_تيكس": "timple.timedelta.ConciseTimedeltaFormatter.format_ticks",
    "تيمبل_فرق_زمني_كونسيس_فرق_زمني_كونفيرتير": "timple.timedelta.ConciseTimedeltaConverter",
    "تيمبل_فرق_زمني_كونسيس_فرق_زمني_كونفيرتير_اكسيسينفو": "timple.timedelta.ConciseTimedeltaConverter.axisinfo",
    "تيمبل_فرق_زمني_نوم_2_فرق_زمني": "timple.timedelta.num2timedelta",
    "تيمبل_كور_تيمبل": "timple.core.Timple",
    "تيمبل_كور_تيمبل_ديسابل": "timple.core.Timple.disable",
    "تيمبل_كور_تيمبل_ينابل": "timple.core.Timple.enable",
}

TIMPLE_CONSTS = {
    "تيمبل_فرق_زمني_HOURS_PER_DAY": "timple.timedelta.HOURS_PER_DAY",
    "تيمبل_فرق_زمني_MIN_PER_HOUR": "timple.timedelta.MIN_PER_HOUR",
    "تيمبل_فرق_زمني_SEC_PER_DAY": "timple.timedelta.SEC_PER_DAY",
    "تيمبل_فرق_زمني_SEC_PER_HOUR": "timple.timedelta.SEC_PER_HOUR",
    "تيمبل_فرق_زمني_SEC_PER_MIN": "timple.timedelta.SEC_PER_MIN",
    "تيمبل_فرق_زمني_دقائق_PER_DAY": "timple.timedelta.MINUTES_PER_DAY",
    "تيمبل_فرق_زمني_موسيكوندس_PER_DAY": "timple.timedelta.MUSECONDS_PER_DAY",
}

IMPORT_MODULES = ['timple', 'timple.core', 'timple.patches', 'timple.timedelta']
IMPORT_CHECK = r"(?<![\w.])(?:timple)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIMPLE_HELP = [
    "# timple - مكتبة timple للغة APL",
]

_TIMPLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _timple_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIMPLE_CONSTS:
        return TIMPLE_CONSTS[word]
    if word in TIMPLE_FUNCS:
        return TIMPLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIMPLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIMPLE_TOKEN.sub(_timple_replace, text)
