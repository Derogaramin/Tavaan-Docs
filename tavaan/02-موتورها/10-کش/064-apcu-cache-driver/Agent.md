# Agent.md — درایور کش APCu (APCu Cache Driver)

> **شناسه:** DOC-ENG-APCU-CACHE-DRIVER-AGENT · **جزء:** درایور کش APCu (APCu Cache Driver) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** درایور کش APCu (APCu Cache Driver)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.apcu-cache-driver`
- **پیشوند DOC:** `DOC-ENG-APCU-CACHE-DRIVER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ApcuCacheDriverContract`)
- **گروه/لایه/فاز:** cache / 1 / 620
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-APCU-CACHE-DRIVER-01`, `DOC-ENG-APCU-CACHE-DRIVER-02`, `DOC-ENG-APCU-CACHE-DRIVER-03`, `DOC-ENG-APCU-CACHE-DRIVER-04`, `DOC-ENG-APCU-CACHE-DRIVER-05`, `DOC-ENG-APCU-CACHE-DRIVER-06`, `DOC-ENG-APCU-CACHE-DRIVER-07`, `DOC-ENG-APCU-CACHE-DRIVER-08`, `DOC-ENG-APCU-CACHE-DRIVER-09`, `DOC-ENG-APCU-CACHE-DRIVER-10`, `DOC-ENG-APCU-CACHE-DRIVER-11`, `DOC-ENG-APCU-CACHE-DRIVER-12`, `DOC-ENG-APCU-CACHE-DRIVER-13`, `DOC-ENG-APCU-CACHE-DRIVER-14`, `DOC-ENG-APCU-CACHE-DRIVER-15`, `DOC-ENG-APCU-CACHE-DRIVER-16`, `DOC-ENG-APCU-CACHE-DRIVER-17`، و `DOC-ENG-APCU-CACHE-DRIVER-AGENT`.

## وابستگی‌ها

موتور 62 — Cache (کش)

## استثناهای اختصاصی

CacheException (Driver/Invalidation/Serialization).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.apcu-cache-driver` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.apcu-cache-driver",
  "name": "APCu Cache Driver",
  "persian_name": "درایور کش APCu",
  "number": 64,
  "layer": 1,
  "phase": 620,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.cache"
  ],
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
