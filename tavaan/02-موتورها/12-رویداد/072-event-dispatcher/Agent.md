# Agent.md — توزیع‌کنندهٔ رویداد (Event Dispatcher)

> **شناسه:** DOC-ENG-EVENT-DISPATCHER-AGENT · **جزء:** توزیع‌کنندهٔ رویداد (Event Dispatcher) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** توزیع‌کنندهٔ رویداد (Event Dispatcher)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.event-dispatcher`
- **پیشوند DOC:** `DOC-ENG-EVENT-DISPATCHER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\EventDispatcherContract`)
- **گروه/لایه/فاز:** event / 2 / 710
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-EVENT-DISPATCHER-01`, `DOC-ENG-EVENT-DISPATCHER-02`, `DOC-ENG-EVENT-DISPATCHER-03`, `DOC-ENG-EVENT-DISPATCHER-04`, `DOC-ENG-EVENT-DISPATCHER-05`, `DOC-ENG-EVENT-DISPATCHER-06`, `DOC-ENG-EVENT-DISPATCHER-07`, `DOC-ENG-EVENT-DISPATCHER-08`, `DOC-ENG-EVENT-DISPATCHER-09`, `DOC-ENG-EVENT-DISPATCHER-10`, `DOC-ENG-EVENT-DISPATCHER-11`, `DOC-ENG-EVENT-DISPATCHER-12`, `DOC-ENG-EVENT-DISPATCHER-13`, `DOC-ENG-EVENT-DISPATCHER-14`, `DOC-ENG-EVENT-DISPATCHER-15`, `DOC-ENG-EVENT-DISPATCHER-16`, `DOC-ENG-EVENT-DISPATCHER-17`، و `DOC-ENG-EVENT-DISPATCHER-AGENT`.

## وابستگی‌ها

موتور 71 — Event Bus (اتوبوس رویداد)

## استثناهای اختصاصی

EventException (Publish/Subscribe/Schema/Dispatch).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.event-dispatcher` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.event-dispatcher",
  "name": "Event Dispatcher",
  "persian_name": "توزیع‌کنندهٔ رویداد",
  "number": 72,
  "layer": 2,
  "phase": 710,
  "group": "event",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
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
