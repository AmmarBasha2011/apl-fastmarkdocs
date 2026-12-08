# مكتبة fastmarkdocs للغة APL

مكتبة fastmarkdocs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastmarkdocs`.

## التثبيت

```
عمار مكتبة تحميل fastmarkdocs
```

أو من داخل مشروعك:

```apl
استورد fastmarkdocs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastmarkdocs`، فلازم تكون متسطبة:

```
pip install fastmarkdocs
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 82، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستماركدوكس_أنواع_API_لينك` | `fastmarkdocs.types.APILink` | دالة |
| `فاستماركدوكس_أنواع_HTTP_ميثود` | `fastmarkdocs.types.HTTPMethod` | دالة |
| `فاستماركدوكس_أنواع_افتح_API_ينهانسيمينت_إعداد` | `fastmarkdocs.types.OpenAPIEnhancementConfig` | دالة |
| `فاستماركدوكس_أنواع_باراميتير_دوكومينتاتيون` | `fastmarkdocs.types.ParameterDocumentation` | دالة |
| `فاستماركدوكس_أنواع_تاج_ديسكريبتيون` | `fastmarkdocs.types.TagDescription` | دالة |
| `فاستماركدوكس_أنواع_دوكومينتاتيون_إحصاءات` | `fastmarkdocs.types.DocumentationStats` | دالة |
| `فاستماركدوكس_أنواع_دوكومينتاتيون_بيانات` | `fastmarkdocs.types.DocumentationData` | دالة |
| `فاستماركدوكس_أنواع_ريسبونس_يكسامبل` | `fastmarkdocs.types.ResponseExample` | دالة |
| `فاستماركدوكس_أنواع_فاليداتيون_خطأ` | `fastmarkdocs.types.ValidationError` | دالة |
| `فاستماركدوكس_أنواع_كود_عينة` | `fastmarkdocs.types.CodeSample` | دالة |
| `فاستماركدوكس_أنواع_كود_عينة_تيمبلات` | `fastmarkdocs.types.CodeSampleTemplate` | دالة |
| `فاستماركدوكس_أنواع_كود_لانجواج` | `fastmarkdocs.types.CodeLanguage` | دالة |
| `فاستماركدوكس_أنواع_ماركدون_دوكومينتاتيون_إعداد` | `fastmarkdocs.types.MarkdownDocumentationConfig` | دالة |
| `فاستماركدوكس_أنواع_يندبوينت_دوكومينتاتيون` | `fastmarkdocs.types.EndpointDocumentation` | دالة |
| `فاستماركدوكس_أنواع_ينهانسيمينت_نتيجة` | `fastmarkdocs.types.EnhancementResult` | دالة |
| `فاستماركدوكس_دوكومينتاتيون_لودير_ماركدون_دوكومينتاتيون_لودير` | `fastmarkdocs.documentation_loader.MarkdownDocumentationLoader` | دالة |
| `فاستماركدوكس_دوكومينتاتيون_لودير_ماركدون_دوكومينتاتيون_لودير_امسح_ذاكرة_مؤقتة` | `fastmarkdocs.documentation_loader.MarkdownDocumentationLoader.clear_cache` | دالة |
| `فاستماركدوكس_دوكومينتاتيون_لودير_ماركدون_دوكومينتاتيون_لودير_بارس_ماركدون_ملف` | `fastmarkdocs.documentation_loader.MarkdownDocumentationLoader.parse_markdown_file` | دالة |
| `فاستماركدوكس_دوكومينتاتيون_لودير_ماركدون_دوكومينتاتيون_لودير_جلب_إحصاءات` | `fastmarkdocs.documentation_loader.MarkdownDocumentationLoader.get_stats` | دالة |
| `فاستماركدوكس_دوكومينتاتيون_لودير_ماركدون_دوكومينتاتيون_لودير_حمّل_دوكومينتاتيون` | `fastmarkdocs.documentation_loader.MarkdownDocumentationLoader.load_documentation` | دالة |
| `فاستماركدوكس_سكافولدير_باراميتير_معلومات` | `fastmarkdocs.scaffolder.ParameterInfo` | دالة |
| `فاستماركدوكس_سكافولدير_دوكومينتاتيون_ينيتياليزير` | `fastmarkdocs.scaffolder.DocumentationInitializer` | دالة |
| `فاستماركدوكس_سكافولدير_دوكومينتاتيون_ينيتياليزير_ينيتياليز` | `fastmarkdocs.scaffolder.DocumentationInitializer.initialize` | دالة |
| `فاستماركدوكس_سكافولدير_راوتير_معلومات` | `fastmarkdocs.scaffolder.RouterInfo` | دالة |
| `فاستماركدوكس_سكافولدير_فاست_API_يندبوينت_سكانير` | `fastmarkdocs.scaffolder.FastAPIEndpointScanner` | دالة |
| `فاستماركدوكس_سكافولدير_فاست_API_يندبوينت_سكانير_سكان_ديريكتوري` | `fastmarkdocs.scaffolder.FastAPIEndpointScanner.scan_directory` | دالة |
| `فاستماركدوكس_سكافولدير_كلي_إنشاء_بارسير` | `fastmarkdocs.scaffolder_cli.create_parser` | دالة |
| `فاستماركدوكس_سكافولدير_كلي_فاليدات_ارجومينتس` | `fastmarkdocs.scaffolder_cli.validate_arguments` | دالة |
| `فاستماركدوكس_سكافولدير_كلي_فورمات_جسون_اوتبوت` | `fastmarkdocs.scaffolder_cli.format_json_output` | دالة |
| `فاستماركدوكس_سكافولدير_كلي_فورمات_نص_اوتبوت` | `fastmarkdocs.scaffolder_cli.format_text_output` | دالة |
| `فاستماركدوكس_سكافولدير_كلي_مين` | `fastmarkdocs.scaffolder_cli.main` | دالة |
| `فاستماركدوكس_سكافولدير_ماركدون_سكافولد_جينيراتور` | `fastmarkdocs.scaffolder.MarkdownScaffoldGenerator` | دالة |
| `فاستماركدوكس_سكافولدير_ماركدون_سكافولد_جينيراتور_جينيرات_سكافولدينج` | `fastmarkdocs.scaffolder.MarkdownScaffoldGenerator.generate_scaffolding` | دالة |
| `فاستماركدوكس_سكافولدير_يندبوينت_معلومات` | `fastmarkdocs.scaffolder.EndpointInfo` | دالة |
| `فاستماركدوكس_كود_سامبليس_جينيرات_كود_سامبليس_فور_يندبوينت` | `fastmarkdocs.code_samples.generate_code_samples_for_endpoint` | دالة |
| `فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور` | `fastmarkdocs.code_samples.CodeSampleGenerator` | دالة |
| `فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_بيثون_عينة` | `fastmarkdocs.code_samples.CodeSampleGenerator.generate_python_sample` | دالة |
| `فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_تيبيسكريبت_عينة` | `fastmarkdocs.code_samples.CodeSampleGenerator.generate_typescript_sample` | دالة |
| `فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_جافا_عينة` | `fastmarkdocs.code_samples.CodeSampleGenerator.generate_java_sample` | دالة |
| `فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_جافاسكريبت_عينة` | `fastmarkdocs.code_samples.CodeSampleGenerator.generate_javascript_sample` | دالة |
| `فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_جو_عينة` | `fastmarkdocs.code_samples.CodeSampleGenerator.generate_go_sample` | دالة |
| `فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_روبي_عينة` | `fastmarkdocs.code_samples.CodeSampleGenerator.generate_ruby_sample` | دالة |
| `فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_سامبليس_فور_يندبوينت` | `fastmarkdocs.code_samples.CodeSampleGenerator.generate_samples_for_endpoint` | دالة |
| `فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_فب_عينة` | `fastmarkdocs.code_samples.CodeSampleGenerator.generate_php_sample` | دالة |
| `فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_كشارب_عينة` | `fastmarkdocs.code_samples.CodeSampleGenerator.generate_csharp_sample` | دالة |
| `فاستماركدوكس_كود_سامبليس_كود_عينة_جينيراتور_جينيرات_كورل_عينة` | `fastmarkdocs.code_samples.CodeSampleGenerator.generate_curl_sample` | دالة |
| `فاستماركدوكس_لينتير_دوكومينتاتيون_لينتير` | `fastmarkdocs.linter.DocumentationLinter` | دالة |
| `فاستماركدوكس_لينتير_دوكومينتاتيون_لينتير_لينت` | `fastmarkdocs.linter.DocumentationLinter.lint` | دالة |
| `فاستماركدوكس_لينتير_كلي_جد_إعداد_ملف` | `fastmarkdocs.linter_cli.find_config_file` | دالة |
| `فاستماركدوكس_لينتير_كلي_شغّل_سبيك_جينيراتور` | `fastmarkdocs.linter_cli.run_spec_generator` | دالة |
| `فاستماركدوكس_لينتير_كلي_فورمات_ريسولتس` | `fastmarkdocs.linter_cli.format_results` | دالة |
| `فاستماركدوكس_لينتير_كلي_لينتير_إعداد` | `fastmarkdocs.linter_cli.LinterConfig` | دالة |
| `فاستماركدوكس_لينتير_كلي_لينتير_إعداد_حمّل_فروم_ملف` | `fastmarkdocs.linter_cli.LinterConfig.load_from_file` | دالة |
| `فاستماركدوكس_لينتير_كلي_لينتير_إعداد_شاولد_استثناء_يندبوينت` | `fastmarkdocs.linter_cli.LinterConfig.should_exclude_endpoint` | دالة |
| `فاستماركدوكس_لينتير_كلي_مين` | `fastmarkdocs.linter_cli.main` | دالة |
| `فاستماركدوكس_وبينابي_ينهانسير_افتح_API_ينهانسير` | `fastmarkdocs.openapi_enhancer.OpenAPIEnhancer` | دالة |
| `فاستماركدوكس_وبينابي_ينهانسير_افتح_API_ينهانسير_ينهانك_وبينابي_ستشيما` | `fastmarkdocs.openapi_enhancer.OpenAPIEnhancer.enhance_openapi_schema` | دالة |
| `فاستماركدوكس_وبينابي_ينهانسير_ينهانك_وبينابي_ويث_دوكس` | `fastmarkdocs.openapi_enhancer.enhance_openapi_with_docs` | دالة |
| `فاستماركدوكس_وتيلس_جد_ماركدون_فيليس` | `fastmarkdocs.utils.find_markdown_files` | دالة |
| `فاستماركدوكس_وتيلس_سانيتيز_فيلينام` | `fastmarkdocs.utils.sanitize_filename` | دالة |
| `فاستماركدوكس_وتيلس_فاليدات_ماركدون_ستروكتور` | `fastmarkdocs.utils.validate_markdown_structure` | دالة |
| `فاستماركدوكس_وتيلس_نورماليز_مسار` | `fastmarkdocs.utils.normalize_path` | دالة |
| `فاستماركدوكس_وتيلس_يكستراكت_كود_سامبليس` | `fastmarkdocs.utils.extract_code_samples` | دالة |
| `فاستماركدوكس_وتيلس_يكستراكت_يندبوينت_معلومات` | `fastmarkdocs.utils.extract_endpoint_info` | دالة |
| `فاستماركدوكس_يكسيبتيونس_افتح_API_ينهانسيمينت_خطأ` | `fastmarkdocs.exceptions.OpenAPIEnhancementError` | دالة |
| `فاستماركدوكس_يكسيبتيونس_تيمبلات_خطأ` | `fastmarkdocs.exceptions.TemplateError` | دالة |
| `فاستماركدوكس_يكسيبتيونس_دوكومينتاتيون_حمّل_خطأ` | `fastmarkdocs.exceptions.DocumentationLoadError` | دالة |
| `فاستماركدوكس_يكسيبتيونس_فاست_API_ماركدون_دوكس_خطأ` | `fastmarkdocs.exceptions.FastAPIMarkdownDocsError` | دالة |
| `فاستماركدوكس_يكسيبتيونس_فاليداتيون_خطأ` | `fastmarkdocs.exceptions.ValidationError` | دالة |
| `فاستماركدوكس_يكسيبتيونس_كود_عينة_جينيراتيون_خطأ` | `fastmarkdocs.exceptions.CodeSampleGenerationError` | دالة |
| `فاستماركدوكس_يكسيبتيونس_كونفيجوراتيون_خطأ` | `fastmarkdocs.exceptions.ConfigurationError` | دالة |
| `فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير` | `fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer` | دالة |
| `فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_اناليز_يندبوينت` | `fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.analyze_endpoint` | دالة |
| `فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_جد_سيميلار_باثس` | `fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.find_similar_paths` | دالة |
| `فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_جلب_وبينابي_وبيراتيون` | `fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.get_openapi_operation` | دالة |
| `فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_جينيرات_كود_سامبليس` | `fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.generate_code_samples` | دالة |
| `فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_ديبوج_يندبوينت_يكستراكتيون` | `fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.debug_endpoint_extraction` | دالة |
| `فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_طابق_يندبوينتس` | `fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.match_endpoints` | دالة |
| `فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_يكستراكت_دوكومينتاتيون_يندبوينتس` | `fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.extract_documentation_endpoints` | دالة |
| `فاستماركدوكس_يندبوينت_اناليزير_ونيفيد_يندبوينت_اناليزير_يكستراكت_وبينابي_يندبوينتس` | `fastmarkdocs.endpoint_analyzer.UnifiedEndpointAnalyzer.extract_openapi_endpoints` | دالة |
| `فاستماركدوكس_يندبوينت_اناليزير_يندبوينت_اناليسيس` | `fastmarkdocs.endpoint_analyzer.EndpointAnalysis` | دالة |
| `فاستماركدوكس_يندبوينت_اناليزير_يندبوينت_طابق` | `fastmarkdocs.endpoint_analyzer.EndpointMatch` | دالة |
| `فاستماركدوكس_أنواع_HTTP_ميثود_GET` | `fastmarkdocs.types.HTTPMethod.GET` | ثابت |
| `فاستماركدوكس_أنواع_HTTP_ميثود_HEAD` | `fastmarkdocs.types.HTTPMethod.HEAD` | ثابت |
| `فاستماركدوكس_أنواع_HTTP_ميثود_PATCH` | `fastmarkdocs.types.HTTPMethod.PATCH` | ثابت |
| `فاستماركدوكس_أنواع_HTTP_ميثود_POST` | `fastmarkdocs.types.HTTPMethod.POST` | ثابت |
| `فاستماركدوكس_أنواع_HTTP_ميثود_PUT` | `fastmarkdocs.types.HTTPMethod.PUT` | ثابت |
| `فاستماركدوكس_أنواع_HTTP_ميثود_احذف` | `fastmarkdocs.types.HTTPMethod.DELETE` | ثابت |
| `فاستماركدوكس_أنواع_HTTP_ميثود_خيارات` | `fastmarkdocs.types.HTTPMethod.OPTIONS` | ثابت |
| `فاستماركدوكس_أنواع_كود_لانجواج_CURL` | `fastmarkdocs.types.CodeLanguage.CURL` | ثابت |
| `فاستماركدوكس_أنواع_كود_لانجواج_GO` | `fastmarkdocs.types.CodeLanguage.GO` | ثابت |
| `فاستماركدوكس_أنواع_كود_لانجواج_JAVA` | `fastmarkdocs.types.CodeLanguage.JAVA` | ثابت |
| `فاستماركدوكس_أنواع_كود_لانجواج_PHP` | `fastmarkdocs.types.CodeLanguage.PHP` | ثابت |
| `فاستماركدوكس_أنواع_كود_لانجواج_RUBY` | `fastmarkdocs.types.CodeLanguage.RUBY` | ثابت |
| `فاستماركدوكس_أنواع_كود_لانجواج_بيثون` | `fastmarkdocs.types.CodeLanguage.PYTHON` | ثابت |
| `فاستماركدوكس_أنواع_كود_لانجواج_تيبيسكريبت` | `fastmarkdocs.types.CodeLanguage.TYPESCRIPT` | ثابت |
| `فاستماركدوكس_أنواع_كود_لانجواج_جافاسكريبت` | `fastmarkdocs.types.CodeLanguage.JAVASCRIPT` | ثابت |
| `فاستماركدوكس_أنواع_كود_لانجواج_كشارب` | `fastmarkdocs.types.CodeLanguage.CSHARP` | ثابت |
| `فاستماركدوكس_لينتير_TYPE_تشيكينج` | `fastmarkdocs.linter.TYPE_CHECKING` | ثابت |
