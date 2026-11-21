# 11. مدیریت خطا — کمکی قالب

> **شناسه:** DOC-ENG-TEMPLATE-HELPER-11 · **جزء:** کمکی قالب (Template Helper) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد کمکی قالب

استثناهای اختصاصی: TemplateException (Compile/Partial/Inheritance). همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
