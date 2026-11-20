# 11. مدیریت خطا — محافظ منسوخی

> **شناسه:** DOC-ENG-DEPRECATION-GUARD-11 · **جزء:** محافظ منسوخی (Deprecation Guard) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد محافظ منسوخی

استثناهای اختصاصی: AnalyzerException (Static/Style/Deprecation). همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
