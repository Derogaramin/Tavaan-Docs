# Agent.md — درایور کش فایل (File Cache Driver)

> **شناسه:** DOC-ENG-FILE-CACHE-DRIVER-AGENT · **جزء:** درایور کش فایل (File Cache Driver) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** درایور کش فایل (File Cache Driver)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.file-cache-driver`
- **پیشوند DOC:** `DOC-ENG-FILE-CACHE-DRIVER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\FileCacheDriverContract`)
- **گروه/لایه/فاز:** cache / 1 / 610
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-FILE-CACHE-DRIVER-01`, `DOC-ENG-FILE-CACHE-DRIVER-02`, `DOC-ENG-FILE-CACHE-DRIVER-03`, `DOC-ENG-FILE-CACHE-DRIVER-04`, `DOC-ENG-FILE-CACHE-DRIVER-05`, `DOC-ENG-FILE-CACHE-DRIVER-06`, `DOC-ENG-FILE-CACHE-DRIVER-07`, `DOC-ENG-FILE-CACHE-DRIVER-08`, `DOC-ENG-FILE-CACHE-DRIVER-09`, `DOC-ENG-FILE-CACHE-DRIVER-10`, `DOC-ENG-FILE-CACHE-DRIVER-11`, `DOC-ENG-FILE-CACHE-DRIVER-12`, `DOC-ENG-FILE-CACHE-DRIVER-13`, `DOC-ENG-FILE-CACHE-DRIVER-14`, `DOC-ENG-FILE-CACHE-DRIVER-15`, `DOC-ENG-FILE-CACHE-DRIVER-16`, `DOC-ENG-FILE-CACHE-DRIVER-17`، و `DOC-ENG-FILE-CACHE-DRIVER-AGENT`.

## وابستگی‌ها

موتور 62 — Cache (کش)، موتور 6 — File (فایل)

## استثناهای اختصاصی

CacheException (Driver/Invalidation/Serialization).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.file-cache-driver` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.file-cache-driver",
  "name": "File Cache Driver",
  "persian_name": "درایور کش فایل",
  "number": 63,
  "layer": 1,
  "phase": 610,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.cache",
    "engine.file"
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
