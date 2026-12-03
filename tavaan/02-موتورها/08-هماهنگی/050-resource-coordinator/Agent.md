# Agent.md — هماهنگ‌کنندهٔ منابع (Resource Coordinator)

> **شناسه:** DOC-ENG-RESOURCE-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ منابع (Resource Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ منابع (Resource Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.resource-coordinator`
- **پیشوند DOC:** `DOC-ENG-RESOURCE-COORDINATOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ResourceCoordinatorContract`)
- **گروه/لایه/فاز:** orchestration / 3 / 950
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-RESOURCE-COORDINATOR-01`, `DOC-ENG-RESOURCE-COORDINATOR-02`, `DOC-ENG-RESOURCE-COORDINATOR-03`, `DOC-ENG-RESOURCE-COORDINATOR-04`, `DOC-ENG-RESOURCE-COORDINATOR-05`, `DOC-ENG-RESOURCE-COORDINATOR-06`, `DOC-ENG-RESOURCE-COORDINATOR-07`, `DOC-ENG-RESOURCE-COORDINATOR-08`, `DOC-ENG-RESOURCE-COORDINATOR-09`, `DOC-ENG-RESOURCE-COORDINATOR-10`, `DOC-ENG-RESOURCE-COORDINATOR-11`, `DOC-ENG-RESOURCE-COORDINATOR-12`, `DOC-ENG-RESOURCE-COORDINATOR-13`, `DOC-ENG-RESOURCE-COORDINATOR-14`, `DOC-ENG-RESOURCE-COORDINATOR-15`, `DOC-ENG-RESOURCE-COORDINATOR-16`, `DOC-ENG-RESOURCE-COORDINATOR-17`، و `DOC-ENG-RESOURCE-COORDINATOR-AGENT`.

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.resource-coordinator` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.resource-coordinator",
  "name": "Resource Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ منابع",
  "number": 50,
  "layer": 3,
  "phase": 950,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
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
