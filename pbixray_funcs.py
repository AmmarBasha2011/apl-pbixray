"""مولّد تلقائياً — مكتبة pbixray لـ APL.

مكتبة pbixray للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pbixray، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PBIXRAY_FUNCS = {
    "بيكسري_ابف_بارسير_ابف_بارسير": "pbixray.abf.parser.AbfParser",
    "بيكسري_ابف_باكوب_سجل_باكوب_سجل": "pbixray.abf.backup_log.BackupLog",
    "بيكسري_ابف_باكوب_سجل_باكوب_ملف": "pbixray.abf.backup_log.BackupFile",
    "بيكسري_ابف_باكوب_سجل_باكوب_ملف_فروم_كسمل": "pbixray.abf.backup_log.BackupFile.from_xml",
    "بيكسري_ابف_باكوب_سجل_ملف_جمّع": "pbixray.abf.backup_log.FileGroup",
    "بيكسري_ابف_باكوب_سجل_ملف_جمّع_فروم_كسمل": "pbixray.abf.backup_log.FileGroup.from_xml",
    "بيكسري_ابف_باكوب_سجل_هيدير_باكوب_سجل_هيدير": "pbixray.abf.backup_log_header.BackupLogHeader",
    "بيكسري_ابف_باكوب_سجل_هيدير_باكوب_سجل_هيدير_فروم_كسمل_نص": "pbixray.abf.backup_log_header.BackupLogHeader.from_xml_string",
    "بيكسري_ابف_بيانات_موديل_بيانات_موديل": "pbixray.abf.data_model.DataModel",
    "بيكسري_ابف_بيانات_موديل_بيانات_موديل_أغلق": "pbixray.abf.data_model.DataModel.close",
    "بيكسري_ابف_بيانات_موديل_كونتينير": "pbixray.abf.data_model.Container",
    "بيكسري_ابف_فيرتوال_ديريكتوري_فيرتوال_ديريكتوري": "pbixray.abf.virtual_directory.VirtualDirectory",
    "بيكسري_ابف_فيرتوال_ديريكتوري_فيرتوال_ديريكتوري_باكوب_ملف": "pbixray.abf.virtual_directory.VirtualDirectoryBackupFile",
    "بيكسري_ابف_فيرتوال_ديريكتوري_فيرتوال_ديريكتوري_فروم_كسمل_نص": "pbixray.abf.virtual_directory.VirtualDirectory.from_xml_string",
    "بيكسري_ابف_مابيد_بوفير_مابيد_بوفير": "pbixray.abf.mapped_buffer.MappedBuffer",
    "بيكسري_ابف_مابيد_بوفير_مابيد_بوفير_أغلق": "pbixray.abf.mapped_buffer.MappedBuffer.close",
    "بيكسري_ابف_مابيد_بوفير_مابيد_ملف_نافذة": "pbixray.abf.mapped_buffer.MappedFileWindow",
    "بيكسري_ابف_مابيد_بوفير_مابيد_ملف_نافذة_أغلق": "pbixray.abf.mapped_buffer.MappedFileWindow.close",
    "بيكسري_ابف_مابيد_بوفير_مابيد_ملف_نافذة_ابحث": "pbixray.abf.mapped_buffer.MappedFileWindow.seek",
    "بيكسري_ابف_مابيد_بوفير_مابيد_ملف_نافذة_اقرأ": "pbixray.abf.mapped_buffer.MappedFileWindow.read",
    "بيكسري_ابف_مابيد_بوفير_مابيد_ملف_نافذة_تيل": "pbixray.abf.mapped_buffer.MappedFileWindow.tell",
    "بيكسري_فيرتيباق_ديكودير_فيرتي_باق_ديكودير": "pbixray.vertipaq_decoder.VertiPaqDecoder",
    "بيكسري_فيرتيباق_ديكودير_فيرتي_باق_ديكودير_تكرار_تابل": "pbixray.vertipaq_decoder.VertiPaqDecoder.iter_table",
    "بيكسري_فيرتيباق_ديكودير_فيرتي_باق_ديكودير_جلب_تابل": "pbixray.vertipaq_decoder.VertiPaqDecoder.get_table",
    "بيكسري_كسلدم_بيانات_ساورك_بوشيد_بيانات_ساورك": "pbixray.xldm.data_source.PushedDataSource",
    "بيكسري_كسلدم_بيانات_ساورك_بيانات_ساورك": "pbixray.xldm.data_source.DataSource",
    "بيكسري_كسلدم_بيانات_ساورك_بيانات_ساورك_بيرميسيون": "pbixray.xldm.data_source.DataSourcePermission",
    "بيكسري_كسلدم_بيانات_ساورك_بيانات_ساورك_ديفينيتيون": "pbixray.xldm.data_source.DataSourceDefinition",
    "بيكسري_كسلدم_بيانات_ساورك_ريلاتيونال_بيانات_ساورك": "pbixray.xldm.data_source.RelationalDataSource",
    "بيكسري_كسلدم_بيانات_ساورك_عرض_بيانات_ساورك_عرض": "pbixray.xldm.data_source_view.DataSourceView",
    "بيكسري_كسلدم_بيانات_ساورك_عرض_بيانات_ساورك_عرض_ديفينيتيون": "pbixray.xldm.data_source_view.DataSourceViewDefinition",
    "بيكسري_كسلدم_بيانات_ساورك_عرض_كسمل_حمّل": "pbixray.xldm.DataSourceViewXmlLoad",
    "بيكسري_كسلدم_بيانات_ساورك_عرض_كسمل_حمّل_فروم_كسمل_نص": "pbixray.xldm.DataSourceViewXmlLoad.from_xml_string",
    "بيكسري_كسلدم_بيانات_ساورك_كسمل_حمّل": "pbixray.xldm.DataSourceXmlLoad",
    "بيكسري_كسلدم_بيانات_ساورك_كسمل_حمّل_فروم_كسمل_نص": "pbixray.xldm.DataSourceXmlLoad.from_xml_string",
    "بيكسري_كسلدم_بيانات_ساورك_ولاب_بيانات_ساورك": "pbixray.xldm.data_source.OlapDataSource",
    "بيكسري_كسلدم_بيانات_ساورك_يمبيرسوناتيون_معلومات": "pbixray.xldm.data_source.ImpersonationInfo",
    "بيكسري_كسلدم_داتاباس_بيانات_ساورك_يمبيرسوناتيون_معلومات": "pbixray.xldm.database.DataSourceImpersonationInfo",
    "بيكسري_كسلدم_داتاباس_داتاباس": "pbixray.xldm.database.Database",
    "بيكسري_كسلدم_داتاباس_داتاباس_كسمل_حمّل": "pbixray.xldm.database.DatabaseXmlLoad",
    "بيكسري_كسلدم_داتاباس_وبجيكت_ديفينيتيون": "pbixray.xldm.database.ObjectDefinition",
    "بيكسري_كسلدم_ديمينسيون_اتريبوت_ريلاتيونشيب": "pbixray.xldm.dimension.AttributeRelationship",
    "بيكسري_كسلدم_ديمينسيون_اسم_كولومن": "pbixray.xldm.dimension.NameColumn",
    "بيكسري_كسلدم_ديمينسيون_بروكتيف_كاتشينج": "pbixray.xldm.dimension.ProactiveCaching",
    "بيكسري_كسلدم_ديمينسيون_خطأ_كونفيجوراتيون": "pbixray.xldm.dimension.ErrorConfiguration",
    "بيكسري_كسلدم_ديمينسيون_ديمينسيون": "pbixray.xldm.dimension.Dimension",
    "بيكسري_كسلدم_ديمينسيون_ديمينسيون_اتريبوت": "pbixray.xldm.dimension.DimensionAttribute",
    "بيكسري_كسلدم_ديمينسيون_ديمينسيون_كسمل_حمّل": "pbixray.xldm.dimension.DimensionXmlLoad",
    "بيكسري_كسلدم_ديمينسيون_ريلاتيونشيب": "pbixray.xldm.dimension.Relationship",
    "بيكسري_كسلدم_ديمينسيون_ريلاتيونشيب_اتريبوت": "pbixray.xldm.dimension.RelationshipAttribute",
    "بيكسري_كسلدم_ديمينسيون_ريلاتيونشيب_نهاية": "pbixray.xldm.dimension.RelationshipEnd",
    "بيكسري_كسلدم_ديمينسيون_مفتاح_كولومن": "pbixray.xldm.dimension.KeyColumn",
    "بيكسري_كسلدم_قسّم_بروكتيف_كاتشينج": "pbixray.xldm.partition.ProactiveCaching",
    "بيكسري_كسلدم_قسّم_خطأ_كونفيجوراتيون": "pbixray.xldm.partition.ErrorConfiguration",
    "بيكسري_كسلدم_قسّم_قسّم": "pbixray.xldm.partition.Partition",
    "بيكسري_كسلدم_قسّم_قسّم_كسمل_حمّل": "pbixray.xldm.partition.PartitionXmlLoad",
    "بيكسري_كسلدم_كسموبجيكت_XMRE_نو_قسّم_كومبريسيون_معلومات_بروبيرتيس": "pbixray.xldm.xmobject.XMRENoSplitCompressionInfoProperties",
    "بيكسري_كسلدم_كسموبجيكت_XMRLE_كومبريسيون_معلومات_بروبيرتيس": "pbixray.xldm.xmobject.XMRLECompressionInfoProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_تابل_إحصاءات_بروبيرتيس": "pbixray.xldm.xmobject.XMTableStatsProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_راو_كولومن_بروبيرتيس": "pbixray.xldm.xmobject.XMRawColumnProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_راو_كولومن_قسّم_بيانات_وبجيكت_بروبيرتيس": "pbixray.xldm.xmobject.XMRawColumnPartitionDataObjectProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_ريلاتيونشيب_بروبيرتيس": "pbixray.xldm.xmobject.XMRelationshipProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_ريلاتيونشيب_فهرس_دينس_DI_دس_بروبيرتيس": "pbixray.xldm.xmobject.XMRelationshipIndexDenseDIDsProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_ريلاتيونشيب_فهرس_سبارس_DI_دس_بروبيرتيس": "pbixray.xldm.xmobject.XMRelationshipIndexSparseDIDsProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_سيجمينت_1_طبّق_بروبيرتيس": "pbixray.xldm.xmobject.XMSegment1MapProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_سيجمينت_طبّق_بروبيرتيس": "pbixray.xldm.xmobject.XMSegmentMapProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_سيمبل_تابل_بروبيرتيس": "pbixray.xldm.xmobject.XMSimpleTableProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_قسّم_بروبيرتيس": "pbixray.xldm.xmobject.XMPartitionProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_قيمة_ديكتيوناري_بروبيرتيس": "pbixray.xldm.xmobject.XMValueDictionaryProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_كولومن_إحصاءات_بروبيرتيس": "pbixray.xldm.xmobject.XMColumnStatsProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_كولومن_سيجمينت_إحصاءات_بروبيرتيس": "pbixray.xldm.xmobject.XMColumnSegmentStatsProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_كولومن_سيجمينت_بروبيرتيس": "pbixray.xldm.xmobject.XMColumnSegmentProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_مولتي_جزء_سيجمينت_طبّق_بروبيرتيس": "pbixray.xldm.xmobject.XMMultiPartSegmentMapProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_هاش_ديكتيوناري_بروبيرتيس": "pbixray.xldm.xmobject.XMHashDictionaryProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_هاش_ديكتيوناري_لونج_بروبيرتيس": "pbixray.xldm.xmobject.XMHashDictionaryLongProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_هاش_ديكتيوناري_نص_بروبيرتيس": "pbixray.xldm.xmobject.XMHashDictionaryStringProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_هيرارتشي_بروبيرتيس": "pbixray.xldm.xmobject.XMHierarchyProperties",
    "بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت": "pbixray.xldm.xmobject.XMObject",
    "بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_بيانات_وبجيكت": "pbixray.xldm.xmobject.XMObjectDataObject",
    "بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_دوكومينت": "pbixray.xldm.xmobject.XMObjectDocument",
    "بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_دوكومينت_فروم_كسمل_نص": "pbixray.xldm.xmobject.XMObjectDocument.from_xml_string",
    "بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_دوكومينت_فروم_ملف": "pbixray.xldm.xmobject.XMObjectDocument.from_file",
    "بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_كلاس_اسم": "pbixray.xldm.xmobject.XMObjectClassName",
    "بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_كوليكتيون": "pbixray.xldm.xmobject.XMObjectCollection",
    "بيكسري_كسلدم_كسموبجيكت_XM_وبجيكت_ميمبير": "pbixray.xldm.xmobject.XMObjectMember",
    "بيكسري_كسلدم_كسموبجيكت_XM_وسير_هيرارتشي_بروبيرتيس": "pbixray.xldm.xmobject.XMUserHierarchyProperties",
    "بيكسري_كسلدم_كوب_اتريبوت": "pbixray.xldm.cube.Attribute",
    "بيكسري_كسلدم_كوب_بروكتيف_كاتشينج": "pbixray.xldm.cube.ProactiveCaching",
    "بيكسري_كسلدم_كوب_بروكتيف_كاتشينج_ساورك": "pbixray.xldm.cube.ProactiveCachingSource",
    "بيكسري_كسلدم_كوب_ديمينسيون": "pbixray.xldm.cube.Dimension",
    "بيكسري_كسلدم_كوب_كوب": "pbixray.xldm.cube.Cube",
    "بيكسري_كسلدم_كوب_كوب_كسمل_حمّل": "pbixray.xldm.cube.CubXmlLoad",
    "بيكسري_كسلدم_كوب_وبجيكت_ديفينيتيون": "pbixray.xldm.cube.ObjectDefinition",
    "بيكسري_كسلدم_كومون_انوتاتيون": "pbixray.xldm.common.Annotation",
    "بيكسري_كسلدم_كومون_بارس_صحيح_ور_افتراضي": "pbixray.xldm.common.parse_int_or_default",
    "بيكسري_كسلدم_كومون_بارس_منطقي_فروم_نص": "pbixray.xldm.common.parse_bool_from_text",
    "بيكسري_كسلدم_كومون_بروسيسابل_وبجيكت": "pbixray.xldm.common.ProcessableObject",
    "بيكسري_كسلدم_كومون_جد_نص_ويث_ناميسباك": "pbixray.xldm.common.find_text_with_namespace",
    "بيكسري_كسلدم_كومون_ساورك": "pbixray.xldm.common.Source",
    "بيكسري_كسلدم_كومون_كسمل_حمّل_ميكسين": "pbixray.xldm.common.XmlLoadMixin",
    "بيكسري_كسلدم_كومون_كسمل_حمّل_ميكسين_فروم_كسمل_ملف": "pbixray.xldm.common.XmlLoadMixin.from_xml_file",
    "بيكسري_كسلدم_كومون_كسمل_حمّل_ميكسين_فروم_كسمل_نص": "pbixray.xldm.common.XmlLoadMixin.from_xml_string",
    "بيكسري_كسلدم_كومون_ماجور_وبجيكت": "pbixray.xldm.common.MajorObject",
    "بيكسري_كسلدم_مدكس_سكريبت_بارينت_وبجيكت": "pbixray.xldm.mdx_script.ParentObject",
    "بيكسري_كسلدم_مدكس_سكريبت_كالكولاتيون_بروبيرتي": "pbixray.xldm.mdx_script.CalculationProperty",
    "بيكسري_كسلدم_مدكس_سكريبت_كوماند": "pbixray.xldm.mdx_script.Command",
    "بيكسري_كسلدم_مدكس_سكريبت_مدكس_سكريبت": "pbixray.xldm.mdx_script.MdxScript",
    "بيكسري_كسلدم_مدكس_سكريبت_مدكس_سكريبت_كسمل_حمّل": "pbixray.xldm.mdx_script.MdxScriptXmlLoad",
    "بيكسري_كسلدم_مدكس_سكريبت_وبجيكت_ديفينيتيون": "pbixray.xldm.mdx_script.ObjectDefinition",
    "بيكسري_كسلدم_ميسور_جمّع_بروكتيف_كاتشينج": "pbixray.xldm.measure_group.ProactiveCaching",
    "بيكسري_كسلدم_ميسور_جمّع_خطأ_كونفيجوراتيون": "pbixray.xldm.measure_group.ErrorConfiguration",
    "بيكسري_كسلدم_ميسور_جمّع_مفتاح_كولومن": "pbixray.xldm.measure_group.KeyColumn",
    "بيكسري_كسلدم_ميسور_جمّع_ميسور": "pbixray.xldm.measure_group.Measure",
    "بيكسري_كسلدم_ميسور_جمّع_ميسور_جمّع": "pbixray.xldm.measure_group.MeasureGroup",
    "بيكسري_كسلدم_ميسور_جمّع_ميسور_جمّع_اتريبوت": "pbixray.xldm.measure_group.MeasureGroupAttribute",
    "بيكسري_كسلدم_ميسور_جمّع_ميسور_جمّع_ديمينسيون": "pbixray.xldm.measure_group.MeasureGroupDimension",
    "بيكسري_كسلدم_ميسور_جمّع_ميسور_جمّع_كسمل_حمّل": "pbixray.xldm.measure_group.MeasureGroupXmlLoad",
    "بيكسري_كسلدم_ميسور_جمّع_ميسور_ساورك": "pbixray.xldm.measure_group.MeasureSource",
    "بيكسري_كسلدم_ناميسباسيس_إنشاء_ديفينيتيون_لودير": "pbixray.xldm.namespaces.create_definition_loader",
    "بيكسري_كسلدم_ناميسباسيس_بارس_ستوراج_نمط_ويث_ناميسباك": "pbixray.xldm.namespaces.parse_storage_mode_with_namespace",
    "بيكسري_كسلدم_ناميسباسيس_بارينت_وبجيكت": "pbixray.xldm.namespaces.ParentObject",
    "بيكسري_كسلدم_ناميسباسيس_جلب_ناميسباسيد_يليمينت_نص": "pbixray.xldm.namespaces.get_namespaced_element_text",
    "بيكسري_كسلدم_ناميسباسيس_كسمل_ديفينيتيون_أساس": "pbixray.xldm.namespaces.XmlDefinitionBase",
    "بيكسري_كسلدم_ناميسباسيس_كسمل_ديفينيتيون_أساس_فروم_كسمل_ملف": "pbixray.xldm.namespaces.XmlDefinitionBase.from_xml_file",
    "بيكسري_كسلدم_ناميسباسيس_كسمل_ديفينيتيون_أساس_فروم_كسمل_نص": "pbixray.xldm.namespaces.XmlDefinitionBase.from_xml_string",
    "بيكسري_كسلدم_ناميسباسيس_وبجيكت_ديفينيتيون_أساس": "pbixray.xldm.namespaces.ObjectDefinitionBase",
    "بيكسري_كور_PBIX_ري": "pbixray.core.PBIXRay",
    "بيكسري_كور_PBIX_ري_أغلق": "pbixray.core.PBIXRay.close",
    "بيكسري_كور_PBIX_ري_تكرار_تابل": "pbixray.core.PBIXRay.iter_table",
    "بيكسري_كور_PBIX_ري_جلب_تابل": "pbixray.core.PBIXRay.get_table",
    "بيكسري_كولومن_بيانات_ديكتيوناري_كولومن_بيانات_ديكتيوناري": "pbixray.column_data.dictionary.ColumnDataDictionary",
    "بيكسري_كولومن_بيانات_هيدكس_كولومن_بيانات_هيدكس": "pbixray.column_data.hidx.ColumnDataHidx",
    "بيكسري_كولومن_بيانات_يدف_كولومن_بيانات_يدف": "pbixray.column_data.idf.ColumnDataIdf",
    "بيكسري_كولومن_بيانات_يدفميتا_يدفميتا_بارسير": "pbixray.column_data.idfmeta.IdfmetaParser",
    "بيكسري_كونيكتيونس_بارس_كونيكتيونس": "pbixray.connections.parse_connections",
    "بيكسري_لودير_بيانات_موديل_لودير": "pbixray.loader.DataModelLoader",
    "بيكسري_ماشوب_بارس_بيانات_ماشوب": "pbixray.mashup.parse_data_mashup",
    "بيكسري_ماشوب_بيانات_ماشوب": "pbixray.mashup.DataMashup",
    "بيكسري_ماشوب_سيكتيون_دوكومينت_M_كويري": "pbixray.mashup.section_document.MQuery",
    "بيكسري_ماشوب_سيكتيون_دوكومينت_بارس_سيكتيون_دوكومينت": "pbixray.mashup.section_document.parse_section_document",
    "بيكسري_ماشوب_قديف_ديكود": "pbixray.mashup.qdeff.decode",
    "بيكسري_ميتا_أساس_ميتاداتا_ساورك": "pbixray.meta.base.MetadataSource",
    "بيكسري_ميتا_سقليت_ساورك_سقليت_ميتاداتا_ساورك": "pbixray.meta.sqlite_source.SqliteMetadataSource",
    "بيكسري_ميتا_سقليت_ساورك_سقليت_ميتاداتا_ساورك_أغلق": "pbixray.meta.sqlite_source.SqliteMetadataSource.close",
    "بيكسري_ميتا_سقليت_ساورك_سقليت_ميتاداتا_ساورك_جلب_سيجمينت_ميتا": "pbixray.meta.sqlite_source.SqliteMetadataSource.get_segment_meta",
    "بيكسري_ميتا_كسمل_ساورك_كسمل_ميتاداتا_ساورك": "pbixray.meta.xml_source.XmlMetadataSource",
    "بيكسري_ميتا_كسمل_ساورك_كسمل_ميتاداتا_ساورك_أغلق": "pbixray.meta.xml_source.XmlMetadataSource.close",
    "بيكسري_ميتا_كسمل_ساورك_كسمل_ميتاداتا_ساورك_جلب_سيجمينت_ميتا": "pbixray.meta.xml_source.XmlMetadataSource.get_segment_meta",
    "بيكسري_ميتا_ميتاداتا_ميتاداتا": "pbixray.meta.metadata.Metadata",
    "بيكسري_وتيلس_جلب_بيانات_شريحة": "pbixray.utils.get_data_slice",
    "بيكسري_وتيلس_كونفيرت_وقت_كولومنس": "pbixray.utils.convert_time_columns",
    "بيكسري_يكسيبتيونس_PBIX_ري_خطأ": "pbixray.exceptions.PBIXRayError",
    "بيكسري_يكسيبتيونس_بيانات_ماشوب_خطأ": "pbixray.exceptions.DataMashupError",
    "بيكسري_يكسيبتيونس_ليف_كونيكتيون_خطأ": "pbixray.exceptions.LiveConnectionError",
    "بيكسري_يكسيبتيونس_نو_يمبيديد_موديل_خطأ": "pbixray.exceptions.NoEmbeddedModelError",
}

PBIXRAY_CONSTS = {
    "بيكسري_فيرتيباق_ديكودير_XM_DATA_ID_NULL": "pbixray.vertipaq_decoder.XM_DATA_ID_NULL",
    "بيكسري_فيرتيباق_ديكودير_XM_FIRST_DATA_ID": "pbixray.vertipaq_decoder.XM_FIRST_DATA_ID",
    "بيكسري_لودير_بيانات_موديل_لودير_MULTI_ثريد_سيجناتور": "pbixray.loader.DataModelLoader.MULTI_THREAD_SIGNATURE",
    "بيكسري_لودير_بيانات_موديل_لودير_تدفق_ستوراج_سيجناتور": "pbixray.loader.DataModelLoader.STREAM_STORAGE_SIGNATURE",
    "بيكسري_لودير_بيانات_موديل_لودير_سينجل_ثريد_سيجناتور": "pbixray.loader.DataModelLoader.SINGLE_THREAD_SIGNATURE",
}

IMPORT_MODULES = ['pbixray', 'pbixray.abf.backup_log', 'pbixray.abf.backup_log_header', 'pbixray.abf.data_model', 'pbixray.abf.mapped_buffer', 'pbixray.abf.parser', 'pbixray.abf.virtual_directory', 'pbixray.column_data.dictionary', 'pbixray.column_data.hidx', 'pbixray.column_data.idf', 'pbixray.column_data.idfmeta', 'pbixray.connections', 'pbixray.core', 'pbixray.exceptions', 'pbixray.loader', 'pbixray.mashup', 'pbixray.mashup.qdeff', 'pbixray.mashup.section_document', 'pbixray.meta.base', 'pbixray.meta.metadata', 'pbixray.meta.sqlite_source', 'pbixray.meta.xml_source', 'pbixray.utils', 'pbixray.vertipaq_decoder', 'pbixray.xldm', 'pbixray.xldm.common', 'pbixray.xldm.cube', 'pbixray.xldm.data_source', 'pbixray.xldm.data_source_view', 'pbixray.xldm.database', 'pbixray.xldm.dimension', 'pbixray.xldm.mdx_script', 'pbixray.xldm.measure_group', 'pbixray.xldm.namespaces', 'pbixray.xldm.partition', 'pbixray.xldm.xmobject']
IMPORT_CHECK = r"(?<![\w.])(?:pbixray)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PBIXRAY_HELP = [
    "# pbixray - مكتبة pbixray للغة APL",
]

_PBIXRAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pbixray_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PBIXRAY_CONSTS:
        return PBIXRAY_CONSTS[word]
    if word in PBIXRAY_FUNCS:
        return PBIXRAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PBIXRAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PBIXRAY_TOKEN.sub(_pbixray_replace, text)
