# Agent.md — صندوق خروجی (Outbox)

> **شناسه:** DOC-ENG-OUTBOX-AGENT · **جزء:** صندوق خروجی (Outbox) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** صندوق خروجی (Outbox)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.outbox`
- **پیشوند DOC:** `DOC-ENG-OUTBOX-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\OutboxContract`)
- **گروه/لایه/فاز:** queue / 2 / 680
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-OUTBOX-01`, `DOC-ENG-OUTBOX-02`, `DOC-ENG-OUTBOX-03`, `DOC-ENG-OUTBOX-04`, `DOC-ENG-OUTBOX-05`, `DOC-ENG-OUTBOX-06`, `DOC-ENG-OUTBOX-07`, `DOC-ENG-OUTBOX-08`, `DOC-ENG-OUTBOX-09`, `DOC-ENG-OUTBOX-10`, `DOC-ENG-OUTBOX-11`, `DOC-ENG-OUTBOX-12`, `DOC-ENG-OUTBOX-13`, `DOC-ENG-OUTBOX-14`, `DOC-ENG-OUTBOX-15`, `DOC-ENG-OUTBOX-16`, `DOC-ENG-OUTBOX-17`، و `DOC-ENG-OUTBOX-AGENT`.

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 71 — Event Bus (اتوبوس رویداد)

## استثناهای اختصاصی

QueueException (Enqueue/Dequeue/Worker)؛ WorkerException (Start/Loop/Stop).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.outbox` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
