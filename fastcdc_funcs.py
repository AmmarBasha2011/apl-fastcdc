"""مولّد تلقائياً — مكتبة fastcdc لـ APL.

مكتبة fastcdc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastcdc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTCDC_FUNCS = {
    "فاستكدك_بينتشمارك_سيستيم_معلومات": "fastcdc.benchmark.system_info",
    "فاستكدك_فاستكدك_بي_سيل_ديف": "fastcdc.fastcdc_py.ceil_div",
    "فاستكدك_فاستكدك_بي_سينتير_حجم": "fastcdc.fastcdc_py.center_size",
    "فاستكدك_فاستكدك_بي_فاستكدك_بي": "fastcdc.fastcdc_py.fastcdc_py",
    "فاستكدك_فاستكدك_بي_كدك_وفسيت": "fastcdc.fastcdc_py.cdc_offset",
    "فاستكدك_فاستكدك_بي_لوجاريثم_2": "fastcdc.fastcdc_py.logarithm2",
    "فاستكدك_فاستكدك_بي_ماسك": "fastcdc.fastcdc_py.mask",
    "فاستكدك_فاستكدك_بي_مقطع": "fastcdc.fastcdc_py.Chunk",
    "فاستكدك_فاستكدك_بي_مقطع_جينيراتور": "fastcdc.fastcdc_py.chunk_generator",
    "فاستكدك_فاستكدك_سي_مقطع": "fastcdc.fastcdc_cy.Chunk",
    "فاستكدك_وتيلس_افتراضي_هيلب": "fastcdc.utils.DefaultHelp",
    "فاستكدك_وتيلس_افتراضي_هيلب_بارس_ارجس": "fastcdc.utils.DefaultHelp.parse_args",
    "فاستكدك_وتيلس_تكرار_فيليس": "fastcdc.utils.iter_files",
    "فاستكدك_وتيلس_جلب_ميموريفيو": "fastcdc.utils.get_memoryview",
    "فاستكدك_وتيلس_سوبورتيد_هاشيس": "fastcdc.utils.supported_hashes",
    "فاستكدك_وتيلس_سيل_ديف": "fastcdc.utils.ceil_div",
    "فاستكدك_وتيلس_سينتير_حجم": "fastcdc.utils.center_size",
    "فاستكدك_وتيلس_لوجاريثم_2": "fastcdc.utils.logarithm2",
    "فاستكدك_وتيلس_ماسك": "fastcdc.utils.mask",
    "فاستكدك_وريجينال_فاست_CDC": "fastcdc.original.FastCDC",
    "فاستكدك_وريجينال_فاست_CDC_جديد": "fastcdc.original.FastCDC.new",
    "فاستكدك_وريجينال_فاست_CDC_كوت": "fastcdc.original.FastCDC.cut",
    "فاستكدك_وريجينال_مقطع": "fastcdc.original.Chunk",
}

FASTCDC_CONSTS = {
    "فاستكدك_فاستكدك_بي_ماكسيموم_MAX": "fastcdc.fastcdc_py.MAXIMUM_MAX",
    "فاستكدك_فاستكدك_بي_ماكسيموم_MIN": "fastcdc.fastcdc_py.MAXIMUM_MIN",
    "فاستكدك_فاستكدك_بي_متوسط_MAX": "fastcdc.fastcdc_py.AVERAGE_MAX",
    "فاستكدك_فاستكدك_بي_متوسط_MIN": "fastcdc.fastcdc_py.AVERAGE_MIN",
    "فاستكدك_فاستكدك_بي_مينيموم_MAX": "fastcdc.fastcdc_py.MINIMUM_MAX",
    "فاستكدك_فاستكدك_بي_مينيموم_MIN": "fastcdc.fastcdc_py.MINIMUM_MIN",
    "فاستكدك_كونست_ماكسيموم_MAX": "fastcdc.const.MAXIMUM_MAX",
    "فاستكدك_كونست_ماكسيموم_MIN": "fastcdc.const.MAXIMUM_MIN",
    "فاستكدك_كونست_متوسط_MAX": "fastcdc.const.AVERAGE_MAX",
    "فاستكدك_كونست_متوسط_MIN": "fastcdc.const.AVERAGE_MIN",
    "فاستكدك_كونست_مينيموم_MAX": "fastcdc.const.MINIMUM_MAX",
    "فاستكدك_كونست_مينيموم_MIN": "fastcdc.const.MINIMUM_MIN",
    "فاستكدك_وريجينال_اكسيس_READ": "fastcdc.original.ACCESS_READ",
    "فاستكدك_وريجينال_ماكسيموم_MAX": "fastcdc.original.MAXIMUM_MAX",
    "فاستكدك_وريجينال_ماكسيموم_MIN": "fastcdc.original.MAXIMUM_MIN",
    "فاستكدك_وريجينال_متوسط_MAX": "fastcdc.original.AVERAGE_MAX",
    "فاستكدك_وريجينال_متوسط_MIN": "fastcdc.original.AVERAGE_MIN",
    "فاستكدك_وريجينال_مينيموم_MAX": "fastcdc.original.MINIMUM_MAX",
    "فاستكدك_وريجينال_مينيموم_MIN": "fastcdc.original.MINIMUM_MIN",
}

IMPORT_MODULES = ['fastcdc', 'fastcdc.benchmark', 'fastcdc.const', 'fastcdc.fastcdc_cy', 'fastcdc.fastcdc_py', 'fastcdc.original', 'fastcdc.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fastcdc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTCDC_HELP = [
    "# fastcdc - مكتبة fastcdc للغة APL",
]

_FASTCDC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastcdc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTCDC_CONSTS:
        return FASTCDC_CONSTS[word]
    if word in FASTCDC_FUNCS:
        return FASTCDC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTCDC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTCDC_TOKEN.sub(_fastcdc_replace, text)
