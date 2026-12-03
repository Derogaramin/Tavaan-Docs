# 17. خوانای ماشین — کامپایلر قالب

> **شناسه:** DOC-ENG-TEMPLATE-COMPILER-17 · **جزء:** کامپایلر قالب (Template Compiler) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.template-compiler`

## مانیفست کامل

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

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.template-compiler` |
| name | Template Compiler |
| persian_name | کامپایلر قالب |
| contract | `EngineContract` |
| group | `template` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
