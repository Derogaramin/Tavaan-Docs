# Agent.md — هماهنگ‌کنندهٔ معماری (Architecture Coordinator)

> **شناسه:** DOC-ENG-ARCHITECTURE-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ معماری (Architecture Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ معماری (Architecture Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.architecture-coordinator`
- **پیشوند DOC:** `DOC-ENG-ARCHITECTURE-COORDINATOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ArchitectureCoordinatorContract`)
- **گروه/لایه/فاز:** orchestration / 3 / 900
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ARCHITECTURE-COORDINATOR-01`, `DOC-ENG-ARCHITECTURE-COORDINATOR-02`, `DOC-ENG-ARCHITECTURE-COORDINATOR-03`, `DOC-ENG-ARCHITECTURE-COORDINATOR-04`, `DOC-ENG-ARCHITECTURE-COORDINATOR-05`, `DOC-ENG-ARCHITECTURE-COORDINATOR-06`, `DOC-ENG-ARCHITECTURE-COORDINATOR-07`, `DOC-ENG-ARCHITECTURE-COORDINATOR-08`, `DOC-ENG-ARCHITECTURE-COORDINATOR-09`, `DOC-ENG-ARCHITECTURE-COORDINATOR-10`, `DOC-ENG-ARCHITECTURE-COORDINATOR-11`, `DOC-ENG-ARCHITECTURE-COORDINATOR-12`, `DOC-ENG-ARCHITECTURE-COORDINATOR-13`, `DOC-ENG-ARCHITECTURE-COORDINATOR-14`, `DOC-ENG-ARCHITECTURE-COORDINATOR-15`, `DOC-ENG-ARCHITECTURE-COORDINATOR-16`, `DOC-ENG-ARCHITECTURE-COORDINATOR-17`، و `DOC-ENG-ARCHITECTURE-COORDINATOR-AGENT`.

## وابستگی‌ها

موتور 5 — Container (کانتینر)، موتور 49 — Manifest Coordinator (هماهنگ‌کنندهٔ مانیفست)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.architecture-coordinator` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.architecture-coordinator",
  "name": "Architecture Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ معماری",
  "number": 45,
  "layer": 3,
  "phase": 900,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.container",
    "engine.manifest-coordinator"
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
