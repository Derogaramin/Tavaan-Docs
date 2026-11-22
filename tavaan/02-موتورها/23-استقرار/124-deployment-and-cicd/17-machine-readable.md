# 17. خوانای ماشین — استقرار و CI/CD

> **شناسه:** DOC-ENG-DEPLOYMENT-AND-CICD-17 · **جزء:** استقرار و CI/CD (Deployment & CI/CD) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ استقرار و CI/CD

شناسهٔ یکتا: `engine.deployment-and-cicd`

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
