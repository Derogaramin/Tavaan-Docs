# Agent.md — یکپارچه‌سازی و Webhook (Integration & Webhook)

> **شناسه:** DOC-ENG-INTEGRATION-AND-WEBHOOK-AGENT · **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی یکپارچه‌سازی و Webhook است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.integration-and-webhook`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-INTEGRATION-AND-WEBHOOK-`
- **قرارداد:** `EngineContract`
- **گروه:** integration · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-INTEGRATION-AND-WEBHOOK-01`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-02`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-03`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-04`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-05`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-06`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-07`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-08`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-09`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-10`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-11`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-12`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-13`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-14`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-15`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-16`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-17`، و `DOC-ENG-INTEGRATION-AND-WEBHOOK-AGENT` (این فایل).

## وابستگی‌ها

موتور 8 — Http Client (کلاینت HTTP)، موتور 29 — Secret (اسرار)، موتور 67 — Queue (صف)، موتور 70 — Outbox (صندوق خروجی)

## استثناهای اختصاصی

IntegrationException (Api/Webhook/Signature/Retry/Async)؛ WebhookDuplicateException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.integration-and-webhook",
  "name": "Integration & Webhook",
  "persian_name": "یکپارچه‌سازی و Webhook",
  "number": 123,
  "layer": 2,
  "phase": 690,
  "group": "integration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.http-client",
    "engine.secret",
    "engine.queue",
    "engine.outbox"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی یکپارچه‌سازی و Webhook، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-INTEGRATION-AND-WEBHOOK-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
