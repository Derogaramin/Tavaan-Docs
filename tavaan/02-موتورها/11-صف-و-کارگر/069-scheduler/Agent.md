# Agent.md — زمان‌بند (Scheduler)

> **شناسه:** DOC-ENG-SCHEDULER-AGENT · **جزء:** زمان‌بند (Scheduler) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** زمان‌بند (Scheduler)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.scheduler`
- **پیشوند DOC:** `DOC-ENG-SCHEDULER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\SchedulerContract`)
- **گروه/لایه/فاز:** queue / 2 / 670
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-SCHEDULER-01`, `DOC-ENG-SCHEDULER-02`, `DOC-ENG-SCHEDULER-03`, `DOC-ENG-SCHEDULER-04`, `DOC-ENG-SCHEDULER-05`, `DOC-ENG-SCHEDULER-06`, `DOC-ENG-SCHEDULER-07`, `DOC-ENG-SCHEDULER-08`, `DOC-ENG-SCHEDULER-09`, `DOC-ENG-SCHEDULER-10`, `DOC-ENG-SCHEDULER-11`, `DOC-ENG-SCHEDULER-12`, `DOC-ENG-SCHEDULER-13`, `DOC-ENG-SCHEDULER-14`, `DOC-ENG-SCHEDULER-15`, `DOC-ENG-SCHEDULER-16`, `DOC-ENG-SCHEDULER-17`، و `DOC-ENG-SCHEDULER-AGENT`.

## وابستگی‌ها

موتور 67 — Queue (صف)

## استثناهای اختصاصی

QueueException (Enqueue/Dequeue/Worker)؛ WorkerException (Start/Loop/Stop).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.scheduler` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
