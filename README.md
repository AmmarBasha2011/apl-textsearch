Last updated: 2026-12-04

# مكتبة textsearch للغة APL

مكتبة textsearch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `textsearch`.

## التثبيت

```
عمار مكتبة تحميل textsearch
```

أو من داخل مشروعك:

```apl
استورد textsearch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `textsearch`، فلازم تكون متسطبة:

```
pip install textsearch
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 32، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيكستسيرتش_TS_نتيجة` | `textsearch.TSResult` | دالة |
| `تيكستسيرتش_إلى_سينتينك_كاس` | `textsearch.to_sentence_case` | دالة |
| `تيكستسيرتش_ديتيرمين_كاس` | `textsearch.determine_case` | دالة |
| `تيكستسيرتش_نص_سيرتش` | `textsearch.TextSearch` | دالة |
| `تيكستسيرتش_نص_سيرتش_أضف` | `textsearch.TextSearch.add` | دالة |
| `تيكستسيرتش_نص_سيرتش_أضف_تويت_مينتيون` | `textsearch.TextSearch.add_tweet_mention` | دالة |
| `تيكستسيرتش_نص_سيرتش_أضف_تويت_هاشتاج` | `textsearch.TextSearch.add_tweet_hashtag` | دالة |
| `تيكستسيرتش_نص_سيرتش_أضف_تويتير_هاندلير` | `textsearch.TextSearch.add_twitter_handler` | دالة |
| `تيكستسيرتش_نص_سيرتش_أضف_ريجيكس_هاندلير` | `textsearch.TextSearch.add_regex_handler` | دالة |
| `تيكستسيرتش_نص_سيرتش_أضف_سينسيتيف` | `textsearch.TextSearch.add_sensitive` | دالة |
| `تيكستسيرتش_نص_سيرتش_أضف_سينسيتيف_نص` | `textsearch.TextSearch.add_sensitive_string` | دالة |
| `تيكستسيرتش_نص_سيرتش_أضف_سينسيتيف_وبجيكت` | `textsearch.TextSearch.add_sensitive_object` | دالة |
| `تيكستسيرتش_نص_سيرتش_أضف_هتب_هاندلير` | `textsearch.TextSearch.add_http_handler` | دالة |
| `تيكستسيرتش_نص_سيرتش_أضف_واحد` | `textsearch.TextSearch.add_one` | دالة |
| `تيكستسيرتش_نص_سيرتش_أضف_يجنور` | `textsearch.TextSearch.add_ignore` | دالة |
| `تيكستسيرتش_نص_سيرتش_أضف_ينسينسيتيف` | `textsearch.TextSearch.add_insensitive` | دالة |
| `تيكستسيرتش_نص_سيرتش_إلى_تس` | `textsearch.TextSearch.to_ts` | دالة |
| `تيكستسيرتش_نص_سيرتش_احذف` | `textsearch.TextSearch.remove` | دالة |
| `تيكستسيرتش_نص_سيرتش_باوندس_تشيك` | `textsearch.TextSearch.bounds_check` | دالة |
| `تيكستسيرتش_نص_سيرتش_بريفيكس_ريجيكس_هاندلير` | `textsearch.TextSearch.prefix_regex_handler` | دالة |
| `تيكستسيرتش_نص_سيرتش_بوستفيكس_ريجيكس_هاندلير` | `textsearch.TextSearch.postfix_regex_handler` | دالة |
| `تيكستسيرتش_نص_سيرتش_بويلد_اوتوماتون` | `textsearch.TextSearch.build_automaton` | دالة |
| `تيكستسيرتش_نص_سيرتش_جد_وفيرلابينج` | `textsearch.TextSearch.find_overlapping` | دالة |
| `تيكستسيرتش_نص_سيرتش_جلب_يكستراكتيون_فن` | `textsearch.TextSearch.get_extraction_fn` | دالة |
| `تيكستسيرتش_نص_سيرتش_ريبلاك` | `textsearch.TextSearch.replace` | دالة |
| `تيكستسيرتش_نص_سيرتش_فيندال` | `textsearch.TextSearch.findall` | دالة |
| `تيكستسيرتش_نص_سيرتش_يحتوي` | `textsearch.TextSearch.contains` | دالة |
| `تيكستسيرتش_نص_سيرتش_يكستراكت_نص` | `textsearch.TextSearch.extract_str` | دالة |
| `تيكستسيرتش_نص_سيرتش_يكستراكت_وبجيكت` | `textsearch.TextSearch.extract_object` | دالة |
| `تيكستسيرتش_نص_سيرتش_يكستراكت_ينسينسيتيف_طابق` | `textsearch.TextSearch.extract_insensitive_match` | دالة |
| `تيكستسيرتش_نص_سيرتش_يكستراكت_ينسينسيتيف_نورم` | `textsearch.TextSearch.extract_insensitive_norm` | دالة |
| `تيكستسيرتش_نص_سيرتش_يكستراكت_ينسينسيتيف_وبجيكت` | `textsearch.TextSearch.extract_insensitive_object` | دالة |
