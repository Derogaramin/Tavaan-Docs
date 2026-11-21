# 11. مدیریت خطا — یکپارچه‌سازی و Webhook

> **شناسه:** DOC-ENG-INTEGRATION-AND-WEBHOOK-11 · **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد یکپارچه‌سازی و Webhook

استثناهای اختصاصی: IntegrationException (Api/Webhook/Signature/Retry/Async)؛ WebhookDuplicateException. همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
