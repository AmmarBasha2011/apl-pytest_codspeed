"""مولّد تلقائياً — مكتبة pytest_codspeed لـ APL.

مكتبة pytest_codspeed للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_codspeed، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_CODSPEED_FUNCS = {
    "بيتيست_كودسبيد_إعداد_بيدانتيك_خيارات": "pytest_codspeed.config.PedanticOptions",
    "بيتيست_كودسبيد_إعداد_بيدانتيك_خيارات_سيتوب_اند_جلب_ارجس_كوارجس": "pytest_codspeed.config.PedanticOptions.setup_and_get_args_kwargs",
    "بيتيست_كودسبيد_إعداد_بينتشمارك_ماركير_خيارات": "pytest_codspeed.config.BenchmarkMarkerOptions",
    "بيتيست_كودسبيد_إعداد_بينتشمارك_ماركير_خيارات_فروم_بيتيست_عنصر": "pytest_codspeed.config.BenchmarkMarkerOptions.from_pytest_item",
    "بيتيست_كودسبيد_إعداد_كود_سبيد_إعداد": "pytest_codspeed.config.CodSpeedConfig",
    "بيتيست_كودسبيد_إعداد_كود_سبيد_إعداد_فروم_بيتيست_إعداد": "pytest_codspeed.config.CodSpeedConfig.from_pytest_config",
    "بيتيست_كودسبيد_بلوجين_بيتيست_ادوبتيون": "pytest_codspeed.plugin.pytest_addoption",
    "بيتيست_كودسبيد_بلوجين_بيتيست_رونتيست_بروتوكول": "pytest_codspeed.plugin.pytest_runtest_protocol",
    "بيتيست_كودسبيد_بلوجين_بيتيست_ريبورت_هيدير": "pytest_codspeed.plugin.pytest_report_header",
    "بيتيست_كودسبيد_بلوجين_بيتيست_سيسيونستارت": "pytest_codspeed.plugin.pytest_sessionstart",
    "بيتيست_كودسبيد_بلوجين_بيتيست_سيسيونفينيش": "pytest_codspeed.plugin.pytest_sessionfinish",
    "بيتيست_كودسبيد_بلوجين_بيتيست_كوليكتيون_موديفيتيمس": "pytest_codspeed.plugin.pytest_collection_modifyitems",
    "بيتيست_كودسبيد_بلوجين_بيتيست_كونفيجور": "pytest_codspeed.plugin.pytest_configure",
    "بيتيست_كودسبيد_بلوجين_بينتشمارك_فيكستور": "pytest_codspeed.plugin.BenchmarkFixture",
    "بيتيست_كودسبيد_بلوجين_بينتشمارك_فيكستور_بيدانتيك": "pytest_codspeed.plugin.BenchmarkFixture.pedantic",
    "بيتيست_كودسبيد_بلوجين_جلب_بلوجين": "pytest_codspeed.plugin.get_plugin",
    "بيتيست_كودسبيد_بلوجين_شاولد_بينتشمارك_عنصر": "pytest_codspeed.plugin.should_benchmark_item",
    "بيتيست_كودسبيد_بلوجين_كود_سبيد_بلوجين": "pytest_codspeed.plugin.CodSpeedPlugin",
    "بيتيست_كودسبيد_بلوجين_وارن_يف_ونسوبورتيد_بيثون_فيرسيون": "pytest_codspeed.plugin.warn_if_unsupported_python_version",
    "بيتيست_كودسبيد_بلوجين_وراب_رونتيست": "pytest_codspeed.plugin.wrap_runtest",
    "بيتيست_كودسبيد_بلوجين_يملك_بينتشمارك_فيكستور": "pytest_codspeed.plugin.has_benchmark_fixture",
    "بيتيست_كودسبيد_بلوجين_يملك_بينتشمارك_ماركير": "pytest_codspeed.plugin.has_benchmark_marker",
    "بيتيست_كودسبيد_وتيلس_جلب_جيت_ريلاتيف_مسار": "pytest_codspeed.utils.get_git_relative_path",
    "بيتيست_كودسبيد_وتيلس_جلب_جيت_ريلاتيف_وري_اند_اسم": "pytest_codspeed.utils.get_git_relative_uri_and_name",
    "بيتيست_كودسبيد_وتيلس_جلب_ينفيرونمينت_ميتاداتا": "pytest_codspeed.utils.get_environment_metadata",
    "بيتيست_كودسبيد_ينسترومينتس_اناليسيس_اناليسيس_ينسترومينت": "pytest_codspeed.instruments.analysis.AnalysisInstrument",
    "بيتيست_كودسبيد_ينسترومينتس_اناليسيس_اناليسيس_ينسترومينت_جلب_نتيجة_قاموس": "pytest_codspeed.instruments.analysis.AnalysisInstrument.get_result_dict",
    "بيتيست_كودسبيد_ينسترومينتس_اناليسيس_اناليسيس_ينسترومينت_جلب_ينسترومينت_إعداد_نص_اند_وارنس": "pytest_codspeed.instruments.analysis.AnalysisInstrument.get_instrument_config_str_and_warns",
    "بيتيست_كودسبيد_ينسترومينتس_اناليسيس_اناليسيس_ينسترومينت_ريبورت": "pytest_codspeed.instruments.analysis.AnalysisInstrument.report",
    "بيتيست_كودسبيد_ينسترومينتس_اناليسيس_اناليسيس_ينسترومينت_ميسور": "pytest_codspeed.instruments.analysis.AnalysisInstrument.measure",
    "بيتيست_كودسبيد_ينسترومينتس_اناليسيس_اناليسيس_ينسترومينت_ميسور_بيدانتيك": "pytest_codspeed.instruments.analysis.AnalysisInstrument.measure_pedantic",
    "بيتيست_كودسبيد_ينسترومينتس_جلب_ينسترومينت_فروم_نمط": "pytest_codspeed.instruments.get_instrument_from_mode",
    "بيتيست_كودسبيد_ينسترومينتس_ميسوريمينت_نمط": "pytest_codspeed.instruments.MeasurementMode",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_كالجريند_أضف_وبج_سكيب": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.callgrind_add_obj_skip",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_كالجريند_إيقاف_ينسترومينتاتيون": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.callgrind_stop_instrumentation",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_كالجريند_بدء_ينسترومينتاتيون": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.callgrind_start_instrumentation",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_أضف_ماركير": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_add_marker",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_إيقاف_بينتشمارك": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_stop_benchmark",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_اكتب_ينفيرونمينت": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_write_environment",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_بدء_بينتشمارك": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_start_benchmark",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_ضبط_فيتور": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_set_feature",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_ضبط_يكسيكوتيد_بينتشمارك": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_set_executed_benchmark",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_ضبط_ينتيجراتيون": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_set_integration",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_ضبط_ينفيرونمينت": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_set_environment",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_ضبط_ينفيرونمينت_قائمة": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_set_environment_list",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_كورينت_تيميستامب": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_current_timestamp",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_هل_ينسترومينتيد": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_is_instrumented",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_ينيت": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_init",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس": "pytest_codspeed.instruments.hooks.InstrumentHooks",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_أضف_بينتشمارك_تيميستامبس": "pytest_codspeed.instruments.hooks.InstrumentHooks.add_benchmark_timestamps",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_أضف_ماركير": "pytest_codspeed.instruments.hooks.InstrumentHooks.add_marker",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_إيقاف_بينتشمارك": "pytest_codspeed.instruments.hooks.InstrumentHooks.stop_benchmark",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_اكتب_ينفيرونمينت": "pytest_codspeed.instruments.hooks.InstrumentHooks.write_environment",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_بدء_بينتشمارك": "pytest_codspeed.instruments.hooks.InstrumentHooks.start_benchmark",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_ديسابل_كالجريند_ماركيرس": "pytest_codspeed.instruments.hooks.InstrumentHooks.disable_callgrind_markers",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_ضبط_يكسيكوتيد_بينتشمارك": "pytest_codspeed.instruments.hooks.InstrumentHooks.set_executed_benchmark",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_ضبط_ينتيجراتيون": "pytest_codspeed.instruments.hooks.InstrumentHooks.set_integration",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_ضبط_ينفيرونمينت": "pytest_codspeed.instruments.hooks.InstrumentHooks.set_environment",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_ضبط_ينفيرونمينت_قائمة": "pytest_codspeed.instruments.hooks.InstrumentHooks.set_environment_list",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_كورينت_تيميستامب": "pytest_codspeed.instruments.hooks.InstrumentHooks.current_timestamp",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_كوليكت_اند_اكتب_بيثون_ينفيرونمينت": "pytest_codspeed.instruments.hooks.InstrumentHooks.collect_and_write_python_environment",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_هل_ينسترومينتيد": "pytest_codspeed.instruments.hooks.InstrumentHooks.is_instrumented",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_بينتشمارك": "pytest_codspeed.instruments.walltime.Benchmark",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_بينتشمارك_إحصاءات": "pytest_codspeed.instruments.walltime.BenchmarkStats",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_بينتشمارك_إحصاءات_فروم_قائمة": "pytest_codspeed.instruments.walltime.BenchmarkStats.from_list",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_بينتشمارك_إعداد": "pytest_codspeed.instruments.walltime.BenchmarkConfig",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_بينتشمارك_إعداد_فروم_كودسبيد_إعداد_اند_ماركير_بيانات": "pytest_codspeed.instruments.walltime.BenchmarkConfig.from_codspeed_config_and_marker_data",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_فورمات_وقت": "pytest_codspeed.instruments.walltime.format_time",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_وال_وقت_ينسترومينت": "pytest_codspeed.instruments.walltime.WallTimeInstrument",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_وال_وقت_ينسترومينت_جلب_نتيجة_قاموس": "pytest_codspeed.instruments.walltime.WallTimeInstrument.get_result_dict",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_وال_وقت_ينسترومينت_جلب_ينسترومينت_إعداد_نص_اند_وارنس": "pytest_codspeed.instruments.walltime.WallTimeInstrument.get_instrument_config_str_and_warns",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_وال_وقت_ينسترومينت_ريبورت": "pytest_codspeed.instruments.walltime.WallTimeInstrument.report",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_وال_وقت_ينسترومينت_ميسور": "pytest_codspeed.instruments.walltime.WallTimeInstrument.measure",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_وال_وقت_ينسترومينت_ميسور_بيدانتيك": "pytest_codspeed.instruments.walltime.WallTimeInstrument.measure_pedantic",
    "بيتيست_كودسبيد_ينسترومينتس_ينسترومينت": "pytest_codspeed.instruments.Instrument",
    "بيتيست_كودسبيد_ينسترومينتس_ينسترومينت_جلب_نتيجة_قاموس": "pytest_codspeed.instruments.Instrument.get_result_dict",
    "بيتيست_كودسبيد_ينسترومينتس_ينسترومينت_جلب_ينسترومينت_إعداد_نص_اند_وارنس": "pytest_codspeed.instruments.Instrument.get_instrument_config_str_and_warns",
    "بيتيست_كودسبيد_ينسترومينتس_ينسترومينت_ريبورت": "pytest_codspeed.instruments.Instrument.report",
    "بيتيست_كودسبيد_ينسترومينتس_ينسترومينت_ميسور": "pytest_codspeed.instruments.Instrument.measure",
    "بيتيست_كودسبيد_ينسترومينتس_ينسترومينت_ميسور_بيدانتيك": "pytest_codspeed.instruments.Instrument.measure_pedantic",
}

PYTEST_CODSPEED_CONSTS = {
    "بيتيست_كودسبيد_إعداد_TYPE_تشيكينج": "pytest_codspeed.config.TYPE_CHECKING",
    "بيتيست_كودسبيد_بلوجين_HAS_بيتيست_ريجيستير_فيكستور": "pytest_codspeed.plugin.HAS_PYTEST_REGISTER_FIXTURE",
    "بيتيست_كودسبيد_بلوجين_IS_بيتيست_SPEED_ينستاليد": "pytest_codspeed.plugin.IS_PYTEST_SPEED_INSTALLED",
    "بيتيست_كودسبيد_بلوجين_IS_بيتيست_بينتشمارك_ينستاليد": "pytest_codspeed.plugin.IS_PYTEST_BENCHMARK_INSTALLED",
    "بيتيست_كودسبيد_بلوجين_TYPE_تشيكينج": "pytest_codspeed.plugin.TYPE_CHECKING",
    "بيتيست_كودسبيد_بلوجين_بلوجين_NAME": "pytest_codspeed.plugin.PLUGIN_NAME",
    "بيتيست_كودسبيد_بلوجين_قبل_بيتيست_8_1_1": "pytest_codspeed.plugin.BEFORE_PYTEST_8_1_1",
    "بيتيست_كودسبيد_وتيلس_HAS_بيتيست_ريجيستير_فيكستور": "pytest_codspeed.utils.HAS_PYTEST_REGISTER_FIXTURE",
    "بيتيست_كودسبيد_وتيلس_IS_بيتيست_SPEED_ينستاليد": "pytest_codspeed.utils.IS_PYTEST_SPEED_INSTALLED",
    "بيتيست_كودسبيد_وتيلس_IS_بيتيست_بينتشمارك_ينستاليد": "pytest_codspeed.utils.IS_PYTEST_BENCHMARK_INSTALLED",
    "بيتيست_كودسبيد_وتيلس_سوبورتس_PERF_ترامبولين": "pytest_codspeed.utils.SUPPORTS_PERF_TRAMPOLINE",
    "بيتيست_كودسبيد_وتيلس_قبل_بيتيست_8_1_1": "pytest_codspeed.utils.BEFORE_PYTEST_8_1_1",
    "بيتيست_كودسبيد_ينسترومينتس_TYPE_تشيكينج": "pytest_codspeed.instruments.TYPE_CHECKING",
    "بيتيست_كودسبيد_ينسترومينتس_اناليسيس_TYPE_تشيكينج": "pytest_codspeed.instruments.analysis.TYPE_CHECKING",
    "بيتيست_كودسبيد_ينسترومينتس_اناليسيس_سوبورتس_PERF_ترامبولين": "pytest_codspeed.instruments.analysis.SUPPORTS_PERF_TRAMPOLINE",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_TYPE_تشيكينج": "pytest_codspeed.instruments.hooks.TYPE_CHECKING",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_فيتور_ديسابل_كالجريند_ماركيرس": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.FEATURE_DISABLE_CALLGRIND_MARKERS",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ماركير_TYPE_بينتشمارك_END": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.MARKER_TYPE_BENCHMARK_END",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ماركير_TYPE_بينتشمارك_START": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.MARKER_TYPE_BENCHMARK_START",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ماركير_TYPE_عينة_END": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.MARKER_TYPE_SAMPLE_END",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ماركير_TYPE_عينة_START": "pytest_codspeed.instruments.hooks.dist_instrument_hooks.MARKER_TYPE_SAMPLE_START",
    "بيتيست_كودسبيد_ينسترومينتس_هوكس_سوبورتس_PERF_ترامبولين": "pytest_codspeed.instruments.hooks.SUPPORTS_PERF_TRAMPOLINE",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_IQR_اوتلير_عامل": "pytest_codspeed.instruments.walltime.IQR_OUTLIER_FACTOR",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_STDEV_اوتلير_عامل": "pytest_codspeed.instruments.walltime.STDEV_OUTLIER_FACTOR",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_TIMER_ريسولوتيون_NS": "pytest_codspeed.instruments.walltime.TIMER_RESOLUTION_NS",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_TYPE_تشيكينج": "pytest_codspeed.instruments.walltime.TYPE_CHECKING",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_افتراضي_MAX_TIME_NS": "pytest_codspeed.instruments.walltime.DEFAULT_MAX_TIME_NS",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_افتراضي_MIN_ROUND_TIME_NS": "pytest_codspeed.instruments.walltime.DEFAULT_MIN_ROUND_TIME_NS",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_افتراضي_وارموب_TIME_NS": "pytest_codspeed.instruments.walltime.DEFAULT_WARMUP_TIME_NS",
    "بيتيست_كودسبيد_ينسترومينتس_والتيم_سوبورتس_PERF_ترامبولين": "pytest_codspeed.instruments.walltime.SUPPORTS_PERF_TRAMPOLINE",
}

IMPORT_MODULES = ['pytest_codspeed', 'pytest_codspeed.config', 'pytest_codspeed.instruments', 'pytest_codspeed.instruments.analysis', 'pytest_codspeed.instruments.hooks', 'pytest_codspeed.instruments.hooks.dist_instrument_hooks', 'pytest_codspeed.instruments.walltime', 'pytest_codspeed.plugin', 'pytest_codspeed.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_codspeed)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_CODSPEED_HELP = [
    "# pytest_codspeed - مكتبة pytest_codspeed للغة APL",
]

_PYTEST_CODSPEED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_codspeed_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_CODSPEED_CONSTS:
        return PYTEST_CODSPEED_CONSTS[word]
    if word in PYTEST_CODSPEED_FUNCS:
        return PYTEST_CODSPEED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_CODSPEED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_CODSPEED_TOKEN.sub(_pytest_codspeed_replace, text)
