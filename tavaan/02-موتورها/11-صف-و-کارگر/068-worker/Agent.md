# Agent.md — کارگر (Worker)

> **شناسه:** DOC-ENG-WORKER-AGENT · **جزء:** کارگر (Worker) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی کارگر است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** کارگر (Worker)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.worker`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-WORKER-`
- **قرارداد:** `EngineContract`
- **گروه:** queue · **لایه:** 3 · **پروفایل:** ['full']

## شناسه‌های جنبه‌ای

`DOC-ENG-WORKER-01`, `DOC-ENG-WORKER-02`, `DOC-ENG-WORKER-03`, `DOC-ENG-WORKER-04`, `DOC-ENG-WORKER-05`, `DOC-ENG-WORKER-06`, `DOC-ENG-WORKER-07`, `DOC-ENG-WORKER-08`, `DOC-ENG-WORKER-09`, `DOC-ENG-WORKER-10`, `DOC-ENG-WORKER-11`, `DOC-ENG-WORKER-12`, `DOC-ENG-WORKER-13`, `DOC-ENG-WORKER-14`, `DOC-ENG-WORKER-15`, `DOC-ENG-WORKER-16`, `DOC-ENG-WORKER-17`، و `DOC-ENG-WORKER-AGENT` (این فایل).

## وابستگی‌ها

موتور 67 — Queue (صف)

## استثناهای اختصاصی

QueueException (Enqueue/Dequeue/Worker)؛ WorkerException (Start/Loop/Stop).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.worker",
  "name": "Worker",
  "persian_name": "کارگر",
  "number": 68,
  "layer": 3,
  "phase": 660,
  "group": "queue",
  "profile": [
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

هنگام پیاده‌سازی یا ممیزی کارگر، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-WORKER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
