# Agent.md — یکپارچه‌سازی و Webhook (Integration & Webhook)

> **شناسه:** DOC-ENG-INTEGRATION-AND-WEBHOOK-AGENT · **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.integration-and-webhook`
- **پیشوند DOC:** `DOC-ENG-INTEGRATION-AND-WEBHOOK-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\IntegrationAndWebhookContract`)
- **گروه/لایه/فاز:** integration / 2 / 690
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-INTEGRATION-AND-WEBHOOK-01`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-02`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-03`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-04`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-05`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-06`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-07`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-08`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-09`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-10`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-11`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-12`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-13`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-14`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-15`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-16`, `DOC-ENG-INTEGRATION-AND-WEBHOOK-17`، و `DOC-ENG-INTEGRATION-AND-WEBHOOK-AGENT`.

## وابستگی‌ها

موتور 8 — Http Client (کلاینت HTTP)، موتور 29 — Secret (اسرار)، موتور 67 — Queue (صف)، موتور 70 — Outbox (صندوق خروجی)

## استثناهای اختصاصی

IntegrationException (Api/Webhook/Signature/Retry/Async)؛ WebhookDuplicateException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.integration-and-webhook` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
