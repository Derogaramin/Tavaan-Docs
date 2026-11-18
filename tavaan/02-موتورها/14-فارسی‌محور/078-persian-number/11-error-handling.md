# 11. مدیریت خطا — اعداد فارسی

> **شناسه:** DOC-ENG-PERSIAN-NUMBER-11 · **جزء:** اعداد فارسی (Persian Number) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد اعداد فارسی

استثناهای اختصاصی: PersianFirstException (Date/Number/Payment/Sms/Post/Validation). همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
