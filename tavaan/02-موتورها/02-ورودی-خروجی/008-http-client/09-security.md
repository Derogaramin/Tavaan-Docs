# 9. امنیت — کلاینت HTTP

> **شناسه:** DOC-ENG-HTTP-CLIENT-09 · **جزء:** کلاینت HTTP (Http Client) · **جنبه:** امنیت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، ملاحظات امنیتی جزء را بررسی می‌کند. ممیزی امنیتی جزء را در مدل تهدید STRIDE و ماتریس تهدید ارزیابی می‌کند و کنترل‌های لازم را فهرست می‌کند. هیچ جزءی بدون ارزیابی امنیتی پذیرفته نمی‌شود.

## در مورد کلاینت HTTP

گروه io؛ استثناهای اختصاصی: FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled). ارزیابی امنیتی این موتور در ماتریس تهدید-موتور ثبت می‌شود.
