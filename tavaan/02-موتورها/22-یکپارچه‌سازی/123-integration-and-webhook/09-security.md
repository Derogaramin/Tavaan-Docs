# 9. امنیت — یکپارچه‌سازی و Webhook

> **شناسه:** DOC-ENG-INTEGRATION-AND-WEBHOOK-09 · **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook) · **جنبه:** امنیت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، ملاحظات امنیتی جزء را بررسی می‌کند. ممیزی امنیتی جزء را در مدل تهدید STRIDE و ماتریس تهدید ارزیابی می‌کند و کنترل‌های لازم را فهرست می‌کند. هیچ جزءی بدون ارزیابی امنیتی پذیرفته نمی‌شود.

## در مورد یکپارچه‌سازی و Webhook

گروه integration؛ استثناهای اختصاصی: IntegrationException (Api/Webhook/Signature/Retry/Async)؛ WebhookDuplicateException. ارزیابی امنیتی این موتور در ماتریس تهدید-موتور ثبت می‌شود.
