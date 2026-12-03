# Agent.md — استقرار و CI/CD (Deployment & CI/CD)

> **شناسه:** DOC-ENG-DEPLOYMENT-AND-CICD-AGENT · **جزء:** استقرار و CI/CD (Deployment & CI/CD) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** استقرار و CI/CD (Deployment & CI/CD)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.deployment-and-cicd`
- **پیشوند DOC:** `DOC-ENG-DEPLOYMENT-AND-CICD-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\DeploymentAndCicdContract`)
- **گروه/لایه/فاز:** devops / 2 / 1160
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-DEPLOYMENT-AND-CICD-01`, `DOC-ENG-DEPLOYMENT-AND-CICD-02`, `DOC-ENG-DEPLOYMENT-AND-CICD-03`, `DOC-ENG-DEPLOYMENT-AND-CICD-04`, `DOC-ENG-DEPLOYMENT-AND-CICD-05`, `DOC-ENG-DEPLOYMENT-AND-CICD-06`, `DOC-ENG-DEPLOYMENT-AND-CICD-07`, `DOC-ENG-DEPLOYMENT-AND-CICD-08`, `DOC-ENG-DEPLOYMENT-AND-CICD-09`, `DOC-ENG-DEPLOYMENT-AND-CICD-10`, `DOC-ENG-DEPLOYMENT-AND-CICD-11`, `DOC-ENG-DEPLOYMENT-AND-CICD-12`, `DOC-ENG-DEPLOYMENT-AND-CICD-13`, `DOC-ENG-DEPLOYMENT-AND-CICD-14`, `DOC-ENG-DEPLOYMENT-AND-CICD-15`, `DOC-ENG-DEPLOYMENT-AND-CICD-16`, `DOC-ENG-DEPLOYMENT-AND-CICD-17`، و `DOC-ENG-DEPLOYMENT-AND-CICD-AGENT`.

## وابستگی‌ها

موتور 76 — CLI (خط فرمان)، موتور 85 — Test Runner (اجراکنندهٔ تست)، موتور 89 — Static Analyzer (تحلیل‌گر ایستا)، موتور 90 — Code Style (سبک کد)

## استثناهای اختصاصی

DeploymentException (Stage/Build/Release/Rollback)؛ CicdException (Pipeline/Gate).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.deployment-and-cicd` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
