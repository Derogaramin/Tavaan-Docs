# Agent.md — کلاینت HTTP (Http Client)

> **شناسه:** DOC-ENG-HTTP-CLIENT-AGENT · **جزء:** کلاینت HTTP (Http Client) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی کلاینت HTTP است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** کلاینت HTTP (Http Client)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.http-client`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-HTTP-CLIENT-`
- **قرارداد:** `EngineContract`
- **گروه:** io · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-HTTP-CLIENT-01`, `DOC-ENG-HTTP-CLIENT-02`, `DOC-ENG-HTTP-CLIENT-03`, `DOC-ENG-HTTP-CLIENT-04`, `DOC-ENG-HTTP-CLIENT-05`, `DOC-ENG-HTTP-CLIENT-06`, `DOC-ENG-HTTP-CLIENT-07`, `DOC-ENG-HTTP-CLIENT-08`, `DOC-ENG-HTTP-CLIENT-09`, `DOC-ENG-HTTP-CLIENT-10`, `DOC-ENG-HTTP-CLIENT-11`, `DOC-ENG-HTTP-CLIENT-12`, `DOC-ENG-HTTP-CLIENT-13`, `DOC-ENG-HTTP-CLIENT-14`, `DOC-ENG-HTTP-CLIENT-15`, `DOC-ENG-HTTP-CLIENT-16`, `DOC-ENG-HTTP-CLIENT-17`، و `DOC-ENG-HTTP-CLIENT-AGENT` (این فایل).

## وابستگی‌ها

موتور 7 — Stream (جریان)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.http-client",
  "name": "Http Client",
  "persian_name": "کلاینت HTTP",
  "number": 8,
  "layer": 2,
  "phase": 70,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.stream"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی کلاینت HTTP، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-HTTP-CLIENT-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
