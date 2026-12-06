"""مولّد تلقائياً — مكتبة scrapy_zyte_smartproxy لـ APL.

مكتبة scrapy_zyte_smartproxy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scrapy_zyte_smartproxy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCRAPY_ZYTE_SMARTPROXY_FUNCS = {
    "سكرابي_زيت_سمارتبروكسي_ميدليوار_زيت_سمارت_بروكسي_ميدليوار": "scrapy_zyte_smartproxy.middleware.ZyteSmartProxyMiddleware",
    "سكرابي_زيت_سمارتبروكسي_ميدليوار_زيت_سمارت_بروكسي_ميدليوار_افتح_سبيدير": "scrapy_zyte_smartproxy.middleware.ZyteSmartProxyMiddleware.open_spider",
    "سكرابي_زيت_سمارتبروكسي_ميدليوار_زيت_سمارت_بروكسي_ميدليوار_بروسيس_استثناء": "scrapy_zyte_smartproxy.middleware.ZyteSmartProxyMiddleware.process_exception",
    "سكرابي_زيت_سمارتبروكسي_ميدليوار_زيت_سمارت_بروكسي_ميدليوار_بروسيس_ريسبونس": "scrapy_zyte_smartproxy.middleware.ZyteSmartProxyMiddleware.process_response",
    "سكرابي_زيت_سمارتبروكسي_ميدليوار_زيت_سمارت_بروكسي_ميدليوار_بروسيس_ريكويست": "scrapy_zyte_smartproxy.middleware.ZyteSmartProxyMiddleware.process_request",
    "سكرابي_زيت_سمارتبروكسي_ميدليوار_زيت_سمارت_بروكسي_ميدليوار_جلب_بروكسياوث": "scrapy_zyte_smartproxy.middleware.ZyteSmartProxyMiddleware.get_proxyauth",
    "سكرابي_زيت_سمارتبروكسي_ميدليوار_زيت_سمارت_بروكسي_ميدليوار_فروم_كراولير": "scrapy_zyte_smartproxy.middleware.ZyteSmartProxyMiddleware.from_crawler",
    "سكرابي_زيت_سمارتبروكسي_ميدليوار_زيت_سمارت_بروكسي_ميدليوار_هل_ينابليد": "scrapy_zyte_smartproxy.middleware.ZyteSmartProxyMiddleware.is_enabled",
    "سكرابي_زيت_سمارتبروكسي_وتيلس_يكسب_باكوف": "scrapy_zyte_smartproxy.utils.exp_backoff",
}

SCRAPY_ZYTE_SMARTPROXY_CONSTS = {
}

IMPORT_MODULES = ['scrapy_zyte_smartproxy', 'scrapy_zyte_smartproxy.middleware', 'scrapy_zyte_smartproxy.utils']
IMPORT_CHECK = r"(?<![\w.])(?:scrapy_zyte_smartproxy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCRAPY_ZYTE_SMARTPROXY_HELP = [
    "# scrapy_zyte_smartproxy - مكتبة scrapy_zyte_smartproxy للغة APL",
]

_SCRAPY_ZYTE_SMARTPROXY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scrapy_zyte_smartproxy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCRAPY_ZYTE_SMARTPROXY_CONSTS:
        return SCRAPY_ZYTE_SMARTPROXY_CONSTS[word]
    if word in SCRAPY_ZYTE_SMARTPROXY_FUNCS:
        return SCRAPY_ZYTE_SMARTPROXY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCRAPY_ZYTE_SMARTPROXY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCRAPY_ZYTE_SMARTPROXY_TOKEN.sub(_scrapy_zyte_smartproxy_replace, text)
