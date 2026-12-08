"""مولّد تلقائياً — مكتبة fastmarkdocs لـ APL.

مكتبة fastmarkdocs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastmarkdocs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTMARKDOCS_FUNCS = {
    "فاستماركدوكس_أنواع_API_لينك": "fastmarkdocs.types.APILink",
    "فاستماركدوكس_أنواع_HTTP_ميثود": "fastmarkdocs.types.HTTPMethod",
    "فاستماركدوكس_أنواع_افتح_API_ينهانسيمينت_إعداد": "fastmarkdocs.types.OpenAPIEnhancementConfig",
    "فاستماركدوكس_أنواع_باراميتير_دوكومينتاتيون": "fastmarkdocs.types.ParameterDocumentation",
    "فاستماركدوكس_أنواع_تاج_ديسكريبتيون": "fastmarkdocs.types.TagDescription",
    "فاستماركدوكس_أنواع_دوكومينتاتيون_إحصاءات": "fastmarkdocs.types.DocumentationStats",
    "فاستماركدوكس_أنواع_دوكومينتاتيون_بيانات": "fastmarkdocs.types.DocumentationData",
    "فاستماركدوكس_أنواع_ريسبونس_يكسامبل": "fastmarkdocs.types.ResponseExample",
    "فاستماركدوكس_أنواع_فاليداتيون_خطأ": "fastmarkdocs.types.ValidationError",
    "فاستماركدوكس_أنواع_كود_عينة": "fastmarkdocs.types.CodeSample",
    "فاستماركدوكس_أنواع_كود_عينة_تيمبلات": "fastmarkdocs.types.CodeSampleTemplate",
    "فاستماركدوكس_أنواع_كود_لانجواج": "fastmarkdocs.types.CodeLanguage",
    "فاستماركدوكس_أنواع_ماركدون_دوكومينتاتيون_إعداد": "fastmarkdocs.types.MarkdownDocumentationConfig",
    "فاستماركدوكس_أنواع_يندبوينت_دوكومينتاتيون": "fastmarkdocs.types.EndpointDocumentation",
    "فاستماركدوكس_أنواع_ينهانسيمينت_نتيجة": "fastmarkdocs.types.EnhancementResult",
    "فاستماركدوكس_دوكومينتاتيون_لودير_ماركدون_دوكومينتاتيون_لودير": "fastmarkdocs.documentation_loader.MarkdownDocumentationLoader",
    "فاستماركدوكس_دوكومينتاتيون_لودير_ماركدون_دوكومينتاتيون_لودير_امسح_ذاكرة_مؤقتة": "fastmarkdocs.documentation_loader.MarkdownDocumentationLoader.clear_cache",
    "فاستماركدوكس_دوكومينتاتيون_لودير_ماركدون_دوكومينتاتيون_لودير_بارس_ماركدون_ملف": "fastmarkdocs.documentation_loader.MarkdownDocumentationLoader.parse_markdown_file",
    "فاستماركدوكس_دوكومينتاتيون_لودير_ماركدون_دوكومينتاتيون_لودير_جلب_إحصاءات": "fastmarkdocs.documentation_loader.MarkdownDocumentationLoader.get_stats",
    "فاستماركدوكس_دوكومينتاتيون_لودير_ماركدون_دوكومينتاتيون_لودير_حمّل_دوكومينتاتيون": "fastmarkdocs.documentation_loader.MarkdownDocumentationLoader.load_documentation",
    "فاستماركدوكس_سكافولدير_باراميتير_معلومات": "fastmarkdocs.scaffolder.ParameterInfo",
    "فاستماركدوكس_سكافولدير_دوكومينتاتيون_ينيتياليزير": "fastmarkdocs.scaffolder.DocumentationInitializer",
    "فاستماركدوكس_سكافولدير_دوكومينتاتيون_ينيتياليزير_ينيتياليز": "fastmarkdocs.scaffolder.DocumentationInitializer.initialize",
    "فاستماركدوكس_سكافولدير_راوتير_معلومات": "fastmarkdocs.scaffolder.RouterInfo",
    "فاستماركدوكس_سكافولدير_فاست_API_يندبوينت_سكانير": "fastmarkdocs.scaffolder.FastAPIEndpointScanner",
    "فاستماركدوكس_سكافولدير_فاست_API_يندبوينت_سكانير_سكان_ديريكتوري": "fastmarkdocs.scaffolder.FastAPIEndpointScanner.scan_directory",
    "فاستماركدوكس_سكافولدير_كلي_إنشاء_بارسير": "fastmarkdocs.scaffolder_cli.create_parser",
    "فاستماركدوكس_سكافولدير_كلي_فاليدات_ارجومينتس": "fastmarkdocs.scaffolder_cli.validate_arguments",
    "فاستماركدوكس_سكافولدير_كلي_فورمات_جسون_اوتبوت": "fastmarkdocs.scaffolder_cli.format_json_output",
    "فاستماركدوكس_سكافولدير_كلي_فورمات_نص_اوتبوت": "fastmarkdocs.scaffolder_cli.format_text_output",
    "فاستماركدوكس_سكافولدير_كلي_مين": "fastmarkdocs.scaffolder_cli.main",
    "فاستماركدوكس_سكافولدير_ماركدون_سكافولد_جينيراتور": "fastmarkdocs.scaffolder.MarkdownScaffoldGenerator",
    "فاستماركدوكس_سكافولدير_ماركدون_سكافولد_جينيراتور_جينيرات_سكافولدينج": "fastmarkdocs.scaffolder.MarkdownScaffoldGenerator.generate_scaffolding",
    "فاستماركدوكس_سكافولدير_يندبوينت_معلومات": "fastmarkdocs.scaffolder.EndpointInfo",
    "فاستماركدوكس_كود_سامبليس_جينيرات_كود_سامبليس_فور_يندبوينت": "fastmarkdocs.code_samples.generate_code_samples_for_endpoint",
    "فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور": "fastmarkdocs.code_samples.CodeSampleGenerator",
    "فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_بيثون_عينة": "fastmarkdocs.code_samples.CodeSampleGenerator.generate_python_sample",
    "فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_تيبيسكريبت_عينة": "fastmarkdocs.code_samples.CodeSampleGenerator.generate_typescript_sample",
    "فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_جافا_عينة": "fastmarkdocs.code_samples.CodeSampleGenerator.generate_java_sample",
    "فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_جافاسكريبت_عينة": "fastmarkdocs.code_samples.CodeSampleGenerator.generate_javascript_sample",
    "فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_جو_عينة": "fastmarkdocs.code_samples.CodeSampleGenerator.generate_go_sample",
    "فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_روبي_عينة": "fastmarkdocs.code_samples.CodeSampleGenerator.generate_ruby_sample",
    "فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_سامبليس_فور_يندبوينت": "fastmarkdocs.code_samples.CodeSampleGenerator.generate_samples_for_endpoint",
    "فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_فب_عينة": "fastmarkdocs.code_samples.CodeSampleGenerator.generate_php_sample",
    "فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_كشارب_عينة": "fastmarkdocs.code_samples.CodeSampleGenerator.generate_csharp_sample",
    "فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_كورل_عينة": "fastmarkdocs.code_samples.CodeSampleGenerator.generate_curl_sample",
    "فاستماركدوكس_لينتير_دوكومينتاتيون_لينتير": "fastmarkdocs.linter.DocumentationLinter",
    "فاستماركدوكس_لينتير_دوكومينتاتيون_لينتير_لينت": "fastmarkdocs.linter.DocumentationLinter.lint",
    "فاستماركدوكس_لينتير_كلي_جد_إعداد_ملف": "fastmarkdocs.linter_cli.find_config_file",
    "فاستماركدوكس_لينتير_كلي_شغّل_سبيك_جينيراتور": "fastmarkdocs.linter_cli.run_spec_generator",
    "فاستماركدوكس_لينتير_كلي_فورمات_ريسولتس": "fastmarkdocs.linter_cli.format_results",
    "فاستماركدوكس_لينتير_كلي_لينتير_إعداد": "fastmarkdocs.linter_cli.LinterConfig",
    "فاستماركدوكس_لينتير_كلي_لينتير_إعداد_حمّل_فروم_ملف": "fastmarkdocs.linter_cli.LinterConfig.load_from_file",
    "فاستماركدوكس_لينتير_كلي_لينتير_إعداد_شاولد_استثناء_يندبوينت": "fastmarkdocs.linter_cli.LinterConfig.should_exclude_endpoint",
    "فاستماركدوكس_لينتير_كلي_مين": "fastmarkdocs.linter_cli.main",
    "فاستماركدوكس_وبينابي_ينهانسير_افتح_API_ينهانسير": "fastmarkdocs.openapi_enhancer.OpenAPIEnhancer",
    "فاستماركدوكس_وبينابي_ينهانسير_افتح_API_ينهانسير_ينهانك_وبينابي_ستشيما": "fastmarkdocs.openapi_enhancer.OpenAPIEnhancer.enhance_openapi_schema",
    "فاستماركدوكس_وبينابي_ينهانسير_ينهانك_وبينابي_ويث_دوكس": "fastmarkdocs.openapi_enhancer.enhance_openapi_with_docs",
    "فاستماركدوكس_وتيلس_جد_ماركدون_فيليس": "fastmarkdocs.utils.find_markdown_files",
    "فاستماركدوكس_وتيلس_سانيتيز_فيلينام": "fastmarkdocs.utils.sanitize_filename",
    "فاستماركدوكس_وتيلس_فاليدات_ماركدون_ستروكتور": "fastmarkdocs.utils.validate_markdown_structure",
    "فاستماركدوكس_وتيلس_نورماليز_مسار": "fastmarkdocs.utils.normalize_path",
    "فاستماركدوكس_وتيلس_يكستراكت_كود_سامبليس": "fastmarkdocs.utils.extract_code_samples",
    "فاستماركدوكس_وتيلس_يكستراكت_يندبوينت_معلومات": "fastmarkdocs.utils.extract_endpoint_info",
    "فاستماركدوكس_يكسيبتيونس_افتح_API_ينهانسيمينت_خطأ": "fastmarkdocs.exceptions.OpenAPIEnhancementError",
    "فاستماركدوكس_يكسيبتيونس_تيمبلات_خطأ": "fastmarkdocs.exceptions.TemplateError",
    "فاستماركدوكس_يكسيبتيونس_دوكومينتاتيون_حمّل_خطأ": "fastmarkdocs.exceptions.DocumentationLoadError",
    "فاستماركدوكس_يكسيبتيونس_فاست_API_ماركدون_دوكس_خطأ": "fastmarkdocs.exceptions.FastAPIMarkdownDocsError",
    "فاستماركدوكس_يكسيبتيونس_فاليداتيون_خطأ": "fastmarkdocs.exceptions.ValidationError",
    "فاستماركدوكس_يكسيبتيونس_كود_عينة_جينيراتيون_خطأ": "fastmarkdocs.exceptions.CodeSampleGenerationError",
    "فاستماركدوكس_يكسيبتيونس_كونفيجوراتيون_خطأ": "fastmarkdocs.exceptions.ConfigurationError",
    "فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير": "fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer",
    "فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_اناليز_يندبوينت": "fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.analyze_endpoint",
    "فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_جد_سيميلار_باثس": "fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.find_similar_paths",
    "فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_جلب_وبينابي_وبيراتيون": "fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.get_openapi_operation",
    "فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_جينيرات_كود_سامبليس": "fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.generate_code_samples",
    "فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_ديبوج_يندبوينت_يكستراكتيون": "fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.debug_endpoint_extraction",
    "فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_طابق_يندبوينتس": "fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.match_endpoints",
    "فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_يكستراكت_دوكومينتاتيون_يندبوينتس": "fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.extract_documentation_endpoints",
    "فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_يكستراكت_وبينابي_يندبوينتس": "fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.extract_openapi_endpoints",
    "فاستماركدوكس_يندبوينت_اناليزير_يندبوينت_اناليسيس": "fastmarkdocs.endpoint_analyzer.EndpointAnalysis",
    "فاستماركدوكس_يندبوينت_اناليزير_يندبوينت_طابق": "fastmarkdocs.endpoint_analyzer.EndpointMatch",
}

FASTMARKDOCS_CONSTS = {
    "فاستماركدوكس_أنواع_HTTP_ميثود_GET": "fastmarkdocs.types.HTTPMethod.GET",
    "فاستماركدوكس_أنواع_HTTP_ميثود_HEAD": "fastmarkdocs.types.HTTPMethod.HEAD",
    "فاستماركدوكس_أنواع_HTTP_ميثود_PATCH": "fastmarkdocs.types.HTTPMethod.PATCH",
    "فاستماركدوكس_أنواع_HTTP_ميثود_POST": "fastmarkdocs.types.HTTPMethod.POST",
    "فاستماركدوكس_أنواع_HTTP_ميثود_PUT": "fastmarkdocs.types.HTTPMethod.PUT",
    "فاستماركدوكس_أنواع_HTTP_ميثود_احذف": "fastmarkdocs.types.HTTPMethod.DELETE",
    "فاستماركدوكس_أنواع_HTTP_ميثود_خيارات": "fastmarkdocs.types.HTTPMethod.OPTIONS",
    "فاستماركدوكس_أنواع_كود_لانجواج_CURL": "fastmarkdocs.types.CodeLanguage.CURL",
    "فاستماركدوكس_أنواع_كود_لانجواج_GO": "fastmarkdocs.types.CodeLanguage.GO",
    "فاستماركدوكس_أنواع_كود_لانجواج_JAVA": "fastmarkdocs.types.CodeLanguage.JAVA",
    "فاستماركدوكس_أنواع_كود_لانجواج_PHP": "fastmarkdocs.types.CodeLanguage.PHP",
    "فاستماركدوكس_أنواع_كود_لانجواج_RUBY": "fastmarkdocs.types.CodeLanguage.RUBY",
    "فاستماركدوكس_أنواع_كود_لانجواج_بيثون": "fastmarkdocs.types.CodeLanguage.PYTHON",
    "فاستماركدوكس_أنواع_كود_لانجواج_تيبيسكريبت": "fastmarkdocs.types.CodeLanguage.TYPESCRIPT",
    "فاستماركدوكس_أنواع_كود_لانجواج_جافاسكريبت": "fastmarkdocs.types.CodeLanguage.JAVASCRIPT",
    "فاستماركدوكس_أنواع_كود_لانجواج_كشارب": "fastmarkdocs.types.CodeLanguage.CSHARP",
    "فاستماركدوكس_لينتير_TYPE_تشيكينج": "fastmarkdocs.linter.TYPE_CHECKING",
}

IMPORT_MODULES = ['fastmarkdocs', 'fastmarkdocs.code_samples', 'fastmarkdocs.documentation_loader', 'fastmarkdocs.endpoint_analyzer', 'fastmarkdocs.exceptions', 'fastmarkdocs.linter', 'fastmarkdocs.linter_cli', 'fastmarkdocs.openapi_enhancer', 'fastmarkdocs.scaffolder', 'fastmarkdocs.scaffolder_cli', 'fastmarkdocs.types', 'fastmarkdocs.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fastmarkdocs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTMARKDOCS_HELP = [
    "# fastmarkdocs - مكتبة fastmarkdocs للغة APL",
]

_FASTMARKDOCS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastmarkdocs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTMARKDOCS_CONSTS:
        return FASTMARKDOCS_CONSTS[word]
    if word in FASTMARKDOCS_FUNCS:
        return FASTMARKDOCS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTMARKDOCS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTMARKDOCS_TOKEN.sub(_fastmarkdocs_replace, text)
