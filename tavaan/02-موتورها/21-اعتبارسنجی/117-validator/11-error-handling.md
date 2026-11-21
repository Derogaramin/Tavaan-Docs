# 11. مدیریت خطا — اعتبارسنج

> **شناسه:** DOC-ENG-VALIDATOR-11 · **جزء:** اعتبارسنج (Validator) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد اعتبارسنج

استثناهای اختصاصی: ValidationRuleException (RuleContract/RuleExecution/ErrorBag)؛ ValidationException. همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
