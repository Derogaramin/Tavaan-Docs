# 11. مدیریت خطا — کیسهٔ خطا

> **شناسه:** DOC-ENG-ERROR-BAG-11 · **جزء:** کیسهٔ خطا (Error Bag) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد کیسهٔ خطا

استثناهای اختصاصی: ValidationRuleException (RuleContract/RuleExecution/ErrorBag)؛ ValidationException. همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
