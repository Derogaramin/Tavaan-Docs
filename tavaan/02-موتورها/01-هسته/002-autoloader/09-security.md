# 9. امنیت — بارگذار خودکار

> **شناسه:** DOC-ENG-AUTOLOADER-09 · **جزء:** بارگذار خودکار (Autoloader) · **جنبه:** امنیت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، ملاحظات امنیتی جزء را بررسی می‌کند. ممیزی امنیتی جزء را در مدل تهدید STRIDE و ماتریس تهدید ارزیابی می‌کند و کنترل‌های لازم را فهرست می‌کند. هیچ جزءی بدون ارزیابی امنیتی پذیرفته نمی‌شود.

## در مورد بارگذار خودکار

گروه kernel؛ استثناهای اختصاصی: BootstrapException (BootstrapPhase/BootstrapDependency/BootstrapEnvironment)؛ ContainerException (BindingNotFound/BindingCycle/BindingResolution)؛ AutoloaderException (ClassNotFound/ClassMap/Psr4). ارزیابی امنیتی این موتور در ماتریس تهدید-موتور ثبت می‌شود.
