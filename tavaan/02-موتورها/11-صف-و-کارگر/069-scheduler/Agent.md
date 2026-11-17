# Agent.md — زمان‌بند (Scheduler)

> **شناسه:** DOC-ENG-SCHEDULER-AGENT · **جزء:** زمان‌بند (Scheduler) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی زمان‌بند است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** زمان‌بند (Scheduler)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.scheduler`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-SCHEDULER-`
- **قرارداد:** `EngineContract`
- **گروه:** queue · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-SCHEDULER-01`, `DOC-ENG-SCHEDULER-02`, `DOC-ENG-SCHEDULER-03`, `DOC-ENG-SCHEDULER-04`, `DOC-ENG-SCHEDULER-05`, `DOC-ENG-SCHEDULER-06`, `DOC-ENG-SCHEDULER-07`, `DOC-ENG-SCHEDULER-08`, `DOC-ENG-SCHEDULER-09`, `DOC-ENG-SCHEDULER-10`, `DOC-ENG-SCHEDULER-11`, `DOC-ENG-SCHEDULER-12`, `DOC-ENG-SCHEDULER-13`, `DOC-ENG-SCHEDULER-14`, `DOC-ENG-SCHEDULER-15`, `DOC-ENG-SCHEDULER-16`, `DOC-ENG-SCHEDULER-17`، و `DOC-ENG-SCHEDULER-AGENT` (این فایل).

## وابستگی‌ها

موتور 67 — Queue (صف)

## استثناهای اختصاصی

QueueException (Enqueue/Dequeue/Worker)؛ WorkerException (Start/Loop/Stop).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.scheduler",
  "name": "Scheduler",
  "persian_name": "زمان‌بند",
  "number": 69,
  "layer": 2,
  "phase": 670,
  "group": "queue",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.queue"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی زمان‌بند، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-SCHEDULER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
