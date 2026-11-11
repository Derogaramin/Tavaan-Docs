# 9. امنیت — محدودیت نرخ

> **شناسه:** DOC-ENG-RATE-LIMIT-09 · **جزء:** محدودیت نرخ (Rate Limit) · **جنبه:** امنیت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، ملاحظات امنیتی جزء را بررسی می‌کند. ممیزی امنیتی جزء را در مدل تهدید STRIDE و ماتریس تهدید ارزیابی می‌کند و کنترل‌های لازم را فهرست می‌کند. هیچ جزءی بدون ارزیابی امنیتی پذیرفته نمی‌شود.

## در مورد محدودیت نرخ

گروه security؛ استثناهای اختصاصی: AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound. ارزیابی امنیتی این موتور در ماتریس تهدید-موتور ثبت می‌شود.
