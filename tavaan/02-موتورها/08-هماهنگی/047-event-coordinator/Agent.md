# Agent.md — هماهنگ‌کنندهٔ رویداد (Event Coordinator)

> **شناسه:** DOC-ENG-EVENT-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ رویداد (Event Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ رویداد (Event Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.event-coordinator`
- **پیشوند DOC:** `DOC-ENG-EVENT-COORDINATOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\EventCoordinatorContract`)
- **گروه/لایه/فاز:** orchestration / 3 / 920
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-EVENT-COORDINATOR-01`, `DOC-ENG-EVENT-COORDINATOR-02`, `DOC-ENG-EVENT-COORDINATOR-03`, `DOC-ENG-EVENT-COORDINATOR-04`, `DOC-ENG-EVENT-COORDINATOR-05`, `DOC-ENG-EVENT-COORDINATOR-06`, `DOC-ENG-EVENT-COORDINATOR-07`, `DOC-ENG-EVENT-COORDINATOR-08`, `DOC-ENG-EVENT-COORDINATOR-09`, `DOC-ENG-EVENT-COORDINATOR-10`, `DOC-ENG-EVENT-COORDINATOR-11`, `DOC-ENG-EVENT-COORDINATOR-12`, `DOC-ENG-EVENT-COORDINATOR-13`, `DOC-ENG-EVENT-COORDINATOR-14`, `DOC-ENG-EVENT-COORDINATOR-15`, `DOC-ENG-EVENT-COORDINATOR-16`, `DOC-ENG-EVENT-COORDINATOR-17`، و `DOC-ENG-EVENT-COORDINATOR-AGENT`.

## وابستگی‌ها

موتور 71 — Event Bus (اتوبوس رویداد)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.event-coordinator` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.event-coordinator",
  "name": "Event Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ رویداد",
  "number": 47,
  "layer": 3,
  "phase": 920,
  "group": "orchestration",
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
