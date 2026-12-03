# Agent.md — ذخیرهٔ رویداد (Event Store)

> **شناسه:** DOC-ENG-EVENT-STORE-AGENT · **جزء:** ذخیرهٔ رویداد (Event Store) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** ذخیرهٔ رویداد (Event Store)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.event-store`
- **پیشوند DOC:** `DOC-ENG-EVENT-STORE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\EventStoreContract`)
- **گروه/لایه/فاز:** event / 2 / 720
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-EVENT-STORE-01`, `DOC-ENG-EVENT-STORE-02`, `DOC-ENG-EVENT-STORE-03`, `DOC-ENG-EVENT-STORE-04`, `DOC-ENG-EVENT-STORE-05`, `DOC-ENG-EVENT-STORE-06`, `DOC-ENG-EVENT-STORE-07`, `DOC-ENG-EVENT-STORE-08`, `DOC-ENG-EVENT-STORE-09`, `DOC-ENG-EVENT-STORE-10`, `DOC-ENG-EVENT-STORE-11`, `DOC-ENG-EVENT-STORE-12`, `DOC-ENG-EVENT-STORE-13`, `DOC-ENG-EVENT-STORE-14`, `DOC-ENG-EVENT-STORE-15`, `DOC-ENG-EVENT-STORE-16`, `DOC-ENG-EVENT-STORE-17`، و `DOC-ENG-EVENT-STORE-AGENT`.

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 71 — Event Bus (اتوبوس رویداد)

## استثناهای اختصاصی

EventException (Publish/Subscribe/Schema/Dispatch).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.event-store` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.event-store",
  "name": "Event Store",
  "persian_name": "ذخیرهٔ رویداد",
  "number": 73,
  "layer": 2,
  "phase": 720,
  "group": "event",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.database",
    "engine.event-bus"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
