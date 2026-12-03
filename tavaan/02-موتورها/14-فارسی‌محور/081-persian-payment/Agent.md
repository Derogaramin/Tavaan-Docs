# Agent.md — پرداخت فارسی (Persian Payment)

> **شناسه:** DOC-ENG-PERSIAN-PAYMENT-AGENT · **جزء:** پرداخت فارسی (Persian Payment) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** پرداخت فارسی (Persian Payment)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-payment`
- **پیشوند DOC:** `DOC-ENG-PERSIAN-PAYMENT-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\PersianPaymentContract`)
- **گروه/لایه/فاز:** persian-first / 2 / 840
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-PAYMENT-01`, `DOC-ENG-PERSIAN-PAYMENT-02`, `DOC-ENG-PERSIAN-PAYMENT-03`, `DOC-ENG-PERSIAN-PAYMENT-04`, `DOC-ENG-PERSIAN-PAYMENT-05`, `DOC-ENG-PERSIAN-PAYMENT-06`, `DOC-ENG-PERSIAN-PAYMENT-07`, `DOC-ENG-PERSIAN-PAYMENT-08`, `DOC-ENG-PERSIAN-PAYMENT-09`, `DOC-ENG-PERSIAN-PAYMENT-10`, `DOC-ENG-PERSIAN-PAYMENT-11`, `DOC-ENG-PERSIAN-PAYMENT-12`, `DOC-ENG-PERSIAN-PAYMENT-13`, `DOC-ENG-PERSIAN-PAYMENT-14`, `DOC-ENG-PERSIAN-PAYMENT-15`, `DOC-ENG-PERSIAN-PAYMENT-16`, `DOC-ENG-PERSIAN-PAYMENT-17`، و `DOC-ENG-PERSIAN-PAYMENT-AGENT`.

## وابستگی‌ها

موتور 8 — Http Client (کلاینت HTTP)

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.persian-payment` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.persian-payment",
  "name": "Persian Payment",
  "persian_name": "پرداخت فارسی",
  "number": 81,
  "layer": 2,
  "phase": 840,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.http-client"
  ],
  "swappable": true
}
```

## رفتار انتظاری از ایجنت

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
