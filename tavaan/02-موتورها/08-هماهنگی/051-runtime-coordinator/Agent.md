# Agent.md — هماهنگ‌کنندهٔ Runtime (Runtime Coordinator)

> **شناسه:** DOC-ENG-RUNTIME-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ Runtime (Runtime Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ Runtime (Runtime Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.runtime-coordinator`
- **پیشوند DOC:** `DOC-ENG-RUNTIME-COORDINATOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\RuntimeCoordinatorContract`)
- **گروه/لایه/فاز:** orchestration / 3 / 960
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-RUNTIME-COORDINATOR-01`, `DOC-ENG-RUNTIME-COORDINATOR-02`, `DOC-ENG-RUNTIME-COORDINATOR-03`, `DOC-ENG-RUNTIME-COORDINATOR-04`, `DOC-ENG-RUNTIME-COORDINATOR-05`, `DOC-ENG-RUNTIME-COORDINATOR-06`, `DOC-ENG-RUNTIME-COORDINATOR-07`, `DOC-ENG-RUNTIME-COORDINATOR-08`, `DOC-ENG-RUNTIME-COORDINATOR-09`, `DOC-ENG-RUNTIME-COORDINATOR-10`, `DOC-ENG-RUNTIME-COORDINATOR-11`, `DOC-ENG-RUNTIME-COORDINATOR-12`, `DOC-ENG-RUNTIME-COORDINATOR-13`, `DOC-ENG-RUNTIME-COORDINATOR-14`, `DOC-ENG-RUNTIME-COORDINATOR-15`, `DOC-ENG-RUNTIME-COORDINATOR-16`, `DOC-ENG-RUNTIME-COORDINATOR-17`، و `DOC-ENG-RUNTIME-COORDINATOR-AGENT`.

## وابستگی‌ها

موتور 5 — Container (کانتینر)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.runtime-coordinator` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.runtime-coordinator",
  "name": "Runtime Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ Runtime",
  "number": 51,
  "layer": 3,
  "phase": 960,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.container"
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
