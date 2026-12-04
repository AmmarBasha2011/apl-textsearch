"""مولّد تلقائياً — مكتبة textsearch لـ APL.

مكتبة textsearch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textsearch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTSEARCH_FUNCS = {
    "تيكستسيرتش_TS_نتيجة": "textsearch.TSResult",
    "تيكستسيرتش_إلى_سينتينك_كاس": "textsearch.to_sentence_case",
    "تيكستسيرتش_ديتيرمين_كاس": "textsearch.determine_case",
    "تيكستسيرتش_نص_سيرتش": "textsearch.TextSearch",
    "تيكستسيرتش_نص_سيرتش_أضف": "textsearch.TextSearch.add",
    "تيكستسيرتش_نص_سيرتش_أضف_تويت_مينتيون": "textsearch.TextSearch.add_tweet_mention",
    "تيكستسيرتش_نص_سيرتش_أضف_تويت_هاشتاج": "textsearch.TextSearch.add_tweet_hashtag",
    "تيكستسيرتش_نص_سيرتش_أضف_تويتير_هاندلير": "textsearch.TextSearch.add_twitter_handler",
    "تيكستسيرتش_نص_سيرتش_أضف_ريجيكس_هاندلير": "textsearch.TextSearch.add_regex_handler",
    "تيكستسيرتش_نص_سيرتش_أضف_سينسيتيف": "textsearch.TextSearch.add_sensitive",
    "تيكستسيرتش_نص_سيرتش_أضف_سينسيتيف_نص": "textsearch.TextSearch.add_sensitive_string",
    "تيكستسيرتش_نص_سيرتش_أضف_سينسيتيف_وبجيكت": "textsearch.TextSearch.add_sensitive_object",
    "تيكستسيرتش_نص_سيرتش_أضف_هتب_هاندلير": "textsearch.TextSearch.add_http_handler",
    "تيكستسيرتش_نص_سيرتش_أضف_واحد": "textsearch.TextSearch.add_one",
    "تيكستسيرتش_نص_سيرتش_أضف_يجنور": "textsearch.TextSearch.add_ignore",
    "تيكستسيرتش_نص_سيرتش_أضف_ينسينسيتيف": "textsearch.TextSearch.add_insensitive",
    "تيكستسيرتش_نص_سيرتش_إلى_تس": "textsearch.TextSearch.to_ts",
    "تيكستسيرتش_نص_سيرتش_احذف": "textsearch.TextSearch.remove",
    "تيكستسيرتش_نص_سيرتش_باوندس_تشيك": "textsearch.TextSearch.bounds_check",
    "تيكستسيرتش_نص_سيرتش_بريفيكس_ريجيكس_هاندلير": "textsearch.TextSearch.prefix_regex_handler",
    "تيكستسيرتش_نص_سيرتش_بوستفيكس_ريجيكس_هاندلير": "textsearch.TextSearch.postfix_regex_handler",
    "تيكستسيرتش_نص_سيرتش_بويلد_اوتوماتون": "textsearch.TextSearch.build_automaton",
    "تيكستسيرتش_نص_سيرتش_جد_وفيرلابينج": "textsearch.TextSearch.find_overlapping",
    "تيكستسيرتش_نص_سيرتش_جلب_يكستراكتيون_فن": "textsearch.TextSearch.get_extraction_fn",
    "تيكستسيرتش_نص_سيرتش_ريبلاك": "textsearch.TextSearch.replace",
    "تيكستسيرتش_نص_سيرتش_فيندال": "textsearch.TextSearch.findall",
    "تيكستسيرتش_نص_سيرتش_يحتوي": "textsearch.TextSearch.contains",
    "تيكستسيرتش_نص_سيرتش_يكستراكت_نص": "textsearch.TextSearch.extract_str",
    "تيكستسيرتش_نص_سيرتش_يكستراكت_وبجيكت": "textsearch.TextSearch.extract_object",
    "تيكستسيرتش_نص_سيرتش_يكستراكت_ينسينسيتيف_طابق": "textsearch.TextSearch.extract_insensitive_match",
    "تيكستسيرتش_نص_سيرتش_يكستراكت_ينسينسيتيف_نورم": "textsearch.TextSearch.extract_insensitive_norm",
    "تيكستسيرتش_نص_سيرتش_يكستراكت_ينسينسيتيف_وبجيكت": "textsearch.TextSearch.extract_insensitive_object",
}

TEXTSEARCH_CONSTS = {
}

IMPORT_MODULES = ['textsearch']
IMPORT_CHECK = r"(?<![\w.])(?:textsearch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTSEARCH_HELP = [
    "# textsearch - مكتبة textsearch للغة APL",
]

_TEXTSEARCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textsearch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTSEARCH_CONSTS:
        return TEXTSEARCH_CONSTS[word]
    if word in TEXTSEARCH_FUNCS:
        return TEXTSEARCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTSEARCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTSEARCH_TOKEN.sub(_textsearch_replace, text)
