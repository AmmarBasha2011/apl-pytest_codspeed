# مكتبة pytest_codspeed للغة APL

مكتبة pytest_codspeed للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_codspeed`.

## التثبيت

```
عمار مكتبة تحميل pytest_codspeed
```

أو من داخل مشروعك:

```apl
استورد pytest_codspeed
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_codspeed`، فلازم تكون متسطبة:

```
pip install pytest-codspeed
```

## الكلمات اللي بتضيفها

**110 عنصراً عربياً** (الدوال: 80، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_كودسبيد_إعداد_بيدانتيك_خيارات` | `pytest_codspeed.config.PedanticOptions` | دالة |
| `بيتيست_كودسبيد_إعداد_بيدانتيك_خيارات_سيتوب_اند_جلب_ارجس_كوارجس` | `pytest_codspeed.config.PedanticOptions.setup_and_get_args_kwargs` | دالة |
| `بيتيست_كودسبيد_إعداد_بينتشمارك_ماركير_خيارات` | `pytest_codspeed.config.BenchmarkMarkerOptions` | دالة |
| `بيتيست_كودسبيد_إعداد_بينتشمارك_ماركير_خيارات_فروم_بيتيست_عنصر` | `pytest_codspeed.config.BenchmarkMarkerOptions.from_pytest_item` | دالة |
| `بيتيست_كودسبيد_إعداد_كود_سبيد_إعداد` | `pytest_codspeed.config.CodSpeedConfig` | دالة |
| `بيتيست_كودسبيد_إعداد_كود_سبيد_إعداد_فروم_بيتيست_إعداد` | `pytest_codspeed.config.CodSpeedConfig.from_pytest_config` | دالة |
| `بيتيست_كودسبيد_بلوجين_بيتيست_ادوبتيون` | `pytest_codspeed.plugin.pytest_addoption` | دالة |
| `بيتيست_كودسبيد_بلوجين_بيتيست_رونتيست_بروتوكول` | `pytest_codspeed.plugin.pytest_runtest_protocol` | دالة |
| `بيتيست_كودسبيد_بلوجين_بيتيست_ريبورت_هيدير` | `pytest_codspeed.plugin.pytest_report_header` | دالة |
| `بيتيست_كودسبيد_بلوجين_بيتيست_سيسيونستارت` | `pytest_codspeed.plugin.pytest_sessionstart` | دالة |
| `بيتيست_كودسبيد_بلوجين_بيتيست_سيسيونفينيش` | `pytest_codspeed.plugin.pytest_sessionfinish` | دالة |
| `بيتيست_كودسبيد_بلوجين_بيتيست_كوليكتيون_موديفيتيمس` | `pytest_codspeed.plugin.pytest_collection_modifyitems` | دالة |
| `بيتيست_كودسبيد_بلوجين_بيتيست_كونفيجور` | `pytest_codspeed.plugin.pytest_configure` | دالة |
| `بيتيست_كودسبيد_بلوجين_بينتشمارك_فيكستور` | `pytest_codspeed.plugin.BenchmarkFixture` | دالة |
| `بيتيست_كودسبيد_بلوجين_بينتشمارك_فيكستور_بيدانتيك` | `pytest_codspeed.plugin.BenchmarkFixture.pedantic` | دالة |
| `بيتيست_كودسبيد_بلوجين_جلب_بلوجين` | `pytest_codspeed.plugin.get_plugin` | دالة |
| `بيتيست_كودسبيد_بلوجين_شاولد_بينتشمارك_عنصر` | `pytest_codspeed.plugin.should_benchmark_item` | دالة |
| `بيتيست_كودسبيد_بلوجين_كود_سبيد_بلوجين` | `pytest_codspeed.plugin.CodSpeedPlugin` | دالة |
| `بيتيست_كودسبيد_بلوجين_وارن_يف_ونسوبورتيد_بيثون_فيرسيون` | `pytest_codspeed.plugin.warn_if_unsupported_python_version` | دالة |
| `بيتيست_كودسبيد_بلوجين_وراب_رونتيست` | `pytest_codspeed.plugin.wrap_runtest` | دالة |
| `بيتيست_كودسبيد_بلوجين_يملك_بينتشمارك_فيكستور` | `pytest_codspeed.plugin.has_benchmark_fixture` | دالة |
| `بيتيست_كودسبيد_بلوجين_يملك_بينتشمارك_ماركير` | `pytest_codspeed.plugin.has_benchmark_marker` | دالة |
| `بيتيست_كودسبيد_وتيلس_جلب_جيت_ريلاتيف_مسار` | `pytest_codspeed.utils.get_git_relative_path` | دالة |
| `بيتيست_كودسبيد_وتيلس_جلب_جيت_ريلاتيف_وري_اند_اسم` | `pytest_codspeed.utils.get_git_relative_uri_and_name` | دالة |
| `بيتيست_كودسبيد_وتيلس_جلب_ينفيرونمينت_ميتاداتا` | `pytest_codspeed.utils.get_environment_metadata` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_اناليسيس_اناليسيس_ينسترومينت` | `pytest_codspeed.instruments.analysis.AnalysisInstrument` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_اناليسيس_اناليسيس_ينسترومينت_جلب_نتيجة_قاموس` | `pytest_codspeed.instruments.analysis.AnalysisInstrument.get_result_dict` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_اناليسيس_اناليسيس_ينسترومينت_جلب_ينسترومينت_إعداد_نص_اند_وارنس` | `pytest_codspeed.instruments.analysis.AnalysisInstrument.get_instrument_config_str_and_warns` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_اناليسيس_اناليسيس_ينسترومينت_ريبورت` | `pytest_codspeed.instruments.analysis.AnalysisInstrument.report` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_اناليسيس_اناليسيس_ينسترومينت_ميسور` | `pytest_codspeed.instruments.analysis.AnalysisInstrument.measure` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_اناليسيس_اناليسيس_ينسترومينت_ميسور_بيدانتيك` | `pytest_codspeed.instruments.analysis.AnalysisInstrument.measure_pedantic` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_جلب_ينسترومينت_فروم_نمط` | `pytest_codspeed.instruments.get_instrument_from_mode` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_ميسوريمينت_نمط` | `pytest_codspeed.instruments.MeasurementMode` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_كالجريند_أضف_وبج_سكيب` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.callgrind_add_obj_skip` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_كالجريند_إيقاف_ينسترومينتاتيون` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.callgrind_stop_instrumentation` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_كالجريند_بدء_ينسترومينتاتيون` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.callgrind_start_instrumentation` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_أضف_ماركير` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_add_marker` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_إيقاف_بينتشمارك` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_stop_benchmark` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_اكتب_ينفيرونمينت` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_write_environment` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_بدء_بينتشمارك` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_start_benchmark` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_ضبط_فيتور` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_set_feature` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_ضبط_يكسيكوتيد_بينتشمارك` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_set_executed_benchmark` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_ضبط_ينتيجراتيون` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_set_integration` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_ضبط_ينفيرونمينت` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_set_environment` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_ضبط_ينفيرونمينت_قائمة` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_set_environment_list` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_كورينت_تيميستامب` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_current_timestamp` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_هل_ينسترومينتيد` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_is_instrumented` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ينسترومينت_هوكس_ينيت` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.instrument_hooks_init` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس` | `pytest_codspeed.instruments.hooks.InstrumentHooks` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_أضف_بينتشمارك_تيميستامبس` | `pytest_codspeed.instruments.hooks.InstrumentHooks.add_benchmark_timestamps` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_أضف_ماركير` | `pytest_codspeed.instruments.hooks.InstrumentHooks.add_marker` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_إيقاف_بينتشمارك` | `pytest_codspeed.instruments.hooks.InstrumentHooks.stop_benchmark` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_اكتب_ينفيرونمينت` | `pytest_codspeed.instruments.hooks.InstrumentHooks.write_environment` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_بدء_بينتشمارك` | `pytest_codspeed.instruments.hooks.InstrumentHooks.start_benchmark` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_ديسابل_كالجريند_ماركيرس` | `pytest_codspeed.instruments.hooks.InstrumentHooks.disable_callgrind_markers` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_ضبط_يكسيكوتيد_بينتشمارك` | `pytest_codspeed.instruments.hooks.InstrumentHooks.set_executed_benchmark` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_ضبط_ينتيجراتيون` | `pytest_codspeed.instruments.hooks.InstrumentHooks.set_integration` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_ضبط_ينفيرونمينت` | `pytest_codspeed.instruments.hooks.InstrumentHooks.set_environment` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_ضبط_ينفيرونمينت_قائمة` | `pytest_codspeed.instruments.hooks.InstrumentHooks.set_environment_list` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_كورينت_تيميستامب` | `pytest_codspeed.instruments.hooks.InstrumentHooks.current_timestamp` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_كوليكت_اند_اكتب_بيثون_ينفيرونمينت` | `pytest_codspeed.instruments.hooks.InstrumentHooks.collect_and_write_python_environment` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ينسترومينت_هوكس_هل_ينسترومينتيد` | `pytest_codspeed.instruments.hooks.InstrumentHooks.is_instrumented` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_بينتشمارك` | `pytest_codspeed.instruments.walltime.Benchmark` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_بينتشمارك_إحصاءات` | `pytest_codspeed.instruments.walltime.BenchmarkStats` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_بينتشمارك_إحصاءات_فروم_قائمة` | `pytest_codspeed.instruments.walltime.BenchmarkStats.from_list` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_بينتشمارك_إعداد` | `pytest_codspeed.instruments.walltime.BenchmarkConfig` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_بينتشمارك_إعداد_فروم_كودسبيد_إعداد_اند_ماركير_بيانات` | `pytest_codspeed.instruments.walltime.BenchmarkConfig.from_codspeed_config_and_marker_data` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_فورمات_وقت` | `pytest_codspeed.instruments.walltime.format_time` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_وال_وقت_ينسترومينت` | `pytest_codspeed.instruments.walltime.WallTimeInstrument` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_وال_وقت_ينسترومينت_جلب_نتيجة_قاموس` | `pytest_codspeed.instruments.walltime.WallTimeInstrument.get_result_dict` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_وال_وقت_ينسترومينت_جلب_ينسترومينت_إعداد_نص_اند_وارنس` | `pytest_codspeed.instruments.walltime.WallTimeInstrument.get_instrument_config_str_and_warns` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_وال_وقت_ينسترومينت_ريبورت` | `pytest_codspeed.instruments.walltime.WallTimeInstrument.report` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_وال_وقت_ينسترومينت_ميسور` | `pytest_codspeed.instruments.walltime.WallTimeInstrument.measure` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_وال_وقت_ينسترومينت_ميسور_بيدانتيك` | `pytest_codspeed.instruments.walltime.WallTimeInstrument.measure_pedantic` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_ينسترومينت` | `pytest_codspeed.instruments.Instrument` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_ينسترومينت_جلب_نتيجة_قاموس` | `pytest_codspeed.instruments.Instrument.get_result_dict` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_ينسترومينت_جلب_ينسترومينت_إعداد_نص_اند_وارنس` | `pytest_codspeed.instruments.Instrument.get_instrument_config_str_and_warns` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_ينسترومينت_ريبورت` | `pytest_codspeed.instruments.Instrument.report` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_ينسترومينت_ميسور` | `pytest_codspeed.instruments.Instrument.measure` | دالة |
| `بيتيست_كودسبيد_ينسترومينتس_ينسترومينت_ميسور_بيدانتيك` | `pytest_codspeed.instruments.Instrument.measure_pedantic` | دالة |
| `بيتيست_كودسبيد_إعداد_TYPE_تشيكينج` | `pytest_codspeed.config.TYPE_CHECKING` | ثابت |
| `بيتيست_كودسبيد_بلوجين_HAS_بيتيست_ريجيستير_فيكستور` | `pytest_codspeed.plugin.HAS_PYTEST_REGISTER_FIXTURE` | ثابت |
| `بيتيست_كودسبيد_بلوجين_IS_بيتيست_SPEED_ينستاليد` | `pytest_codspeed.plugin.IS_PYTEST_SPEED_INSTALLED` | ثابت |
| `بيتيست_كودسبيد_بلوجين_IS_بيتيست_بينتشمارك_ينستاليد` | `pytest_codspeed.plugin.IS_PYTEST_BENCHMARK_INSTALLED` | ثابت |
| `بيتيست_كودسبيد_بلوجين_TYPE_تشيكينج` | `pytest_codspeed.plugin.TYPE_CHECKING` | ثابت |
| `بيتيست_كودسبيد_بلوجين_بلوجين_NAME` | `pytest_codspeed.plugin.PLUGIN_NAME` | ثابت |
| `بيتيست_كودسبيد_بلوجين_قبل_بيتيست_8_1_1` | `pytest_codspeed.plugin.BEFORE_PYTEST_8_1_1` | ثابت |
| `بيتيست_كودسبيد_وتيلس_HAS_بيتيست_ريجيستير_فيكستور` | `pytest_codspeed.utils.HAS_PYTEST_REGISTER_FIXTURE` | ثابت |
| `بيتيست_كودسبيد_وتيلس_IS_بيتيست_SPEED_ينستاليد` | `pytest_codspeed.utils.IS_PYTEST_SPEED_INSTALLED` | ثابت |
| `بيتيست_كودسبيد_وتيلس_IS_بيتيست_بينتشمارك_ينستاليد` | `pytest_codspeed.utils.IS_PYTEST_BENCHMARK_INSTALLED` | ثابت |
| `بيتيست_كودسبيد_وتيلس_سوبورتس_PERF_ترامبولين` | `pytest_codspeed.utils.SUPPORTS_PERF_TRAMPOLINE` | ثابت |
| `بيتيست_كودسبيد_وتيلس_قبل_بيتيست_8_1_1` | `pytest_codspeed.utils.BEFORE_PYTEST_8_1_1` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_TYPE_تشيكينج` | `pytest_codspeed.instruments.TYPE_CHECKING` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_اناليسيس_TYPE_تشيكينج` | `pytest_codspeed.instruments.analysis.TYPE_CHECKING` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_اناليسيس_سوبورتس_PERF_ترامبولين` | `pytest_codspeed.instruments.analysis.SUPPORTS_PERF_TRAMPOLINE` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_TYPE_تشيكينج` | `pytest_codspeed.instruments.hooks.TYPE_CHECKING` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_فيتور_ديسابل_كالجريند_ماركيرس` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.FEATURE_DISABLE_CALLGRIND_MARKERS` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ماركير_TYPE_بينتشمارك_END` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.MARKER_TYPE_BENCHMARK_END` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ماركير_TYPE_بينتشمارك_START` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.MARKER_TYPE_BENCHMARK_START` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ماركير_TYPE_عينة_END` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.MARKER_TYPE_SAMPLE_END` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_ديست_ينسترومينت_هوكس_ماركير_TYPE_عينة_START` | `pytest_codspeed.instruments.hooks.dist_instrument_hooks.MARKER_TYPE_SAMPLE_START` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_هوكس_سوبورتس_PERF_ترامبولين` | `pytest_codspeed.instruments.hooks.SUPPORTS_PERF_TRAMPOLINE` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_IQR_اوتلير_عامل` | `pytest_codspeed.instruments.walltime.IQR_OUTLIER_FACTOR` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_STDEV_اوتلير_عامل` | `pytest_codspeed.instruments.walltime.STDEV_OUTLIER_FACTOR` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_TIMER_ريسولوتيون_NS` | `pytest_codspeed.instruments.walltime.TIMER_RESOLUTION_NS` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_TYPE_تشيكينج` | `pytest_codspeed.instruments.walltime.TYPE_CHECKING` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_افتراضي_MAX_TIME_NS` | `pytest_codspeed.instruments.walltime.DEFAULT_MAX_TIME_NS` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_افتراضي_MIN_ROUND_TIME_NS` | `pytest_codspeed.instruments.walltime.DEFAULT_MIN_ROUND_TIME_NS` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_افتراضي_وارموب_TIME_NS` | `pytest_codspeed.instruments.walltime.DEFAULT_WARMUP_TIME_NS` | ثابت |
| `بيتيست_كودسبيد_ينسترومينتس_والتيم_سوبورتس_PERF_ترامبولين` | `pytest_codspeed.instruments.walltime.SUPPORTS_PERF_TRAMPOLINE` | ثابت |
