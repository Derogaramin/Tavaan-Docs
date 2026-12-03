# Agent.md — درایور کش حافظه (Memory Cache Driver)

> **شناسه:** DOC-ENG-MEMORY-CACHE-DRIVER-AGENT · **جزء:** درایور کش حافظه (Memory Cache Driver) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** درایور کش حافظه (Memory Cache Driver)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.memory-cache-driver`
- **پیشوند DOC:** `DOC-ENG-MEMORY-CACHE-DRIVER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\MemoryCacheDriverContract`)
- **گروه/لایه/فاز:** cache / 1 / 640
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-MEMORY-CACHE-DRIVER-01`, `DOC-ENG-MEMORY-CACHE-DRIVER-02`, `DOC-ENG-MEMORY-CACHE-DRIVER-03`, `DOC-ENG-MEMORY-CACHE-DRIVER-04`, `DOC-ENG-MEMORY-CACHE-DRIVER-05`, `DOC-ENG-MEMORY-CACHE-DRIVER-06`, `DOC-ENG-MEMORY-CACHE-DRIVER-07`, `DOC-ENG-MEMORY-CACHE-DRIVER-08`, `DOC-ENG-MEMORY-CACHE-DRIVER-09`, `DOC-ENG-MEMORY-CACHE-DRIVER-10`, `DOC-ENG-MEMORY-CACHE-DRIVER-11`, `DOC-ENG-MEMORY-CACHE-DRIVER-12`, `DOC-ENG-MEMORY-CACHE-DRIVER-13`, `DOC-ENG-MEMORY-CACHE-DRIVER-14`, `DOC-ENG-MEMORY-CACHE-DRIVER-15`, `DOC-ENG-MEMORY-CACHE-DRIVER-16`, `DOC-ENG-MEMORY-CACHE-DRIVER-17`، و `DOC-ENG-MEMORY-CACHE-DRIVER-AGENT`.

## وابستگی‌ها

موتور 62 — Cache (کش)

## استثناهای اختصاصی

CacheException (Driver/Invalidation/Serialization).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.memory-cache-driver` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.memory-cache-driver",
  "name": "Memory Cache Driver",
  "persian_name": "درایور کش حافظه",
  "number": 66,
  "layer": 1,
  "phase": 640,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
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
