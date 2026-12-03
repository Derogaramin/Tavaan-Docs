# Agent.md — اتوبوس رویداد (Event Bus)

> **شناسه:** DOC-ENG-EVENT-BUS-AGENT · **جزء:** اتوبوس رویداد (Event Bus) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** اتوبوس رویداد (Event Bus)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.event-bus`
- **پیشوند DOC:** `DOC-ENG-EVENT-BUS-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\EventBusContract`)
- **گروه/لایه/فاز:** event / 2 / 700
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-EVENT-BUS-01`, `DOC-ENG-EVENT-BUS-02`, `DOC-ENG-EVENT-BUS-03`, `DOC-ENG-EVENT-BUS-04`, `DOC-ENG-EVENT-BUS-05`, `DOC-ENG-EVENT-BUS-06`, `DOC-ENG-EVENT-BUS-07`, `DOC-ENG-EVENT-BUS-08`, `DOC-ENG-EVENT-BUS-09`, `DOC-ENG-EVENT-BUS-10`, `DOC-ENG-EVENT-BUS-11`, `DOC-ENG-EVENT-BUS-12`, `DOC-ENG-EVENT-BUS-13`, `DOC-ENG-EVENT-BUS-14`, `DOC-ENG-EVENT-BUS-15`, `DOC-ENG-EVENT-BUS-16`, `DOC-ENG-EVENT-BUS-17`، و `DOC-ENG-EVENT-BUS-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

EventException (Publish/Subscribe/Schema/Dispatch).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.event-bus` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.event-bus",
  "name": "Event Bus",
  "persian_name": "اتوبوس رویداد",
  "number": 71,
  "layer": 2,
  "phase": 700,
  "group": "event",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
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
