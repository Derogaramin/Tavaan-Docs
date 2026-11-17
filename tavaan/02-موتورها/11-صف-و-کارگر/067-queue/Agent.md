# Agent.md — صف (Queue)

> **شناسه:** DOC-ENG-QUEUE-AGENT · **جزء:** صف (Queue) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی صف است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** صف (Queue)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.queue`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-QUEUE-`
- **قرارداد:** `EngineContract`
- **گروه:** queue · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-QUEUE-01`, `DOC-ENG-QUEUE-02`, `DOC-ENG-QUEUE-03`, `DOC-ENG-QUEUE-04`, `DOC-ENG-QUEUE-05`, `DOC-ENG-QUEUE-06`, `DOC-ENG-QUEUE-07`, `DOC-ENG-QUEUE-08`, `DOC-ENG-QUEUE-09`, `DOC-ENG-QUEUE-10`, `DOC-ENG-QUEUE-11`, `DOC-ENG-QUEUE-12`, `DOC-ENG-QUEUE-13`, `DOC-ENG-QUEUE-14`, `DOC-ENG-QUEUE-15`, `DOC-ENG-QUEUE-16`, `DOC-ENG-QUEUE-17`، و `DOC-ENG-QUEUE-AGENT` (این فایل).

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## استثناهای اختصاصی

QueueException (Enqueue/Dequeue/Worker)؛ WorkerException (Start/Loop/Stop).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.queue",
  "name": "Queue",
  "persian_name": "صف",
  "number": 67,
  "layer": 2,
  "phase": 650,
  "group": "queue",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی صف، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-QUEUE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
