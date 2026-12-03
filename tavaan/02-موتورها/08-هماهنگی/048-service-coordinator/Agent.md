# Agent.md — هماهنگ‌کنندهٔ سرویس (Service Coordinator)

> **شناسه:** DOC-ENG-SERVICE-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ سرویس (Service Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ سرویس (Service Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.service-coordinator`
- **پیشوند DOC:** `DOC-ENG-SERVICE-COORDINATOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ServiceCoordinatorContract`)
- **گروه/لایه/فاز:** orchestration / 3 / 930
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-SERVICE-COORDINATOR-01`, `DOC-ENG-SERVICE-COORDINATOR-02`, `DOC-ENG-SERVICE-COORDINATOR-03`, `DOC-ENG-SERVICE-COORDINATOR-04`, `DOC-ENG-SERVICE-COORDINATOR-05`, `DOC-ENG-SERVICE-COORDINATOR-06`, `DOC-ENG-SERVICE-COORDINATOR-07`, `DOC-ENG-SERVICE-COORDINATOR-08`, `DOC-ENG-SERVICE-COORDINATOR-09`, `DOC-ENG-SERVICE-COORDINATOR-10`, `DOC-ENG-SERVICE-COORDINATOR-11`, `DOC-ENG-SERVICE-COORDINATOR-12`, `DOC-ENG-SERVICE-COORDINATOR-13`, `DOC-ENG-SERVICE-COORDINATOR-14`, `DOC-ENG-SERVICE-COORDINATOR-15`, `DOC-ENG-SERVICE-COORDINATOR-16`, `DOC-ENG-SERVICE-COORDINATOR-17`، و `DOC-ENG-SERVICE-COORDINATOR-AGENT`.

## وابستگی‌ها

موتور 5 — Container (کانتینر)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.service-coordinator` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.service-coordinator",
  "name": "Service Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ سرویس",
  "number": 48,
  "layer": 3,
  "phase": 930,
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
