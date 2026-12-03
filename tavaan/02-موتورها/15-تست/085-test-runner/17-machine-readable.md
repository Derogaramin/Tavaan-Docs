# 17. خوانای ماشین — اجراکنندهٔ تست

> **شناسه:** DOC-ENG-TEST-RUNNER-17 · **جزء:** اجراکنندهٔ تست (Test Runner) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.test-runner`

## مانیفست کامل

```json
{
  "id": "engine.test-runner",
  "name": "Test Runner",
  "persian_name": "اجراکنندهٔ تست",
  "number": 85,
  "layer": 1,
  "phase": 1000,
  "group": "testing",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.test-runner` |
| name | Test Runner |
| persian_name | اجراکنندهٔ تست |
| contract | `EngineContract` |
| group | `testing` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
