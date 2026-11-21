# 17. خوانای ماشین — کامپایلر قالب

> **شناسه:** DOC-ENG-TEMPLATE-COMPILER-17 · **جزء:** کامپایلر قالب (Template Compiler) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ کامپایلر قالب

شناسهٔ یکتا: `engine.template-compiler`

```json
{
  "id": "engine.template-compiler",
  "name": "Template Compiler",
  "persian_name": "کامپایلر قالب",
  "number": 99,
  "layer": 2,
  "phase": 1140,
  "group": "template",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```
