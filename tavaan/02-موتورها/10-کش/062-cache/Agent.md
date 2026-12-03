# Agent.md — کش (Cache)

> **شناسه:** DOC-ENG-CACHE-AGENT · **جزء:** کش (Cache) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** کش (Cache)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.cache`
- **پیشوند DOC:** `DOC-ENG-CACHE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\CacheContract`)
- **گروه/لایه/فاز:** cache / 1 / 600
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-CACHE-01`, `DOC-ENG-CACHE-02`, `DOC-ENG-CACHE-03`, `DOC-ENG-CACHE-04`, `DOC-ENG-CACHE-05`, `DOC-ENG-CACHE-06`, `DOC-ENG-CACHE-07`, `DOC-ENG-CACHE-08`, `DOC-ENG-CACHE-09`, `DOC-ENG-CACHE-10`, `DOC-ENG-CACHE-11`, `DOC-ENG-CACHE-12`, `DOC-ENG-CACHE-13`, `DOC-ENG-CACHE-14`, `DOC-ENG-CACHE-15`, `DOC-ENG-CACHE-16`, `DOC-ENG-CACHE-17`، و `DOC-ENG-CACHE-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

CacheException (Driver/Invalidation/Serialization).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.cache` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.cache",
  "name": "Cache",
  "persian_name": "کش",
  "number": 62,
  "layer": 1,
  "phase": 600,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": true
}
```

## رفتار انتظاری از ایجنت

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
