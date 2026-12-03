# Agent.md — درایور کش Redis (Redis Cache Driver)

> **شناسه:** DOC-ENG-REDIS-CACHE-DRIVER-AGENT · **جزء:** درایور کش Redis (Redis Cache Driver) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** درایور کش Redis (Redis Cache Driver)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.redis-cache-driver`
- **پیشوند DOC:** `DOC-ENG-REDIS-CACHE-DRIVER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\RedisCacheDriverContract`)
- **گروه/لایه/فاز:** cache / 2 / 630
- **پروفایل/بقا:** full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-REDIS-CACHE-DRIVER-01`, `DOC-ENG-REDIS-CACHE-DRIVER-02`, `DOC-ENG-REDIS-CACHE-DRIVER-03`, `DOC-ENG-REDIS-CACHE-DRIVER-04`, `DOC-ENG-REDIS-CACHE-DRIVER-05`, `DOC-ENG-REDIS-CACHE-DRIVER-06`, `DOC-ENG-REDIS-CACHE-DRIVER-07`, `DOC-ENG-REDIS-CACHE-DRIVER-08`, `DOC-ENG-REDIS-CACHE-DRIVER-09`, `DOC-ENG-REDIS-CACHE-DRIVER-10`, `DOC-ENG-REDIS-CACHE-DRIVER-11`, `DOC-ENG-REDIS-CACHE-DRIVER-12`, `DOC-ENG-REDIS-CACHE-DRIVER-13`, `DOC-ENG-REDIS-CACHE-DRIVER-14`, `DOC-ENG-REDIS-CACHE-DRIVER-15`, `DOC-ENG-REDIS-CACHE-DRIVER-16`, `DOC-ENG-REDIS-CACHE-DRIVER-17`، و `DOC-ENG-REDIS-CACHE-DRIVER-AGENT`.

## وابستگی‌ها

موتور 62 — Cache (کش)

## استثناهای اختصاصی

CacheException (Driver/Invalidation/Serialization).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.redis-cache-driver` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.redis-cache-driver",
  "name": "Redis Cache Driver",
  "persian_name": "درایور کش Redis",
  "number": 65,
  "layer": 2,
  "phase": 630,
  "group": "cache",
  "profile": [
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
