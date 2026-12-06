"""مولّد تلقائياً — مكتبة cibuildwheel لـ APL.

مكتبة cibuildwheel — مكتبة cibuildwheel للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cibuildwheel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CIBUILDWHEEL_FUNCS = {
    "سيبويلدوهيل_ارتشيتيكتور_ارتشيتيكتور": "cibuildwheel.architecture.Architecture",
    "سيبويلدوهيل_ارتشيتيكتور_ارتشيتيكتور_اوتو_ارتشس": "cibuildwheel.architecture.Architecture.auto_archs",
    "سيبويلدوهيل_ارتشيتيكتور_ارتشيتيكتور_بارس_إعداد": "cibuildwheel.architecture.Architecture.parse_config",
    "سيبويلدوهيل_ارتشيتيكتور_ارتشيتيكتور_بيتنيس_ارتشس": "cibuildwheel.architecture.Architecture.bitness_archs",
    "سيبويلدوهيل_ارتشيتيكتور_ارتشيتيكتور_كل_ارتشس": "cibuildwheel.architecture.Architecture.all_archs",
    "سيبويلدوهيل_ارتشيتيكتور_ارتشيتيكتور_ناتيف_ارتش": "cibuildwheel.architecture.Architecture.native_arch",
    "سيبويلدوهيل_ارتشيتيكتور_الويد_ارتشيتيكتوريس_تشيك": "cibuildwheel.architecture.allowed_architectures_check",
    "سيبويلدوهيل_باشليكس_يفال_لوكال_ينفيرونمينت_يكسيكوتور": "cibuildwheel.bashlex_eval.local_environment_executor",
    "سيبويلدوهيل_باشليكس_يفال_نود_يكسيكوتيون_كونتيكست": "cibuildwheel.bashlex_eval.NodeExecutionContext",
    "سيبويلدوهيل_باشليكس_يفال_يفالوات": "cibuildwheel.bashlex_eval.evaluate",
    "سيبويلدوهيل_باشليكس_يفال_يفالوات_باراميتير_نود": "cibuildwheel.bashlex_eval.evaluate_parameter_node",
    "سيبويلدوهيل_باشليكس_يفال_يفالوات_كلمة_نود": "cibuildwheel.bashlex_eval.evaluate_word_node",
    "سيبويلدوهيل_باشليكس_يفال_يفالوات_كوماند_نود": "cibuildwheel.bashlex_eval.evaluate_command_node",
    "سيبويلدوهيل_باشليكس_يفال_يفالوات_نود": "cibuildwheel.bashlex_eval.evaluate_node",
    "سيبويلدوهيل_باشليكس_يفال_يفالوات_نوديس_اس_سيمبل_كوماند": "cibuildwheel.bashlex_eval.evaluate_nodes_as_simple_command",
    "سيبويلدوهيل_باشليكس_يفال_يفالوات_نوديس_اس_كومباوند_كوماند": "cibuildwheel.bashlex_eval.evaluate_nodes_as_compound_command",
    "سيبويلدوهيل_بروجيكتفيليس_اناليزير": "cibuildwheel.projectfiles.Analyzer",
    "سيبويلدوهيل_بروجيكتفيليس_اناليزير_فيسيت": "cibuildwheel.projectfiles.Analyzer.visit",
    "سيبويلدوهيل_بروجيكتفيليس_اناليزير_فيسيت_كيورد": "cibuildwheel.projectfiles.Analyzer.visit_keyword",
    "سيبويلدوهيل_بروجيكتفيليس_جلب_بارينت": "cibuildwheel.projectfiles.get_parent",
    "سيبويلدوهيل_بروجيكتفيليس_جلب_ريكويريس_بيثون_نص": "cibuildwheel.projectfiles.get_requires_python_str",
    "سيبويلدوهيل_بروجيكتفيليس_ريسولف_ديبيندينسي_جراوبس": "cibuildwheel.projectfiles.resolve_dependency_groups",
    "سيبويلدوهيل_بروجيكتفيليس_سيتوب_بي_بيثون_ريكويريس": "cibuildwheel.projectfiles.setup_py_python_requires",
    "سيبويلدوهيل_بروجيكتفيليس_هل_مين": "cibuildwheel.projectfiles.is_main",
    "سيبويلدوهيل_بيوديد_بويلد": "cibuildwheel.pyodide.build",
    "سيبويلدوهيل_بيوديد_بيثون_كونفيجوراتيون": "cibuildwheel.pyodide.PythonConfiguration",
    "سيبويلدوهيل_بيوديد_جلب_أساس_بيثون": "cibuildwheel.pyodide.get_base_python",
    "سيبويلدوهيل_بيوديد_جلب_بيثون_كونفيجوراتيونس": "cibuildwheel.pyodide.get_python_configurations",
    "سيبويلدوهيل_بيوديد_سيتوب_بيثون": "cibuildwheel.pyodide.setup_python",
    "سيبويلدوهيل_بيوديد_ينستال_كسبويلدينف": "cibuildwheel.pyodide.install_xbuildenv",
    "سيبويلدوهيل_بيوديد_ينستال_يمسكريبتين": "cibuildwheel.pyodide.install_emscripten",
    "سيبويلدوهيل_تيبينج_جينيريك_بيثون_كونفيجوراتيون": "cibuildwheel.typing.GenericPythonConfiguration",
    "سيبويلدوهيل_خيارات_بويلد_خيارات": "cibuildwheel.options.BuildOptions",
    "سيبويلدوهيل_خيارات_جلوبال_خيارات": "cibuildwheel.options.GlobalOptions",
    "سيبويلدوهيل_خيارات_خيار_فورمات": "cibuildwheel.options.OptionFormat",
    "سيبويلدوهيل_خيارات_خيار_فورمات_فورمات_تابل": "cibuildwheel.options.OptionFormat.format_table",
    "سيبويلدوهيل_خيارات_خيار_فورمات_فورمات_قائمة": "cibuildwheel.options.OptionFormat.format_list",
    "سيبويلدوهيل_خيارات_خيار_فورمات_ميرج_قيم": "cibuildwheel.options.OptionFormat.merge_values",
    "سيبويلدوهيل_خيارات_خيارات": "cibuildwheel.options.Options",
    "سيبويلدوهيل_خيارات_خيارات_إعداد_ملف_مسار": "cibuildwheel.options.Options.config_file_path",
    "سيبويلدوهيل_خيارات_خيارات_باكاج_ريكويريس_بيثون_نص": "cibuildwheel.options.Options.package_requires_python_str",
    "سيبويلدوهيل_خيارات_خيارات_بويلد_خيارات": "cibuildwheel.options.Options.build_options",
    "سيبويلدوهيل_خيارات_خيارات_تشيك_فور_ديبريكاتيد_خيارات": "cibuildwheel.options.Options.check_for_deprecated_options",
    "سيبويلدوهيل_خيارات_خيارات_تشيك_فور_ينفاليد_كونفيجوراتيون": "cibuildwheel.options.Options.check_for_invalid_configuration",
    "سيبويلدوهيل_خيارات_خيارات_جلوبالس": "cibuildwheel.options.Options.globals",
    "سيبويلدوهيل_خيارات_خيارات_خيار_سوماري": "cibuildwheel.options.Options.option_summary",
    "سيبويلدوهيل_خيارات_خيارات_خيار_سوماري_قيمة": "cibuildwheel.options.Options.option_summary_value",
    "سيبويلدوهيل_خيارات_خيارات_ديفاولتس": "cibuildwheel.options.Options.defaults",
    "سيبويلدوهيل_خيارات_خيارات_ريدير": "cibuildwheel.options.OptionsReader",
    "سيبويلدوهيل_خيارات_خيارات_ريدير_جلب": "cibuildwheel.options.OptionsReader.get",
    "سيبويلدوهيل_خيارات_خيارات_ريدير_خطأ": "cibuildwheel.options.OptionsReaderError",
    "سيبويلدوهيل_خيارات_خيارات_ريدير_يدينتيفير": "cibuildwheel.options.OptionsReader.identifier",
    "سيبويلدوهيل_خيارات_خيارات_سوماري": "cibuildwheel.options.Options.summary",
    "سيبويلدوهيل_خيارات_خيارات_يندينت_يف_مولتيلين": "cibuildwheel.options.Options.indent_if_multiline",
    "سيبويلدوهيل_خيارات_ديبريكاتيد_سيليكتورس": "cibuildwheel.options.deprecated_selectors",
    "سيبويلدوهيل_خيارات_شليكس_تابل_فورمات": "cibuildwheel.options.ShlexTableFormat",
    "سيبويلدوهيل_خيارات_شليكس_تابل_فورمات_بارس_تابل": "cibuildwheel.options.ShlexTableFormat.parse_table",
    "سيبويلدوهيل_خيارات_شليكس_تابل_فورمات_فورمات_تابل": "cibuildwheel.options.ShlexTableFormat.format_table",
    "سيبويلدوهيل_خيارات_شليكس_تابل_فورمات_ميرج_قيم": "cibuildwheel.options.ShlexTableFormat.merge_values",
    "سيبويلدوهيل_خيارات_قائمة_فورمات": "cibuildwheel.options.ListFormat",
    "سيبويلدوهيل_خيارات_قائمة_فورمات_فورمات_قائمة": "cibuildwheel.options.ListFormat.format_list",
    "سيبويلدوهيل_خيارات_قائمة_فورمات_ميرج_قيم": "cibuildwheel.options.ListFormat.merge_values",
    "سيبويلدوهيل_خيارات_كوماند_سطر_ارجومينتس": "cibuildwheel.options.CommandLineArguments",
    "سيبويلدوهيل_خيارات_كوماند_سطر_ارجومينتس_ديفاولتس": "cibuildwheel.options.CommandLineArguments.defaults",
    "سيبويلدوهيل_خيارات_كومبوت_خيارات": "cibuildwheel.options.compute_options",
    "سيبويلدوهيل_خيارات_وفيريد": "cibuildwheel.options.Override",
    "سيبويلدوهيل_خيارات_ينفيرونمينت_فورمات": "cibuildwheel.options.EnvironmentFormat",
    "سيبويلدوهيل_خيارات_ينفيرونمينت_فورمات_فورمات_تابل": "cibuildwheel.options.EnvironmentFormat.format_table",
    "سيبويلدوهيل_خيارات_ينفيرونمينت_فورمات_ميرج_قيم": "cibuildwheel.options.EnvironmentFormat.merge_values",
    "سيبويلدوهيل_خيارات_ينهيريت_رول": "cibuildwheel.options.InheritRule",
    "سيبويلدوهيل_ستشيما_جلب_ستشيما": "cibuildwheel.schema.get_schema",
    "سيبويلدوهيل_لوجير_بويلد_ديسكريبتيون_فروم_يدينتيفير": "cibuildwheel.logger.build_description_from_identifier",
    "سيبويلدوهيل_لوجير_سيمبولس": "cibuildwheel.logger.Symbols",
    "سيبويلدوهيل_لوجير_كولورس": "cibuildwheel.logger.Colors",
    "سيبويلدوهيل_لوجير_لوجير": "cibuildwheel.logger.Logger",
    "سيبويلدوهيل_لوجير_لوجير_بويلد_بدء": "cibuildwheel.logger.Logger.build_start",
    "سيبويلدوهيل_لوجير_لوجير_بويلد_نهاية": "cibuildwheel.logger.Logger.build_end",
    "سيبويلدوهيل_لوجير_لوجير_خطأ": "cibuildwheel.logger.Logger.error",
    "سيبويلدوهيل_لوجير_لوجير_ستيب": "cibuildwheel.logger.Logger.step",
    "سيبويلدوهيل_لوجير_لوجير_ستيب_نهاية": "cibuildwheel.logger.Logger.step_end",
    "سيبويلدوهيل_لوجير_لوجير_ستيب_نهاية_ويث_خطأ": "cibuildwheel.logger.Logger.step_end_with_error",
    "سيبويلدوهيل_لوجير_لوجير_كويت": "cibuildwheel.logger.Logger.quiet",
    "سيبويلدوهيل_لوجير_لوجير_نوتيك": "cibuildwheel.logger.Logger.notice",
    "سيبويلدوهيل_لوجير_لوجير_وارنينج": "cibuildwheel.logger.Logger.warning",
    "سيبويلدوهيل_لوجير_ملف_سوبورتس_كولور": "cibuildwheel.logger.file_supports_color",
    "سيبويلدوهيل_لوجير_ملف_سوبورتس_ونيكود": "cibuildwheel.logger.file_supports_unicode",
    "سيبويلدوهيل_لوجير_ملف_هل_ا_تي": "cibuildwheel.logger.file_is_a_tty",
    "سيبويلدوهيل_لينوكس_بويلد": "cibuildwheel.linux.build",
    "سيبويلدوهيل_لينوكس_بويلد_ستيب": "cibuildwheel.linux.BuildStep",
    "سيبويلدوهيل_لينوكس_بويلد_ين_كونتينير": "cibuildwheel.linux.build_in_container",
    "سيبويلدوهيل_لينوكس_بيثون_كونفيجوراتيون": "cibuildwheel.linux.PythonConfiguration",
    "سيبويلدوهيل_لينوكس_تراوبليشوت": "cibuildwheel.linux.troubleshoot",
    "سيبويلدوهيل_لينوكس_تشيك_كل_بيثون_يكسيست": "cibuildwheel.linux.check_all_python_exist",
    "سيبويلدوهيل_لينوكس_جلب_بويلد_ستيبس": "cibuildwheel.linux.get_build_steps",
    "سيبويلدوهيل_لينوكس_جلب_بيثون_كونفيجوراتيونس": "cibuildwheel.linux.get_python_configurations",
    "سيبويلدوهيل_لينوكس_كونتينير_يماج_فور_بيثون_كونفيجوراتيون": "cibuildwheel.linux.container_image_for_python_configuration",
    "سيبويلدوهيل_ماكوس_بويلد": "cibuildwheel.macos.build",
    "سيبويلدوهيل_ماكوس_بيثون_كونفيجوراتيون": "cibuildwheel.macos.PythonConfiguration",
    "سيبويلدوهيل_ماكوس_جلب_بيثون_كونفيجوراتيونس": "cibuildwheel.macos.get_python_configurations",
    "سيبويلدوهيل_ماكوس_جلب_ماكوس_سدكس": "cibuildwheel.macos.get_macos_sdks",
    "سيبويلدوهيل_ماكوس_سيتوب_بيثون": "cibuildwheel.macos.setup_python",
    "سيبويلدوهيل_ماكوس_كان_وس_وف": "cibuildwheel.macos.can_use_uv",
    "سيبويلدوهيل_ماكوس_ينستال_بيبي": "cibuildwheel.macos.install_pypy",
    "سيبويلدوهيل_ماكوس_ينستال_كبيثون": "cibuildwheel.macos.install_cpython",
    "سيبويلدوهيل_نوافذ_بويلد": "cibuildwheel.windows.build",
    "سيبويلدوهيل_نوافذ_بيثون_كونفيجوراتيون": "cibuildwheel.windows.PythonConfiguration",
    "سيبويلدوهيل_نوافذ_جلب_بيثون_كونفيجوراتيونس": "cibuildwheel.windows.get_python_configurations",
    "سيبويلدوهيل_نوافذ_جلب_نوجيت_ارجس": "cibuildwheel.windows.get_nuget_args",
    "سيبويلدوهيل_نوافذ_سيتوب_بيثون": "cibuildwheel.windows.setup_python",
    "سيبويلدوهيل_نوافذ_سيتوب_روست_كروس_كومبيل": "cibuildwheel.windows.setup_rust_cross_compile",
    "سيبويلدوهيل_نوافذ_سيتوب_سيتوبتولس_كروس_كومبيل": "cibuildwheel.windows.setup_setuptools_cross_compile",
    "سيبويلدوهيل_نوافذ_كان_وس_وف": "cibuildwheel.windows.can_use_uv",
    "سيبويلدوهيل_نوافذ_ينستال_بيبي": "cibuildwheel.windows.install_pypy",
    "سيبويلدوهيل_نوافذ_ينستال_كبيثون": "cibuildwheel.windows.install_cpython",
    "سيبويلدوهيل_وتيل_CI_بروفيدير": "cibuildwheel.util.CIProvider",
    "سيبويلدوهيل_وتيل_استدعاء": "cibuildwheel.util.call",
    "سيبويلدوهيل_وتيل_اقرأ_بيثون_كونفيجس": "cibuildwheel.util.read_python_configs",
    "سيبويلدوهيل_وتيل_بارس_مفتاح_قيمة_نص": "cibuildwheel.util.parse_key_value_string",
    "سيبويلدوهيل_وتيل_بريبار_كوماند": "cibuildwheel.util.prepare_command",
    "سيبويلدوهيل_وتيل_برينت_جديد_وهيلس": "cibuildwheel.util.print_new_wheels",
    "سيبويلدوهيل_وتيل_بويلد_سيليكتور": "cibuildwheel.util.BuildSelector",
    "سيبويلدوهيل_وتيل_بويلد_سيليكتور_خيارات_سوماري": "cibuildwheel.util.BuildSelector.options_summary",
    "سيبويلدوهيل_وتيل_بويلد_فرونتيند_إعداد": "cibuildwheel.util.BuildFrontendConfig",
    "سيبويلدوهيل_وتيل_بويلد_فرونتيند_إعداد_خيارات_سوماري": "cibuildwheel.util.BuildFrontendConfig.options_summary",
    "سيبويلدوهيل_وتيل_بويلد_فرونتيند_إعداد_فروم_إعداد_نص": "cibuildwheel.util.BuildFrontendConfig.from_config_string",
    "سيبويلدوهيل_وتيل_تشدير": "cibuildwheel.util.chdir",
    "سيبويلدوهيل_وتيل_تيست_سيليكتور": "cibuildwheel.util.TestSelector",
    "سيبويلدوهيل_وتيل_تيست_سيليكتور_خيارات_سوماري": "cibuildwheel.util.TestSelector.options_summary",
    "سيبويلدوهيل_وتيل_جد_كومباتيبل_وهيل": "cibuildwheel.util.find_compatible_wheel",
    "سيبويلدوهيل_وتيل_جد_وف": "cibuildwheel.util.find_uv",
    "سيبويلدوهيل_وتيل_جلب_بويلد_فيربوسيتي_يكسترا_أعلام": "cibuildwheel.util.get_build_verbosity_extra_flags",
    "سيبويلدوهيل_وتيل_جلب_بيب_فيرسيون": "cibuildwheel.util.get_pip_version",
    "سيبويلدوهيل_وتيل_دونلود": "cibuildwheel.util.download",
    "سيبويلدوهيل_وتيل_ديبيندينسي_كونسترينتس": "cibuildwheel.util.DependencyConstraints",
    "سيبويلدوهيل_وتيل_ديبيندينسي_كونسترينتس_جلب_فور_بيثون_فيرسيون": "cibuildwheel.util.DependencyConstraints.get_for_python_version",
    "سيبويلدوهيل_وتيل_ديبيندينسي_كونسترينتس_خيارات_سوماري": "cibuildwheel.util.DependencyConstraints.options_summary",
    "سيبويلدوهيل_وتيل_ديبيندينسي_كونسترينتس_ويث_ديفاولتس": "cibuildwheel.util.DependencyConstraints.with_defaults",
    "سيبويلدوهيل_وتيل_ديتيكت_سي_بروفيدير": "cibuildwheel.util.detect_ci_provider",
    "سيبويلدوهيل_وتيل_سترتوبول": "cibuildwheel.util.strtobool",
    "سيبويلدوهيل_وتيل_سيليكتور_مطابقات": "cibuildwheel.util.selector_matches",
    "سيبويلدوهيل_وتيل_شيل": "cibuildwheel.util.shell",
    "سيبويلدوهيل_وتيل_فليكسيبل_فيرسيون": "cibuildwheel.util.FlexibleVersion",
    "سيبويلدوهيل_وتيل_فورمات_ساف": "cibuildwheel.util.format_safe",
    "سيبويلدوهيل_وتيل_فيرتوالينف": "cibuildwheel.util.virtualenv",
    "سيبويلدوهيل_وتيل_فيكس_انسي_كوديس_فور_جيثوب_اكتيونس": "cibuildwheel.util.fix_ansi_codes_for_github_actions",
    "سيبويلدوهيل_وتيل_قسّم_إعداد_سيتينجس": "cibuildwheel.util.split_config_settings",
    "سيبويلدوهيل_وتيل_كومبين_كونسترينتس": "cibuildwheel.util.combine_constraints",
    "سيبويلدوهيل_وتيل_ملف_ريبورت": "cibuildwheel.util.FileReport",
    "سيبويلدوهيل_وتيل_موف_ملف": "cibuildwheel.util.move_file",
    "سيبويلدوهيل_وتيل_ونبوفيريد": "cibuildwheel.util.Unbuffered",
    "سيبويلدوهيل_وتيل_ونبوفيريد_اكتب": "cibuildwheel.util.Unbuffered.write",
    "سيبويلدوهيل_وتيل_ونبوفيريد_وريتيلينيس": "cibuildwheel.util.Unbuffered.writelines",
    "سيبويلدوهيل_وتيل_ونوراب": "cibuildwheel.util.unwrap",
    "سيبويلدوهيل_وتيل_يكستراكت_اضمم": "cibuildwheel.util.extract_zip",
    "سيبويلدوهيل_وتيل_يكستراكت_تار": "cibuildwheel.util.extract_tar",
    "سيبويلدوهيل_وتيل_ينابل_جراوبس": "cibuildwheel.util.EnableGroups",
    "سيبويلدوهيل_وسي_كونتينير_OCI_بلاتفورم": "cibuildwheel.oci_container.OCIPlatform",
    "سيبويلدوهيل_وسي_كونتينير_OCI_كونتينير": "cibuildwheel.oci_container.OCIContainer",
    "سيبويلدوهيل_وسي_كونتينير_OCI_كونتينير_استدعاء": "cibuildwheel.oci_container.OCIContainer.call",
    "سيبويلدوهيل_وسي_كونتينير_OCI_كونتينير_انسخ_اوت": "cibuildwheel.oci_container.OCIContainer.copy_out",
    "سيبويلدوهيل_وسي_كونتينير_OCI_كونتينير_انسخ_ينتو": "cibuildwheel.oci_container.OCIContainer.copy_into",
    "سيبويلدوهيل_وسي_كونتينير_OCI_كونتينير_جلب_ينفيرونمينت": "cibuildwheel.oci_container.OCIContainer.get_environment",
    "سيبويلدوهيل_وسي_كونتينير_OCI_كونتينير_جلوب": "cibuildwheel.oci_container.OCIContainer.glob",
    "سيبويلدوهيل_وسي_كونتينير_OCI_كونتينير_ديبوج_معلومات": "cibuildwheel.oci_container.OCIContainer.debug_info",
    "سيبويلدوهيل_وسي_كونتينير_OCI_كونتينير_ينجين_إعداد": "cibuildwheel.oci_container.OCIContainerEngineConfig",
    "سيبويلدوهيل_وسي_كونتينير_OCI_كونتينير_ينجين_إعداد_خيارات_سوماري": "cibuildwheel.oci_container.OCIContainerEngineConfig.options_summary",
    "سيبويلدوهيل_وسي_كونتينير_OCI_كونتينير_ينجين_إعداد_فروم_إعداد_نص": "cibuildwheel.oci_container.OCIContainerEngineConfig.from_config_string",
    "سيبويلدوهيل_وسي_كونتينير_OCI_كونتينير_ينفيرونمينت_يكسيكوتور": "cibuildwheel.oci_container.OCIContainer.environment_executor",
    "سيبويلدوهيل_وسي_كونتينير_شيل_كوت": "cibuildwheel.oci_container.shell_quote",
    "سيبويلدوهيل_يرورس_OCI_ينجين_تو_ولد_خطأ": "cibuildwheel.errors.OCIEngineTooOldError",
    "سيبويلدوهيل_يرورس_الريدي_بويلت_وهيل_خطأ": "cibuildwheel.errors.AlreadyBuiltWheelError",
    "سيبويلدوهيل_يرورس_ديبريكاتيون_خطأ": "cibuildwheel.errors.DeprecationError",
    "سيبويلدوهيل_يرورس_ريبير_ستيب_برودوسيد_نو_وهيل_خطأ": "cibuildwheel.errors.RepairStepProducedNoWheelError",
    "سيبويلدوهيل_يرورس_فاتال_خطأ": "cibuildwheel.errors.FatalError",
    "سيبويلدوهيل_يرورس_كونفيجوراتيون_خطأ": "cibuildwheel.errors.ConfigurationError",
    "سيبويلدوهيل_يرورس_نوثينج_إلى_دو_خطأ": "cibuildwheel.errors.NothingToDoError",
    "سيبويلدوهيل_يرورس_نون_بلاتفورم_وهيل_خطأ": "cibuildwheel.errors.NonPlatformWheelError",
    "سيبويلدوهيل_يكسترا_برينتابل": "cibuildwheel.extra.Printable",
    "سيبويلدوهيل_يكسترا_فرّغ_بيثون_كونفيجوراتيونس": "cibuildwheel.extra.dump_python_configurations",
    "سيبويلدوهيل_ينفيرونمينت_بارس_ينفيرونمينت": "cibuildwheel.environment.parse_environment",
    "سيبويلدوهيل_ينفيرونمينت_بارسيد_ينفيرونمينت": "cibuildwheel.environment.ParsedEnvironment",
    "سيبويلدوهيل_ينفيرونمينت_بارسيد_ينفيرونمينت_أضف": "cibuildwheel.environment.ParsedEnvironment.add",
    "سيبويلدوهيل_ينفيرونمينت_بارسيد_ينفيرونمينت_اس_ديكتيوناري": "cibuildwheel.environment.ParsedEnvironment.as_dictionary",
    "سيبويلدوهيل_ينفيرونمينت_بارسيد_ينفيرونمينت_خيارات_سوماري": "cibuildwheel.environment.ParsedEnvironment.options_summary",
    "سيبويلدوهيل_ينفيرونمينت_قسّم_ينف_عناصر": "cibuildwheel.environment.split_env_items",
    "سيبويلدوهيل_ينفيرونمينت_ينفيرونمينت_اسيجنمينت": "cibuildwheel.environment.EnvironmentAssignment",
    "سيبويلدوهيل_ينفيرونمينت_ينفيرونمينت_اسيجنمينت_باش": "cibuildwheel.environment.EnvironmentAssignmentBash",
    "سيبويلدوهيل_ينفيرونمينت_ينفيرونمينت_اسيجنمينت_باش_يفالواتيد_قيمة": "cibuildwheel.environment.EnvironmentAssignmentBash.evaluated_value",
    "سيبويلدوهيل_ينفيرونمينت_ينفيرونمينت_اسيجنمينت_راو": "cibuildwheel.environment.EnvironmentAssignmentRaw",
    "سيبويلدوهيل_ينفيرونمينت_ينفيرونمينت_اسيجنمينت_راو_يفالواتيد_قيمة": "cibuildwheel.environment.EnvironmentAssignmentRaw.evaluated_value",
    "سيبويلدوهيل_ينفيرونمينت_ينفيرونمينت_اسيجنمينت_يفالواتيد_قيمة": "cibuildwheel.environment.EnvironmentAssignment.evaluated_value",
    "سيبويلدوهيل_ينفيرونمينت_ينفيرونمينت_بارس_خطأ": "cibuildwheel.environment.EnvironmentParseError",
}

CIBUILDWHEEL_CONSTS = {
    "سيبويلدوهيل_وتيل_IS_WIN": "cibuildwheel.util.IS_WIN",
    "سيبويلدوهيل_وسي_كونتينير_OCI_كونتينير_وتيليتي_بيثون": "cibuildwheel.oci_container.OCIContainer.UTILITY_PYTHON",
}

IMPORT_MODULES = ['cibuildwheel', 'cibuildwheel.architecture', 'cibuildwheel.bashlex_eval', 'cibuildwheel.environment', 'cibuildwheel.errors', 'cibuildwheel.extra', 'cibuildwheel.linux', 'cibuildwheel.logger', 'cibuildwheel.macos', 'cibuildwheel.oci_container', 'cibuildwheel.options', 'cibuildwheel.projectfiles', 'cibuildwheel.pyodide', 'cibuildwheel.schema', 'cibuildwheel.typing', 'cibuildwheel.util', 'cibuildwheel.windows']
IMPORT_CHECK = r"(?<![\w.])(?:cibuildwheel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CIBUILDWHEEL_HELP = [
    "# cibuildwheel - مكتبة cibuildwheel — مكتبة cibuildwheel للغة APL للغة APL",
]

_CIBUILDWHEEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cibuildwheel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CIBUILDWHEEL_CONSTS:
        return CIBUILDWHEEL_CONSTS[word]
    if word in CIBUILDWHEEL_FUNCS:
        return CIBUILDWHEEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CIBUILDWHEEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CIBUILDWHEEL_TOKEN.sub(_cibuildwheel_replace, text)
