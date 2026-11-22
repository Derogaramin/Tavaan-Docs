# Agent.md — استقرار و CI/CD (Deployment & CI/CD)

> **شناسه:** DOC-ENG-DEPLOYMENT-AND-CICD-AGENT · **جزء:** استقرار و CI/CD (Deployment & CI/CD) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی استقرار و CI/CD است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** استقرار و CI/CD (Deployment & CI/CD)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.deployment-and-cicd`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-DEPLOYMENT-AND-CICD-`
- **قرارداد:** `EngineContract`
- **گروه:** devops · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-DEPLOYMENT-AND-CICD-01`, `DOC-ENG-DEPLOYMENT-AND-CICD-02`, `DOC-ENG-DEPLOYMENT-AND-CICD-03`, `DOC-ENG-DEPLOYMENT-AND-CICD-04`, `DOC-ENG-DEPLOYMENT-AND-CICD-05`, `DOC-ENG-DEPLOYMENT-AND-CICD-06`, `DOC-ENG-DEPLOYMENT-AND-CICD-07`, `DOC-ENG-DEPLOYMENT-AND-CICD-08`, `DOC-ENG-DEPLOYMENT-AND-CICD-09`, `DOC-ENG-DEPLOYMENT-AND-CICD-10`, `DOC-ENG-DEPLOYMENT-AND-CICD-11`, `DOC-ENG-DEPLOYMENT-AND-CICD-12`, `DOC-ENG-DEPLOYMENT-AND-CICD-13`, `DOC-ENG-DEPLOYMENT-AND-CICD-14`, `DOC-ENG-DEPLOYMENT-AND-CICD-15`, `DOC-ENG-DEPLOYMENT-AND-CICD-16`, `DOC-ENG-DEPLOYMENT-AND-CICD-17`، و `DOC-ENG-DEPLOYMENT-AND-CICD-AGENT` (این فایل).

## وابستگی‌ها

موتور 76 — CLI (خط فرمان)، موتور 85 — Test Runner (اجراکنندهٔ تست)، موتور 89 — Static Analyzer (تحلیل‌گر ایستا)، موتور 90 — Code Style (سبک کد)

## استثناهای اختصاصی

DeploymentException (Stage/Build/Release/Rollback)؛ CicdException (Pipeline/Gate).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.deployment-and-cicd",
  "name": "Deployment & CI/CD",
  "persian_name": "استقرار و CI/CD",
  "number": 124,
  "layer": 2,
  "phase": 1160,
  "group": "devops",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.cli",
    "engine.test-runner",
    "engine.static-analyzer",
    "engine.code-style"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی استقرار و CI/CD، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-DEPLOYMENT-AND-CICD-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
