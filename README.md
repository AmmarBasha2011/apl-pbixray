Last updated: 2026-12-05

# مكتبة pbixray للغة APL

مكتبة pbixray للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pbixray`.

## التثبيت

```
عمار مكتبة تحميل pbixray
```

أو من داخل مشروعك:

```apl
استورد pbixray
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pbixray`، فلازم تكون متسطبة:

```
pip install pbixray
```

## الكلمات اللي بتضيفها

**160 عنصراً عربياً** (الدوال: 155، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكسري_ابف_بارسير_ابف_بارسير` | `pbixray.abf.parser.AbfParser` | دالة |
| `بيكسري_ابف_باكوب_سجل_باكوب_سجل` | `pbixray.abf.backup_log.BackupLog` | دالة |
| `بيكسري_ابف_باكوب_سجل_باكوب_ملف` | `pbixray.abf.backup_log.BackupFile` | دالة |
| `بيكسري_ابف_باكوب_سجل_باكوب_ملف_فروم_كسمل` | `pbixray.abf.backup_log.BackupFile.from_xml` | دالة |
| `بيكسري_ابف_باكوب_سجل_ملف_جمّع` | `pbixray.abf.backup_log.FileGroup` | دالة |
| `بيكسري_ابف_باكوب_سجل_ملف_جمّع_فروم_كسمل` | `pbixray.abf.backup_log.FileGroup.from_xml` | دالة |
| `بيكسري_ابف_باكوب_سجل_هيدير_باكوب_سجل_هيدير` | `pbixray.abf.backup_log_header.BackupLogHeader` | دالة |
| `بيكسري_ابف_باكوب_سجل_هيدير_باكوب_سجل_هيدير_فروم_كسمل_نص` | `pbixray.abf.backup_log_header.BackupLogHeader.from_xml_string` | دالة |
| `بيكسري_ابف_بيانات_موديل_بيانات_موديل` | `pbixray.abf.data_model.DataModel` | دالة |
| `بيكسري_ابف_بيانات_موديل_بيانات_موديل_أغلق` | `pbixray.abf.data_model.DataModel.close` | دالة |
| `بيكسري_ابف_بيانات_موديل_كونتينير` | `pbixray.abf.data_model.Container` | دالة |
| `بيكسري_ابف_فيرتوال_ديريكتوري_فيرتوال_ديريكتوري` | `pbixray.abf.virtual_directory.VirtualDirectory` | دالة |
| `بيكسري_ابف_فيرتوال_ديريكتوري_فيرتوال_ديريكتوري_باكوب_ملف` | `pbixray.abf.virtual_directory.VirtualDirectoryBackupFile` | دالة |
| `بيكسري_ابف_فيرتوال_ديريكتوري_فيرتوال_ديريكتوري_فروم_كسمل_نص` | `pbixray.abf.virtual_directory.VirtualDirectory.from_xml_string` | دالة |
| `بيكسري_ابف_مابيد_بوفير_مابيد_بوفير` | `pbixray.abf.mapped_buffer.MappedBuffer` | دالة |
| `بيكسري_ابف_مابيد_بوفير_مابيد_بوفير_أغلق` | `pbixray.abf.mapped_buffer.MappedBuffer.close` | دالة |
| `بيكسري_ابف_مابيد_بوفير_مابيد_ملف_نافذة` | `pbixray.abf.mapped_buffer.MappedFileWindow` | دالة |
| `بيكسري_ابف_مابيد_بوفير_مابيد_ملف_نافذة_أغلق` | `pbixray.abf.mapped_buffer.MappedFileWindow.close` | دالة |
| `بيكسري_ابف_مابيد_بوفير_مابيد_ملف_نافذة_ابحث` | `pbixray.abf.mapped_buffer.MappedFileWindow.seek` | دالة |
| `بيكسري_ابف_مابيد_بوفير_مابيد_ملف_نافذة_اقرأ` | `pbixray.abf.mapped_buffer.MappedFileWindow.read` | دالة |
| `بيكسري_ابف_مابيد_بوفير_مابيد_ملف_نافذة_تيل` | `pbixray.abf.mapped_buffer.MappedFileWindow.tell` | دالة |
| `بيكسري_فيرتيباق_ديكودير_فيرتي_باق_ديكودير` | `pbixray.vertipaq_decoder.VertiPaqDecoder` | دالة |
| `بيكسري_فيرتيباق_ديكودير_فيرتي_باق_ديكودير_تكرار_تابل` | `pbixray.vertipaq_decoder.VertiPaqDecoder.iter_table` | دالة |
| `بيكسري_فيرتيباق_ديكودير_فيرتي_باق_ديكودير_جلب_تابل` | `pbixray.vertipaq_decoder.VertiPaqDecoder.get_table` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_بوشيد_بيانات_ساورك` | `pbixray.xldm.data_source.PushedDataSource` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_بيانات_ساورك` | `pbixray.xldm.data_source.DataSource` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_بيانات_ساورك_بيرميسيون` | `pbixray.xldm.data_source.DataSourcePermission` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_بيانات_ساورك_ديفينيتيون` | `pbixray.xldm.data_source.DataSourceDefinition` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_ريلاتيونال_بيانات_ساورك` | `pbixray.xldm.data_source.RelationalDataSource` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_عرض_بيانات_ساورك_عرض` | `pbixray.xldm.data_source_view.DataSourceView` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_عرض_بيانات_ساورك_عرض_ديفينيتيون` | `pbixray.xldm.data_source_view.DataSourceViewDefinition` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_عرض_كسمل_حمّل` | `pbixray.xldm.DataSourceViewXmlLoad` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_عرض_كسمل_حمّل_فروم_كسمل_نص` | `pbixray.xldm.DataSourceViewXmlLoad.from_xml_string` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_كسمل_حمّل` | `pbixray.xldm.DataSourceXmlLoad` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_كسمل_حمّل_فروم_كسمل_نص` | `pbixray.xldm.DataSourceXmlLoad.from_xml_string` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_ولاب_بيانات_ساورك` | `pbixray.xldm.data_source.OlapDataSource` | دالة |
| `بيكسري_كسلدم_بيانات_ساورك_يمبيرسوناتيون_معلومات` | `pbixray.xldm.data_source.ImpersonationInfo` | دالة |
| `بيكسري_كسلدم_داتاباس_بيانات_ساورك_يمبيرسوناتيون_معلومات` | `pbixray.xldm.database.DataSourceImpersonationInfo` | دالة |
| `بيكسري_كسلدم_داتاباس_داتاباس` | `pbixray.xldm.database.Database` | دالة |
| `بيكسري_كسلدم_داتاباس_داتاباس_كسمل_حمّل` | `pbixray.xldm.database.DatabaseXmlLoad` | دالة |
| `بيكسري_كسلدم_داتاباس_وبجيكت_ديفينيتيون` | `pbixray.xldm.database.ObjectDefinition` | دالة |
| `بيكسري_كسلدم_ديمينسيون_اتريبوت_ريلاتيونشيب` | `pbixray.xldm.dimension.AttributeRelationship` | دالة |
| `بيكسري_كسلدم_ديمينسيون_اسم_كولومن` | `pbixray.xldm.dimension.NameColumn` | دالة |
| `بيكسري_كسلدم_ديمينسيون_بروكتيف_كاتشينج` | `pbixray.xldm.dimension.ProactiveCaching` | دالة |
| `بيكسري_كسلدم_ديمينسيون_خطأ_كونفيجوراتيون` | `pbixray.xldm.dimension.ErrorConfiguration` | دالة |
| `بيكسري_كسلدم_ديمينسيون_ديمينسيون` | `pbixray.xldm.dimension.Dimension` | دالة |
| `بيكسري_كسلدم_ديمينسيون_ديمينسيون_اتريبوت` | `pbixray.xldm.dimension.DimensionAttribute` | دالة |
| `بيكسري_كسلدم_ديمينسيون_ديمينسيون_كسمل_حمّل` | `pbixray.xldm.dimension.DimensionXmlLoad` | دالة |
| `بيكسري_كسلدم_ديمينسيون_ريلاتيونشيب` | `pbixray.xldm.dimension.Relationship` | دالة |
| `بيكسري_كسلدم_ديمينسيون_ريلاتيونشيب_اتريبوت` | `pbixray.xldm.dimension.RelationshipAttribute` | دالة |
| `بيكسري_كسلدم_ديمينسيون_ريلاتيونشيب_نهاية` | `pbixray.xldm.dimension.RelationshipEnd` | دالة |
| `بيكسري_كسلدم_ديمينسيون_مفتاح_كولومن` | `pbixray.xldm.dimension.KeyColumn` | دالة |
| `بيكسري_كسلدم_قسّم_بروكتيف_كاتشينج` | `pbixray.xldm.partition.ProactiveCaching` | دالة |
| `بيكسري_كسلدم_قسّم_خطأ_كونفيجوراتيون` | `pbixray.xldm.partition.ErrorConfiguration` | دالة |
| `بيكسري_كسلدم_قسّم_قسّم` | `pbixray.xldm.partition.Partition` | دالة |
| `بيكسري_كسلدم_قسّم_قسّم_كسمل_حمّل` | `pbixray.xldm.partition.PartitionXmlLoad` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XMRE_نو_قسّم_كومبريسيون_معلومات_بروبيرتيس` | `pbixray.xldm.xmobject.XMRENoSplitCompressionInfoProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XMRLE_كومبريسيون_معلومات_بروبيرتيس` | `pbixray.xldm.xmobject.XMRLECompressionInfoProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_تابل_إحصاءات_بروبيرتيس` | `pbixray.xldm.xmobject.XMTableStatsProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_راو_كولومن_بروبيرتيس` | `pbixray.xldm.xmobject.XMRawColumnProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_راو_كولومن_قسّم_بيانات_وبجيكت_بروبيرتيس` | `pbixray.xldm.xmobject.XMRawColumnPartitionDataObjectProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_ريلاتيونشيب_بروبيرتيس` | `pbixray.xldm.xmobject.XMRelationshipProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_ريلاتيونشيب_فهرس_دينس_DI_دس_بروبيرتيس` | `pbixray.xldm.xmobject.XMRelationshipIndexDenseDIDsProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_ريلاتيونشيب_فهرس_سبارس_DI_دس_بروبيرتيس` | `pbixray.xldm.xmobject.XMRelationshipIndexSparseDIDsProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_سيجمينت_1_طبّق_بروبيرتيس` | `pbixray.xldm.xmobject.XMSegment1MapProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_سيجمينت_طبّق_بروبيرتيس` | `pbixray.xldm.xmobject.XMSegmentMapProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_سيمبل_تابل_بروبيرتيس` | `pbixray.xldm.xmobject.XMSimpleTableProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_قسّم_بروبيرتيس` | `pbixray.xldm.xmobject.XMPartitionProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_قيمة_ديكتيوناري_بروبيرتيس` | `pbixray.xldm.xmobject.XMValueDictionaryProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_كولومن_إحصاءات_بروبيرتيس` | `pbixray.xldm.xmobject.XMColumnStatsProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_كولومن_سيجمينت_إحصاءات_بروبيرتيس` | `pbixray.xldm.xmobject.XMColumnSegmentStatsProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_كولومن_سيجمينت_بروبيرتيس` | `pbixray.xldm.xmobject.XMColumnSegmentProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_مولتي_جزء_سيجمينت_طبّق_بروبيرتيس` | `pbixray.xldm.xmobject.XMMultiPartSegmentMapProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_هاش_ديكتيوناري_بروبيرتيس` | `pbixray.xldm.xmobject.XMHashDictionaryProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_هاش_ديكتيوناري_لونج_بروبيرتيس` | `pbixray.xldm.xmobject.XMHashDictionaryLongProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_هاش_ديكتيوناري_نص_بروبيرتيس` | `pbixray.xldm.xmobject.XMHashDictionaryStringProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_هيرارتشي_بروبيرتيس` | `pbixray.xldm.xmobject.XMHierarchyProperties` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت` | `pbixray.xldm.xmobject.XMObject` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_بيانات_وبجيكت` | `pbixray.xldm.xmobject.XMObjectDataObject` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_دوكومينت` | `pbixray.xldm.xmobject.XMObjectDocument` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_دوكومينت_فروم_كسمل_نص` | `pbixray.xldm.xmobject.XMObjectDocument.from_xml_string` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_دوكومينت_فروم_ملف` | `pbixray.xldm.xmobject.XMObjectDocument.from_file` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_كلاس_اسم` | `pbixray.xldm.xmobject.XMObjectClassName` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_كوليكتيون` | `pbixray.xldm.xmobject.XMObjectCollection` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_ميمبير` | `pbixray.xldm.xmobject.XMObjectMember` | دالة |
| `بيكسري_كسلدم_كسموبجيكت_XM_وسير_هيرارتشي_بروبيرتيس` | `pbixray.xldm.xmobject.XMUserHierarchyProperties` | دالة |
| `بيكسري_كسلدم_كوب_اتريبوت` | `pbixray.xldm.cube.Attribute` | دالة |
| `بيكسري_كسلدم_كوب_بروكتيف_كاتشينج` | `pbixray.xldm.cube.ProactiveCaching` | دالة |
| `بيكسري_كسلدم_كوب_بروكتيف_كاتشينج_ساورك` | `pbixray.xldm.cube.ProactiveCachingSource` | دالة |
| `بيكسري_كسلدم_كوب_ديمينسيون` | `pbixray.xldm.cube.Dimension` | دالة |
| `بيكسري_كسلدم_كوب_كوب` | `pbixray.xldm.cube.Cube` | دالة |
| `بيكسري_كسلدم_كوب_كوب_كسمل_حمّل` | `pbixray.xldm.cube.CubXmlLoad` | دالة |
| `بيكسري_كسلدم_كوب_وبجيكت_ديفينيتيون` | `pbixray.xldm.cube.ObjectDefinition` | دالة |
| `بيكسري_كسلدم_كومون_انوتاتيون` | `pbixray.xldm.common.Annotation` | دالة |
| `بيكسري_كسلدم_كومون_بارس_صحيح_ور_افتراضي` | `pbixray.xldm.common.parse_int_or_default` | دالة |
| `بيكسري_كسلدم_كومون_بارس_منطقي_فروم_نص` | `pbixray.xldm.common.parse_bool_from_text` | دالة |
| `بيكسري_كسلدم_كومون_بروسيسابل_وبجيكت` | `pbixray.xldm.common.ProcessableObject` | دالة |
| `بيكسري_كسلدم_كومون_جد_نص_ويث_ناميسباك` | `pbixray.xldm.common.find_text_with_namespace` | دالة |
| `بيكسري_كسلدم_كومون_ساورك` | `pbixray.xldm.common.Source` | دالة |
| `بيكسري_كسلدم_كومون_كسمل_حمّل_ميكسين` | `pbixray.xldm.common.XmlLoadMixin` | دالة |
| `بيكسري_كسلدم_كومون_كسمل_حمّل_ميكسين_فروم_كسمل_ملف` | `pbixray.xldm.common.XmlLoadMixin.from_xml_file` | دالة |
| `بيكسري_كسلدم_كومون_كسمل_حمّل_ميكسين_فروم_كسمل_نص` | `pbixray.xldm.common.XmlLoadMixin.from_xml_string` | دالة |
| `بيكسري_كسلدم_كومون_ماجور_وبجيكت` | `pbixray.xldm.common.MajorObject` | دالة |
| `بيكسري_كسلدم_مدكس_سكريبت_بارينت_وبجيكت` | `pbixray.xldm.mdx_script.ParentObject` | دالة |
| `بيكسري_كسلدم_مدكس_سكريبت_كالكولاتيون_بروبيرتي` | `pbixray.xldm.mdx_script.CalculationProperty` | دالة |
| `بيكسري_كسلدم_مدكس_سكريبت_كوماند` | `pbixray.xldm.mdx_script.Command` | دالة |
| `بيكسري_كسلدم_مدكس_سكريبت_مدكس_سكريبت` | `pbixray.xldm.mdx_script.MdxScript` | دالة |
| `بيكسري_كسلدم_مدكس_سكريبت_مدكس_سكريبت_كسمل_حمّل` | `pbixray.xldm.mdx_script.MdxScriptXmlLoad` | دالة |
| `بيكسري_كسلدم_مدكس_سكريبت_وبجيكت_ديفينيتيون` | `pbixray.xldm.mdx_script.ObjectDefinition` | دالة |
| `بيكسري_كسلدم_ميسور_جمّع_بروكتيف_كاتشينج` | `pbixray.xldm.measure_group.ProactiveCaching` | دالة |
| `بيكسري_كسلدم_ميسور_جمّع_خطأ_كونفيجوراتيون` | `pbixray.xldm.measure_group.ErrorConfiguration` | دالة |
| `بيكسري_كسلدم_ميسور_جمّع_مفتاح_كولومن` | `pbixray.xldm.measure_group.KeyColumn` | دالة |
| `بيكسري_كسلدم_ميسور_جمّع_ميسور` | `pbixray.xldm.measure_group.Measure` | دالة |
| `بيكسري_كسلدم_ميسور_جمّع_ميسور_جمّع` | `pbixray.xldm.measure_group.MeasureGroup` | دالة |
| `بيكسري_كسلدم_ميسور_جمّع_ميسور_جمّع_اتريبوت` | `pbixray.xldm.measure_group.MeasureGroupAttribute` | دالة |
| `بيكسري_كسلدم_ميسور_جمّع_ميسور_جمّع_ديمينسيون` | `pbixray.xldm.measure_group.MeasureGroupDimension` | دالة |
| `بيكسري_كسلدم_ميسور_جمّع_ميسور_جمّع_كسمل_حمّل` | `pbixray.xldm.measure_group.MeasureGroupXmlLoad` | دالة |
| `بيكسري_كسلدم_ميسور_جمّع_ميسور_ساورك` | `pbixray.xldm.measure_group.MeasureSource` | دالة |
| `بيكسري_كسلدم_ناميسباسيس_إنشاء_ديفينيتيون_لودير` | `pbixray.xldm.namespaces.create_definition_loader` | دالة |
| `بيكسري_كسلدم_ناميسباسيس_بارس_ستوراج_نمط_ويث_ناميسباك` | `pbixray.xldm.namespaces.parse_storage_mode_with_namespace` | دالة |
| `بيكسري_كسلدم_ناميسباسيس_بارينت_وبجيكت` | `pbixray.xldm.namespaces.ParentObject` | دالة |
| `بيكسري_كسلدم_ناميسباسيس_جلب_ناميسباسيد_يليمينت_نص` | `pbixray.xldm.namespaces.get_namespaced_element_text` | دالة |
| `بيكسري_كسلدم_ناميسباسيس_كسمل_ديفينيتيون_أساس` | `pbixray.xldm.namespaces.XmlDefinitionBase` | دالة |
| `بيكسري_كسلدم_ناميسباسيس_كسمل_ديفينيتيون_أساس_فروم_كسمل_ملف` | `pbixray.xldm.namespaces.XmlDefinitionBase.from_xml_file` | دالة |
| `بيكسري_كسلدم_ناميسباسيس_كسمل_ديفينيتيون_أساس_فروم_كسمل_نص` | `pbixray.xldm.namespaces.XmlDefinitionBase.from_xml_string` | دالة |
| `بيكسري_كسلدم_ناميسباسيس_وبجيكت_ديفينيتيون_أساس` | `pbixray.xldm.namespaces.ObjectDefinitionBase` | دالة |
| `بيكسري_كور_PBIX_ري` | `pbixray.core.PBIXRay` | دالة |
| `بيكسري_كور_PBIX_ري_أغلق` | `pbixray.core.PBIXRay.close` | دالة |
| `بيكسري_كور_PBIX_ري_تكرار_تابل` | `pbixray.core.PBIXRay.iter_table` | دالة |
| `بيكسري_كور_PBIX_ري_جلب_تابل` | `pbixray.core.PBIXRay.get_table` | دالة |
| `بيكسري_كولومن_بيانات_ديكتيوناري_كولومن_بيانات_ديكتيوناري` | `pbixray.column_data.dictionary.ColumnDataDictionary` | دالة |
| `بيكسري_كولومن_بيانات_هيدكس_كولومن_بيانات_هيدكس` | `pbixray.column_data.hidx.ColumnDataHidx` | دالة |
| `بيكسري_كولومن_بيانات_يدف_كولومن_بيانات_يدف` | `pbixray.column_data.idf.ColumnDataIdf` | دالة |
| `بيكسري_كولومن_بيانات_يدفميتا_يدفميتا_بارسير` | `pbixray.column_data.idfmeta.IdfmetaParser` | دالة |
| `بيكسري_كونيكتيونس_بارس_كونيكتيونس` | `pbixray.connections.parse_connections` | دالة |
| `بيكسري_لودير_بيانات_موديل_لودير` | `pbixray.loader.DataModelLoader` | دالة |
| `بيكسري_ماشوب_بارس_بيانات_ماشوب` | `pbixray.mashup.parse_data_mashup` | دالة |
| `بيكسري_ماشوب_بيانات_ماشوب` | `pbixray.mashup.DataMashup` | دالة |
| `بيكسري_ماشوب_سيكتيون_دوكومينت_M_كويري` | `pbixray.mashup.section_document.MQuery` | دالة |
| `بيكسري_ماشوب_سيكتيون_دوكومينت_بارس_سيكتيون_دوكومينت` | `pbixray.mashup.section_document.parse_section_document` | دالة |
| `بيكسري_ماشوب_قديف_ديكود` | `pbixray.mashup.qdeff.decode` | دالة |
| `بيكسري_ميتا_أساس_ميتاداتا_ساورك` | `pbixray.meta.base.MetadataSource` | دالة |
| `بيكسري_ميتا_سقليت_ساورك_سقليت_ميتاداتا_ساورك` | `pbixray.meta.sqlite_source.SqliteMetadataSource` | دالة |
| `بيكسري_ميتا_سقليت_ساورك_سقليت_ميتاداتا_ساورك_أغلق` | `pbixray.meta.sqlite_source.SqliteMetadataSource.close` | دالة |
| `بيكسري_ميتا_سقليت_ساورك_سقليت_ميتاداتا_ساورك_جلب_سيجمينت_ميتا` | `pbixray.meta.sqlite_source.SqliteMetadataSource.get_segment_meta` | دالة |
| `بيكسري_ميتا_كسمل_ساورك_كسمل_ميتاداتا_ساورك` | `pbixray.meta.xml_source.XmlMetadataSource` | دالة |
| `بيكسري_ميتا_كسمل_ساورك_كسمل_ميتاداتا_ساورك_أغلق` | `pbixray.meta.xml_source.XmlMetadataSource.close` | دالة |
| `بيكسري_ميتا_كسمل_ساورك_كسمل_ميتاداتا_ساورك_جلب_سيجمينت_ميتا` | `pbixray.meta.xml_source.XmlMetadataSource.get_segment_meta` | دالة |
| `بيكسري_ميتا_ميتاداتا_ميتاداتا` | `pbixray.meta.metadata.Metadata` | دالة |
| `بيكسري_وتيلس_جلب_بيانات_شريحة` | `pbixray.utils.get_data_slice` | دالة |
| `بيكسري_وتيلس_كونفيرت_وقت_كولومنس` | `pbixray.utils.convert_time_columns` | دالة |
| `بيكسري_يكسيبتيونس_PBIX_ري_خطأ` | `pbixray.exceptions.PBIXRayError` | دالة |
| `بيكسري_يكسيبتيونس_بيانات_ماشوب_خطأ` | `pbixray.exceptions.DataMashupError` | دالة |
| `بيكسري_يكسيبتيونس_ليف_كونيكتيون_خطأ` | `pbixray.exceptions.LiveConnectionError` | دالة |
| `بيكسري_يكسيبتيونس_نو_يمبيديد_موديل_خطأ` | `pbixray.exceptions.NoEmbeddedModelError` | دالة |
| `بيكسري_فيرتيباق_ديكودير_XM_DATA_ID_NULL` | `pbixray.vertipaq_decoder.XM_DATA_ID_NULL` | ثابت |
| `بيكسري_فيرتيباق_ديكودير_XM_FIRST_DATA_ID` | `pbixray.vertipaq_decoder.XM_FIRST_DATA_ID` | ثابت |
| `بيكسري_لودير_بيانات_موديل_لودير_MULTI_ثريد_سيجناتور` | `pbixray.loader.DataModelLoader.MULTI_THREAD_SIGNATURE` | ثابت |
| `بيكسري_لودير_بيانات_موديل_لودير_تدفق_ستوراج_سيجناتور` | `pbixray.loader.DataModelLoader.STREAM_STORAGE_SIGNATURE` | ثابت |
| `بيكسري_لودير_بيانات_موديل_لودير_سينجل_ثريد_سيجناتور` | `pbixray.loader.DataModelLoader.SINGLE_THREAD_SIGNATURE` | ثابت |
