# 17. خوانای ماشین — سازندهٔ فرم

> **شناسه:** DOC-ENG-FORM-BUILDER-17 · **جزء:** سازندهٔ فرم (Form Builder) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ سازندهٔ فرم

شناسهٔ یکتا: `engine.form-builder`

```json
{
  "id": "engine.form-builder",
  "name": "Form Builder",
  "persian_name": "سازندهٔ فرم",
  "number": 103,
  "layer": 2,
  "phase": 565,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view",
    "engine.validator"
  ],
  "swappable": false
}
```
