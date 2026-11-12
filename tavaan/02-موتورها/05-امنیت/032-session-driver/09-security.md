# 9. امنیت — درایور نشست

> **شناسه:** DOC-ENG-SESSION-DRIVER-09 · **جزء:** درایور نشست (Session Driver) · **جنبه:** امنیت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، ملاحظات امنیتی جزء را بررسی می‌کند. ممیزی امنیتی جزء را در مدل تهدید STRIDE و ماتریس تهدید ارزیابی می‌کند و کنترل‌های لازم را فهرست می‌کند. هیچ جزءی بدون ارزیابی امنیتی پذیرفته نمی‌شود.

## در مورد درایور نشست

گروه security؛ استثناهای اختصاصی: AccessException (Authentication/Authorization/CSRF/RateLimit)؛ SecurityException (Encryption/Hashing/Password/Captcha)؛ SecretNotFound. ارزیابی امنیتی این موتور در ماتریس تهدید-موتور ثبت می‌شود.
