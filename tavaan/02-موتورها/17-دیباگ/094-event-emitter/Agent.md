# Agent.md — صدورکنندهٔ رویداد (Event Emitter)

> **شناسه:** DOC-ENG-EVENT-EMITTER-AGENT · **جزء:** صدورکنندهٔ رویداد (Event Emitter) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** صدورکنندهٔ رویداد (Event Emitter)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.event-emitter`
- **پیشوند DOC:** `DOC-ENG-EVENT-EMITTER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\EventEmitterContract`)
- **گروه/لایه/فاز:** debug / 2 / 1090
- **پروفایل/بقا:** dev / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-EVENT-EMITTER-01`, `DOC-ENG-EVENT-EMITTER-02`, `DOC-ENG-EVENT-EMITTER-03`, `DOC-ENG-EVENT-EMITTER-04`, `DOC-ENG-EVENT-EMITTER-05`, `DOC-ENG-EVENT-EMITTER-06`, `DOC-ENG-EVENT-EMITTER-07`, `DOC-ENG-EVENT-EMITTER-08`, `DOC-ENG-EVENT-EMITTER-09`, `DOC-ENG-EVENT-EMITTER-10`, `DOC-ENG-EVENT-EMITTER-11`, `DOC-ENG-EVENT-EMITTER-12`, `DOC-ENG-EVENT-EMITTER-13`, `DOC-ENG-EVENT-EMITTER-14`, `DOC-ENG-EVENT-EMITTER-15`, `DOC-ENG-EVENT-EMITTER-16`, `DOC-ENG-EVENT-EMITTER-17`، و `DOC-ENG-EVENT-EMITTER-AGENT`.

## وابستگی‌ها

موتور 71 — Event Bus (اتوبوس رویداد)

## استثناهای اختصاصی

DebugException (Dump/Profile/Emit).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.event-emitter` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.event-emitter",
  "name": "Event Emitter",
  "persian_name": "صدورکنندهٔ رویداد",
  "number": 94,
  "layer": 2,
  "phase": 1090,
  "group": "debug",
  "profile": [
    "dev"
  ],
  "survival": "non-vital",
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
