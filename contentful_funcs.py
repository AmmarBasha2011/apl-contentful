"""مولّد تلقائياً — مكتبة contentful لـ APL.

مكتبة contentful للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية contentful، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONTENTFUL_FUNCS = {
    "كونتينتفول_اري_اري": "contentful.array.Array",
    "كونتينتفول_اسيت_اسيت": "contentful.asset.Asset",
    "كونتينتفول_اسيت_اسيت_ورل": "contentful.asset.Asset.url",
    "كونتينتفول_اسيت_اسيت_ينكومينج_ريفيرينسيس": "contentful.asset.Asset.incoming_references",
    "كونتينتفول_اسيت_مفتاح_اسيت_مفتاح": "contentful.asset_key.AssetKey",
    "كونتينتفول_تاكسونومي_كونسيبت_تاكسونومي_كونسيبت": "contentful.taxonomy_concept.TaxonomyConcept",
    "كونتينتفول_تاكسونومي_كونسيبت_ستشيم_تاكسونومي_كونسيبت_ستشيم": "contentful.taxonomy_concept_scheme.TaxonomyConceptScheme",
    "كونتينتفول_تزامن_باج_تزامن_باج": "contentful.sync_page.SyncPage",
    "كونتينتفول_تزامن_باج_تزامن_باج_التالي": "contentful.sync_page.SyncPage.next",
    "كونتينتفول_ديليتيد_اسيت_ديليتيد_اسيت": "contentful.deleted_asset.DeletedAsset",
    "كونتينتفول_ديليتيد_ينتري_ديليتيد_ينتري": "contentful.deleted_entry.DeletedEntry",
    "كونتينتفول_ريساورك_بويلدير_ريساورك_بويلدير": "contentful.resource_builder.ResourceBuilder",
    "كونتينتفول_ريساورك_بويلدير_ريساورك_بويلدير_بويلد": "contentful.resource_builder.ResourceBuilder.build",
    "كونتينتفول_ريساورك_ريساورك": "contentful.resource.Resource",
    "كونتينتفول_ريساورك_ريساورك_لينك": "contentful.resource.ResourceLink",
    "كونتينتفول_ريساورك_فيلدس_ريساورك": "contentful.resource.FieldsResource",
    "كونتينتفول_ريساورك_فيلدس_ريساورك_فيلدس": "contentful.resource.FieldsResource.fields",
    "كونتينتفول_ريساورك_لينك": "contentful.resource.Link",
    "كونتينتفول_ريساورك_لينك_ريسولف": "contentful.resource.Link.resolve",
    "كونتينتفول_سباك_سباك": "contentful.space.Space",
    "كونتينتفول_كلينت_كلينت": "contentful.client.Client",
    "كونتينتفول_كلينت_كلينت_إنشاء_اسيت_مفتاح": "contentful.client.Client.create_asset_key",
    "كونتينتفول_كلينت_كلينت_اسيت": "contentful.client.Client.asset",
    "كونتينتفول_كلينت_كلينت_اسيتس": "contentful.client.Client.assets",
    "كونتينتفول_كلينت_كلينت_تاكسونومي_كونسيبت": "contentful.client.Client.taxonomy_concept",
    "كونتينتفول_كلينت_كلينت_تاكسونومي_كونسيبت_ستشيم": "contentful.client.Client.taxonomy_concept_scheme",
    "كونتينتفول_كلينت_كلينت_تاكسونومي_كونسيبت_ستشيميس": "contentful.client.Client.taxonomy_concept_schemes",
    "كونتينتفول_كلينت_كلينت_تاكسونومي_كونسيبتس": "contentful.client.Client.taxonomy_concepts",
    "كونتينتفول_كلينت_كلينت_تزامن": "contentful.client.Client.sync",
    "كونتينتفول_كلينت_كلينت_سباك": "contentful.client.Client.space",
    "كونتينتفول_كلينت_كلينت_كونتينت_أنواع": "contentful.client.Client.content_types",
    "كونتينتفول_كلينت_كلينت_كونتينت_نوع": "contentful.client.Client.content_type",
    "كونتينتفول_كلينت_كلينت_لوكاليس": "contentful.client.Client.locales",
    "كونتينتفول_كلينت_كلينت_ينتري": "contentful.client.Client.entry",
    "كونتينتفول_كلينت_كلينت_ينتريس": "contentful.client.Client.entries",
    "كونتينتفول_كلينت_كلينت_ينفيرونمينت_ورل": "contentful.client.Client.environment_url",
    "كونتينتفول_كونتينت_نوع_ذاكرة_مؤقتة_كونتينت_نوع_ذاكرة_مؤقتة": "contentful.content_type_cache.ContentTypeCache",
    "كونتينتفول_كونتينت_نوع_ذاكرة_مؤقتة_كونتينت_نوع_ذاكرة_مؤقتة_جلب": "contentful.content_type_cache.ContentTypeCache.get",
    "كونتينتفول_كونتينت_نوع_ذاكرة_مؤقتة_كونتينت_نوع_ذاكرة_مؤقتة_حدّث_ذاكرة_مؤقتة": "contentful.content_type_cache.ContentTypeCache.update_cache",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_اري_فيلد": "contentful.content_type_field_types.ArrayField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_اري_فيلد_كويرك": "contentful.content_type_field_types.ArrayField.coerce",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_باسيك_فيلد": "contentful.content_type_field_types.BasicField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_باسيك_فيلد_كويرك": "contentful.content_type_field_types.BasicField.coerce",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_بولين_فيلد": "contentful.content_type_field_types.BooleanField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_بولين_فيلد_كويرك": "contentful.content_type_field_types.BooleanField.coerce",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_تاريخ_فيلد": "contentful.content_type_field_types.DateField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_تاريخ_فيلد_كويرك": "contentful.content_type_field_types.DateField.coerce",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_رقم_فيلد": "contentful.content_type_field_types.NumberField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_رقم_فيلد_كويرك": "contentful.content_type_field_types.NumberField.coerce",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_ريتش_نص_فيلد": "contentful.content_type_field_types.RichTextField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_ريتش_نص_فيلد_كويرك": "contentful.content_type_field_types.RichTextField.coerce",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_ريساورك_لينك_فيلد": "contentful.content_type_field_types.ResourceLinkField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_سيمبول_فيلد": "contentful.content_type_field_types.SymbolField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_سيمبول_فيلد_كويرك": "contentful.content_type_field_types.SymbolField.coerce",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_لوكاتيون_فيلد": "contentful.content_type_field_types.LocationField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_لوكاتيون_فيلد_كويرك": "contentful.content_type_field_types.LocationField.coerce",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_لينك_فيلد": "contentful.content_type_field_types.LinkField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_نص_فيلد": "contentful.content_type_field_types.TextField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_نص_فيلد_كويرك": "contentful.content_type_field_types.TextField.coerce",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_وبجيكت_فيلد": "contentful.content_type_field_types.ObjectField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_وبجيكت_فيلد_كويرك": "contentful.content_type_field_types.ObjectField.coerce",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_ينتيجير_فيلد": "contentful.content_type_field_types.IntegerField",
    "كونتينتفول_كونتينت_نوع_فيلد_أنواع_ينتيجير_فيلد_كويرك": "contentful.content_type_field_types.IntegerField.coerce",
    "كونتينتفول_كونتينت_نوع_فيلد_كونتينت_نوع_فيلد": "contentful.content_type_field.ContentTypeField",
    "كونتينتفول_كونتينت_نوع_فيلد_كونتينت_نوع_فيلد_كويرك": "contentful.content_type_field.ContentTypeField.coerce",
    "كونتينتفول_كونتينت_نوع_كونتينت_نوع": "contentful.content_type.ContentType",
    "كونتينتفول_كونتينت_نوع_كونتينت_نوع_فيلد_فور": "contentful.content_type.ContentType.field_for",
    "كونتينتفول_لغة_لغة": "contentful.locale.Locale",
    "كونتينتفول_وتيلس_إعادة_محاولة_ريكويست": "contentful.utils.retry_request",
    "كونتينتفول_وتيلس_جسون_خطأ_كلاس": "contentful.utils.json_error_class",
    "كونتينتفول_وتيلس_ريساورك_فور_لينك": "contentful.utils.resource_for_link",
    "كونتينتفول_وتيلس_سناك_كاس": "contentful.utils.snake_case",
    "كونتينتفول_وتيلس_كونفيجوراتيون_استثناء": "contentful.utils.ConfigurationException",
    "كونتينتفول_وتيلس_نص_كلاس": "contentful.utils.string_class",
    "كونتينتفول_وتيلس_نوت_سوبورتيد_استثناء": "contentful.utils.NotSupportedException",
    "كونتينتفول_وتيلس_هل_ريساورك_لينك": "contentful.utils.is_resource_link",
    "كونتينتفول_وتيلس_هل_لينك": "contentful.utils.is_link",
    "كونتينتفول_وتيلس_هل_لينك_اري": "contentful.utils.is_link_array",
    "كونتينتفول_وتيلس_ونريسولفابل": "contentful.utils.unresolvable",
    "كونتينتفول_وتيلس_ونيكود_كلاس": "contentful.utils.unicode_class",
    "كونتينتفول_يرورس_HTTP_خطأ": "contentful.errors.HTTPError",
    "كونتينتفول_يرورس_اكسيس_دينيد_خطأ": "contentful.errors.AccessDeniedError",
    "كونتينتفول_يرورس_باد_جاتيوي_خطأ": "contentful.errors.BadGatewayError",
    "كونتينتفول_يرورس_باد_ريكويست_خطأ": "contentful.errors.BadRequestError",
    "كونتينتفول_يرورس_جلب_خطأ": "contentful.errors.get_error",
    "كونتينتفول_يرورس_سيرفير_خطأ": "contentful.errors.ServerError",
    "كونتينتفول_يرورس_سيرفيك_ونافيلابل_خطأ": "contentful.errors.ServiceUnavailableError",
    "كونتينتفول_يرورس_معدل_حد_يكسيديد_خطأ": "contentful.errors.RateLimitExceededError",
    "كونتينتفول_يرورس_معدل_حد_يكسيديد_خطأ_ريسيت_وقت": "contentful.errors.RateLimitExceededError.reset_time",
    "كونتينتفول_يرورس_نوت_فاوند_خطأ": "contentful.errors.NotFoundError",
    "كونتينتفول_يرورس_وناوثوريزيد_خطأ": "contentful.errors.UnauthorizedError",
    "كونتينتفول_يرورس_ينتري_نوت_فاوند_خطأ": "contentful.errors.EntryNotFoundError",
    "كونتينتفول_ينتري_ينتري": "contentful.entry.Entry",
    "كونتينتفول_ينتري_ينتري_ينكومينج_ريفيرينسيس": "contentful.entry.Entry.incoming_references",
}

CONTENTFUL_CONSTS = {
    "كونتينتفول_يرورس_معدل_حد_يكسيديد_خطأ_RATE_LIMIT_RESET_هيدير_KEY": "contentful.errors.RateLimitExceededError.RATE_LIMIT_RESET_HEADER_KEY",
}

IMPORT_MODULES = ['contentful', 'contentful.array', 'contentful.asset', 'contentful.asset_key', 'contentful.client', 'contentful.content_type', 'contentful.content_type_cache', 'contentful.content_type_field', 'contentful.content_type_field_types', 'contentful.deleted_asset', 'contentful.deleted_entry', 'contentful.entry', 'contentful.errors', 'contentful.locale', 'contentful.resource', 'contentful.resource_builder', 'contentful.space', 'contentful.sync_page', 'contentful.taxonomy_concept', 'contentful.taxonomy_concept_scheme', 'contentful.utils']
IMPORT_CHECK = r"(?<![\w.])(?:contentful)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONTENTFUL_HELP = [
    "# contentful - مكتبة contentful للغة APL",
]

_CONTENTFUL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _contentful_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONTENTFUL_CONSTS:
        return CONTENTFUL_CONSTS[word]
    if word in CONTENTFUL_FUNCS:
        return CONTENTFUL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONTENTFUL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONTENTFUL_TOKEN.sub(_contentful_replace, text)
