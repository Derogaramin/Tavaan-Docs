# 11. مدیریت خطا — توزیع‌کنندهٔ رویداد

> **شناسه:** DOC-ENG-EVENT-DISPATCHER-11 · **جزء:** توزیع‌کنندهٔ رویداد (Event Dispatcher) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد توزیع‌کنندهٔ رویداد

استثناهای اختصاصی: EventException (Publish/Subscribe/Schema/Dispatch). همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
