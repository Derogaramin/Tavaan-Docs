# Agent.md — صندوق خروجی (Outbox)

> **شناسه:** DOC-ENG-OUTBOX-AGENT · **جزء:** صندوق خروجی (Outbox) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی صندوق خروجی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** صندوق خروجی (Outbox)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.outbox`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-OUTBOX-`
- **قرارداد:** `EngineContract`
- **گروه:** queue · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-OUTBOX-01`, `DOC-ENG-OUTBOX-02`, `DOC-ENG-OUTBOX-03`, `DOC-ENG-OUTBOX-04`, `DOC-ENG-OUTBOX-05`, `DOC-ENG-OUTBOX-06`, `DOC-ENG-OUTBOX-07`, `DOC-ENG-OUTBOX-08`, `DOC-ENG-OUTBOX-09`, `DOC-ENG-OUTBOX-10`, `DOC-ENG-OUTBOX-11`, `DOC-ENG-OUTBOX-12`, `DOC-ENG-OUTBOX-13`, `DOC-ENG-OUTBOX-14`, `DOC-ENG-OUTBOX-15`, `DOC-ENG-OUTBOX-16`, `DOC-ENG-OUTBOX-17`، و `DOC-ENG-OUTBOX-AGENT` (این فایل).

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 71 — Event Bus (اتوبوس رویداد)

## استثناهای اختصاصی

QueueException (Enqueue/Dequeue/Worker)؛ WorkerException (Start/Loop/Stop).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.outbox",
  "name": "Outbox",
  "persian_name": "صندوق خروجی",
  "number": 70,
  "layer": 2,
  "phase": 680,
  "group": "queue",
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

هنگام پیاده‌سازی یا ممیزی صندوق خروجی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-OUTBOX-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
