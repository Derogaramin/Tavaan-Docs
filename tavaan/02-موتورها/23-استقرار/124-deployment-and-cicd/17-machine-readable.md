# 17. خوانای ماشین — استقرار و CI/CD

> **شناسه:** DOC-ENG-DEPLOYMENT-AND-CICD-17 · **جزء:** استقرار و CI/CD (Deployment & CI/CD) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.deployment-and-cicd`

## مانیفست کامل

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

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.deployment-and-cicd` |
| name | Deployment & CI/CD |
| persian_name | استقرار و CI/CD |
| contract | `EngineContract` |
| group | `devops` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
