Last updated: 2026-12-07

# مكتبة reno للغة APL

مكتبة reno للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `reno`.

## التثبيت

```
عمار مكتبة تحميل reno
```

أو من داخل مشروعك:

```apl
استورد reno
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `reno`، فلازم تكون متسطبة:

```
pip install reno
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 40، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رينو_إعداد_إعداد` | `reno.config.Config` | دالة |
| `رينو_إعداد_إعداد_جلب_افتراضي` | `reno.config.Config.get_default` | دالة |
| `رينو_إعداد_إعداد_وفيريد` | `reno.config.Config.override` | دالة |
| `رينو_إعداد_إعداد_وفيريد_فروم_بارسيد_ارجس` | `reno.config.Config.override_from_parsed_args` | دالة |
| `رينو_إعداد_سيكتيون` | `reno.config.Section` | دالة |
| `رينو_إعداد_سيكتيون_فروم_راو_يامل` | `reno.config.Section.from_raw_yaml` | دالة |
| `رينو_إعداد_سيكتيون_هيدير_ونديرلين` | `reno.config.Section.header_underline` | دالة |
| `رينو_إعداد_وبت` | `reno.config.Opt` | دالة |
| `رينو_إنشاء_إنشاء_كمد` | `reno.create.create_cmd` | دالة |
| `رينو_ذاكرة_مؤقتة_اكتب_ذاكرة_مؤقتة_دب` | `reno.cache.write_cache_db` | دالة |
| `رينو_ذاكرة_مؤقتة_بويلد_ذاكرة_مؤقتة_دب` | `reno.cache.build_cache_db` | دالة |
| `رينو_ذاكرة_مؤقتة_ذاكرة_مؤقتة_كمد` | `reno.cache.cache_cmd` | دالة |
| `رينو_ريبورت_ريبورت_كمد` | `reno.report.report_cmd` | دالة |
| `رينو_سكانير_رينو_ريبو` | `reno.scanner.RenoRepo` | دالة |
| `رينو_سكانير_رينو_ريبو_جلب_تاجس_عند_كوميت` | `reno.scanner.RenoRepo.get_tags_on_commit` | دالة |
| `رينو_سكانير_رينو_ريبو_جلب_ملف_عند_كوميت` | `reno.scanner.RenoRepo.get_file_at_commit` | دالة |
| `رينو_سكانير_سكانير` | `reno.scanner.Scanner` | دالة |
| `رينو_سكانير_سكانير_أغلق` | `reno.scanner.Scanner.close` | دالة |
| `رينو_سكانير_سكانير_جلب_سيريس_برانتشيس` | `reno.scanner.Scanner.get_series_branches` | دالة |
| `رينو_سكانير_سكانير_جلب_فيرسيون_داتيس` | `reno.scanner.Scanner.get_version_dates` | دالة |
| `رينو_سكانير_سكانير_جلب_ملف_عند_كوميت` | `reno.scanner.Scanner.get_file_at_commit` | دالة |
| `رينو_سكانير_سكانير_جلب_نوتيس_حسب_فيرسيون` | `reno.scanner.Scanner.get_notes_by_version` | دالة |
| `رينو_سيتوب_كوماند_بويلد_رينو` | `reno.setup_command.BuildReno` | دالة |
| `رينو_سيتوب_كوماند_بويلد_رينو_شغّل` | `reno.setup_command.BuildReno.run` | دالة |
| `رينو_سيتوب_كوماند_بويلد_رينو_فيناليز_خيارات` | `reno.setup_command.BuildReno.finalize_options` | دالة |
| `رينو_سيتوب_كوماند_بويلد_رينو_ينيتياليز_خيارات` | `reno.setup_command.BuildReno.initialize_options` | دالة |
| `رينو_سيتوب_كوماند_حمّل_إعداد` | `reno.setup_command.load_config` | دالة |
| `رينو_سيمفير_سيمفير_التالي_كمد` | `reno.semver.semver_next_cmd` | دالة |
| `رينو_سيمفير_كومبوت_التالي_فيرسيون` | `reno.semver.compute_next_version` | دالة |
| `رينو_فورماتير_فورمات_ريبورت` | `reno.formatter.format_report` | دالة |
| `رينو_لودير_جلب_ذاكرة_مؤقتة_فيلينام` | `reno.loader.get_cache_filename` | دالة |
| `رينو_لودير_لودير` | `reno.loader.Loader` | دالة |
| `رينو_لودير_لودير_أغلق` | `reno.loader.Loader.close` | دالة |
| `رينو_لودير_لودير_بارس_نوت_ملف` | `reno.loader.Loader.parse_note_file` | دالة |
| `رينو_لودير_لودير_جلب_فيرسيون_تاريخ` | `reno.loader.Loader.get_version_date` | دالة |
| `رينو_ليستير_قائمة_كمد` | `reno.lister.list_cmd` | دالة |
| `رينو_لينتير_لينت_كمد` | `reno.linter.lint_cmd` | دالة |
| `رينو_مين_مين` | `reno.main.main` | دالة |
| `رينو_وتيلس_تشيك_اوتبوت` | `reno.utils.check_output` | دالة |
| `رينو_وتيلس_جلب_عشوائي_نص` | `reno.utils.get_random_string` | دالة |
| `رينو_ديفاولتس_NOTES_سوبدير` | `reno.defaults.NOTES_SUBDIR` | ثابت |
| `رينو_ديفاولتس_REPO_ROOT` | `reno.defaults.REPO_ROOT` | ثابت |
| `رينو_ديفاولتس_بريلود_سيكتيون_NAME` | `reno.defaults.PRELUDE_SECTION_NAME` | ثابت |
| `رينو_ديفاولتس_تيمبلات` | `reno.defaults.TEMPLATE` | ثابت |
| `رينو_ديفاولتس_ريليس_NOTES_سوبدير` | `reno.defaults.RELEASE_NOTES_SUBDIR` | ثابت |
| `رينو_ديفاولتس_ريليس_NOTES_فيلينام` | `reno.defaults.RELEASE_NOTES_FILENAME` | ثابت |
| `رينو_سيتوب_كوماند_كوماند_NAME` | `reno.setup_command.COMMAND_NAME` | ثابت |
