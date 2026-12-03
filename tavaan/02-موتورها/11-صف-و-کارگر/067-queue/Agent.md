# Agent.md — صف (Queue)

> **شناسه:** DOC-ENG-QUEUE-AGENT · **جزء:** صف (Queue) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** صف (Queue)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.queue`
- **پیشوند DOC:** `DOC-ENG-QUEUE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\QueueContract`)
- **گروه/لایه/فاز:** queue / 2 / 650
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-QUEUE-01`, `DOC-ENG-QUEUE-02`, `DOC-ENG-QUEUE-03`, `DOC-ENG-QUEUE-04`, `DOC-ENG-QUEUE-05`, `DOC-ENG-QUEUE-06`, `DOC-ENG-QUEUE-07`, `DOC-ENG-QUEUE-08`, `DOC-ENG-QUEUE-09`, `DOC-ENG-QUEUE-10`, `DOC-ENG-QUEUE-11`, `DOC-ENG-QUEUE-12`, `DOC-ENG-QUEUE-13`, `DOC-ENG-QUEUE-14`, `DOC-ENG-QUEUE-15`, `DOC-ENG-QUEUE-16`, `DOC-ENG-QUEUE-17`، و `DOC-ENG-QUEUE-AGENT`.

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## استثناهای اختصاصی

QueueException (Enqueue/Dequeue/Worker)؛ WorkerException (Start/Loop/Stop).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.queue` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
