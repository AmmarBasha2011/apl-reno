"""مولّد تلقائياً — مكتبة reno لـ APL.

مكتبة reno للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية reno، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RENO_FUNCS = {
    "رينو_إعداد_إعداد": "reno.config.Config",
    "رينو_إعداد_إعداد_جلب_افتراضي": "reno.config.Config.get_default",
    "رينو_إعداد_إعداد_وفيريد": "reno.config.Config.override",
    "رينو_إعداد_إعداد_وفيريد_فروم_بارسيد_ارجس": "reno.config.Config.override_from_parsed_args",
    "رينو_إعداد_سيكتيون": "reno.config.Section",
    "رينو_إعداد_سيكتيون_فروم_راو_يامل": "reno.config.Section.from_raw_yaml",
    "رينو_إعداد_سيكتيون_هيدير_ونديرلين": "reno.config.Section.header_underline",
    "رينو_إعداد_وبت": "reno.config.Opt",
    "رينو_إنشاء_إنشاء_كمد": "reno.create.create_cmd",
    "رينو_ذاكرة_مؤقتة_اكتب_ذاكرة_مؤقتة_دب": "reno.cache.write_cache_db",
    "رينو_ذاكرة_مؤقتة_بويلد_ذاكرة_مؤقتة_دب": "reno.cache.build_cache_db",
    "رينو_ذاكرة_مؤقتة_ذاكرة_مؤقتة_كمد": "reno.cache.cache_cmd",
    "رينو_ريبورت_ريبورت_كمد": "reno.report.report_cmd",
    "رينو_سكانير_رينو_ريبو": "reno.scanner.RenoRepo",
    "رينو_سكانير_رينو_ريبو_جلب_تاجس_عند_كوميت": "reno.scanner.RenoRepo.get_tags_on_commit",
    "رينو_سكانير_رينو_ريبو_جلب_ملف_عند_كوميت": "reno.scanner.RenoRepo.get_file_at_commit",
    "رينو_سكانير_سكانير": "reno.scanner.Scanner",
    "رينو_سكانير_سكانير_أغلق": "reno.scanner.Scanner.close",
    "رينو_سكانير_سكانير_جلب_سيريس_برانتشيس": "reno.scanner.Scanner.get_series_branches",
    "رينو_سكانير_سكانير_جلب_فيرسيون_داتيس": "reno.scanner.Scanner.get_version_dates",
    "رينو_سكانير_سكانير_جلب_ملف_عند_كوميت": "reno.scanner.Scanner.get_file_at_commit",
    "رينو_سكانير_سكانير_جلب_نوتيس_حسب_فيرسيون": "reno.scanner.Scanner.get_notes_by_version",
    "رينو_سيتوب_كوماند_بويلد_رينو": "reno.setup_command.BuildReno",
    "رينو_سيتوب_كوماند_بويلد_رينو_شغّل": "reno.setup_command.BuildReno.run",
    "رينو_سيتوب_كوماند_بويلد_رينو_فيناليز_خيارات": "reno.setup_command.BuildReno.finalize_options",
    "رينو_سيتوب_كوماند_بويلد_رينو_ينيتياليز_خيارات": "reno.setup_command.BuildReno.initialize_options",
    "رينو_سيتوب_كوماند_حمّل_إعداد": "reno.setup_command.load_config",
    "رينو_سيمفير_سيمفير_التالي_كمد": "reno.semver.semver_next_cmd",
    "رينو_سيمفير_كومبوت_التالي_فيرسيون": "reno.semver.compute_next_version",
    "رينو_فورماتير_فورمات_ريبورت": "reno.formatter.format_report",
    "رينو_لودير_جلب_ذاكرة_مؤقتة_فيلينام": "reno.loader.get_cache_filename",
    "رينو_لودير_لودير": "reno.loader.Loader",
    "رينو_لودير_لودير_أغلق": "reno.loader.Loader.close",
    "رينو_لودير_لودير_بارس_نوت_ملف": "reno.loader.Loader.parse_note_file",
    "رينو_لودير_لودير_جلب_فيرسيون_تاريخ": "reno.loader.Loader.get_version_date",
    "رينو_ليستير_قائمة_كمد": "reno.lister.list_cmd",
    "رينو_لينتير_لينت_كمد": "reno.linter.lint_cmd",
    "رينو_مين_مين": "reno.main.main",
    "رينو_وتيلس_تشيك_اوتبوت": "reno.utils.check_output",
    "رينو_وتيلس_جلب_عشوائي_نص": "reno.utils.get_random_string",
}

RENO_CONSTS = {
    "رينو_ديفاولتس_NOTES_سوبدير": "reno.defaults.NOTES_SUBDIR",
    "رينو_ديفاولتس_REPO_ROOT": "reno.defaults.REPO_ROOT",
    "رينو_ديفاولتس_بريلود_سيكتيون_NAME": "reno.defaults.PRELUDE_SECTION_NAME",
    "رينو_ديفاولتس_تيمبلات": "reno.defaults.TEMPLATE",
    "رينو_ديفاولتس_ريليس_NOTES_سوبدير": "reno.defaults.RELEASE_NOTES_SUBDIR",
    "رينو_ديفاولتس_ريليس_NOTES_فيلينام": "reno.defaults.RELEASE_NOTES_FILENAME",
    "رينو_سيتوب_كوماند_كوماند_NAME": "reno.setup_command.COMMAND_NAME",
}

IMPORT_MODULES = ['reno', 'reno.cache', 'reno.config', 'reno.create', 'reno.defaults', 'reno.formatter', 'reno.linter', 'reno.lister', 'reno.loader', 'reno.main', 'reno.report', 'reno.scanner', 'reno.semver', 'reno.setup_command', 'reno.utils']
IMPORT_CHECK = r"(?<![\w.])(?:reno)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RENO_HELP = [
    "# reno - مكتبة reno للغة APL",
]

_RENO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _reno_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RENO_CONSTS:
        return RENO_CONSTS[word]
    if word in RENO_FUNCS:
        return RENO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RENO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RENO_TOKEN.sub(_reno_replace, text)
