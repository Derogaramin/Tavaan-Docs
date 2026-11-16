# 11. مدیریت خطا — درایور کش حافظه

> **شناسه:** DOC-ENG-MEMORY-CACHE-DRIVER-11 · **جزء:** درایور کش حافظه (Memory Cache Driver) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد درایور کش حافظه

استثناهای اختصاصی: CacheException (Driver/Invalidation/Serialization). همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
