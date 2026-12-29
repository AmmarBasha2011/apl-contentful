Last updated: 2026-12-05

# مكتبة contentful للغة APL

مكتبة contentful للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `contentful`.

## التثبيت

```
عمار مكتبة تحميل contentful
```

أو من داخل مشروعك:

```apl
استورد contentful
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `contentful`، فلازم تكون متسطبة:

```
pip install contentful
```

## الكلمات اللي بتضيفها

**95 عنصراً عربياً** (الدوال: 94، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونتينتفول_اري_اري` | `contentful.array.Array` | دالة |
| `كونتينتفول_اسيت_اسيت` | `contentful.asset.Asset` | دالة |
| `كونتينتفول_اسيت_اسيت_ورل` | `contentful.asset.Asset.url` | دالة |
| `كونتينتفول_اسيت_اسيت_ينكومينج_ريفيرينسيس` | `contentful.asset.Asset.incoming_references` | دالة |
| `كونتينتفول_اسيت_مفتاح_اسيت_مفتاح` | `contentful.asset_key.AssetKey` | دالة |
| `كونتينتفول_تاكسونومي_كونسيبت_تاكسونومي_كونسيبت` | `contentful.taxonomy_concept.TaxonomyConcept` | دالة |
| `كونتينتفول_تاكسونومي_كونسيبت_ستشيم_تاكسونومي_كونسيبت_ستشيم` | `contentful.taxonomy_concept_scheme.TaxonomyConceptScheme` | دالة |
| `كونتينتفول_تزامن_باج_تزامن_باج` | `contentful.sync_page.SyncPage` | دالة |
| `كونتينتفول_تزامن_باج_تزامن_باج_التالي` | `contentful.sync_page.SyncPage.next` | دالة |
| `كونتينتفول_ديليتيد_اسيت_ديليتيد_اسيت` | `contentful.deleted_asset.DeletedAsset` | دالة |
| `كونتينتفول_ديليتيد_ينتري_ديليتيد_ينتري` | `contentful.deleted_entry.DeletedEntry` | دالة |
| `كونتينتفول_ريساورك_بويلدير_ريساورك_بويلدير` | `contentful.resource_builder.ResourceBuilder` | دالة |
| `كونتينتفول_ريساورك_بويلدير_ريساورك_بويلدير_بويلد` | `contentful.resource_builder.ResourceBuilder.build` | دالة |
| `كونتينتفول_ريساورك_ريساورك` | `contentful.resource.Resource` | دالة |
| `كونتينتفول_ريساورك_ريساورك_لينك` | `contentful.resource.ResourceLink` | دالة |
| `كونتينتفول_ريساورك_فيلدس_ريساورك` | `contentful.resource.FieldsResource` | دالة |
| `كونتينتفول_ريساورك_فيلدس_ريساورك_فيلدس` | `contentful.resource.FieldsResource.fields` | دالة |
| `كونتينتفول_ريساورك_لينك` | `contentful.resource.Link` | دالة |
| `كونتينتفول_ريساورك_لينك_ريسولف` | `contentful.resource.Link.resolve` | دالة |
| `كونتينتفول_سباك_سباك` | `contentful.space.Space` | دالة |
| `كونتينتفول_كلينت_كلينت` | `contentful.client.Client` | دالة |
| `كونتينتفول_كلينت_كلينت_إنشاء_اسيت_مفتاح` | `contentful.client.Client.create_asset_key` | دالة |
| `كونتينتفول_كلينت_كلينت_اسيت` | `contentful.client.Client.asset` | دالة |
| `كونتينتفول_كلينت_كلينت_اسيتس` | `contentful.client.Client.assets` | دالة |
| `كونتينتفول_كلينت_كلينت_تاكسونومي_كونسيبت` | `contentful.client.Client.taxonomy_concept` | دالة |
| `كونتينتفول_كلينت_كلينت_تاكسونومي_كونسيبت_ستشيم` | `contentful.client.Client.taxonomy_concept_scheme` | دالة |
| `كونتينتفول_كلينت_كلينت_تاكسونومي_كونسيبت_ستشيميس` | `contentful.client.Client.taxonomy_concept_schemes` | دالة |
| `كونتينتفول_كلينت_كلينت_تاكسونومي_كونسيبتس` | `contentful.client.Client.taxonomy_concepts` | دالة |
| `كونتينتفول_كلينت_كلينت_تزامن` | `contentful.client.Client.sync` | دالة |
| `كونتينتفول_كلينت_كلينت_سباك` | `contentful.client.Client.space` | دالة |
| `كونتينتفول_كلينت_كلينت_كونتينت_أنواع` | `contentful.client.Client.content_types` | دالة |
| `كونتينتفول_كلينت_كلينت_كونتينت_نوع` | `contentful.client.Client.content_type` | دالة |
| `كونتينتفول_كلينت_كلينت_لوكاليس` | `contentful.client.Client.locales` | دالة |
| `كونتينتفول_كلينت_كلينت_ينتري` | `contentful.client.Client.entry` | دالة |
| `كونتينتفول_كلينت_كلينت_ينتريس` | `contentful.client.Client.entries` | دالة |
| `كونتينتفول_كلينت_كلينت_ينفيرونمينت_ورل` | `contentful.client.Client.environment_url` | دالة |
| `كونتينتفول_كونتينت_نوع_ذاكرة_مؤقتة_كونتينت_نوع_ذاكرة_مؤقتة` | `contentful.content_type_cache.ContentTypeCache` | دالة |
| `كونتينتفول_كونتينت_نوع_ذاكرة_مؤقتة_كونتينت_نوع_ذاكرة_مؤقتة_جلب` | `contentful.content_type_cache.ContentTypeCache.get` | دالة |
| `كونتينتفول_كونتينت_نوع_ذاكرة_مؤقتة_كونتينت_نوع_ذاكرة_مؤقتة_حدّث_ذاكرة_مؤقتة` | `contentful.content_type_cache.ContentTypeCache.update_cache` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_اري_فيلد` | `contentful.content_type_field_types.ArrayField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_اري_فيلد_كويرك` | `contentful.content_type_field_types.ArrayField.coerce` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_باسيك_فيلد` | `contentful.content_type_field_types.BasicField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_باسيك_فيلد_كويرك` | `contentful.content_type_field_types.BasicField.coerce` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_بولين_فيلد` | `contentful.content_type_field_types.BooleanField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_بولين_فيلد_كويرك` | `contentful.content_type_field_types.BooleanField.coerce` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_تاريخ_فيلد` | `contentful.content_type_field_types.DateField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_تاريخ_فيلد_كويرك` | `contentful.content_type_field_types.DateField.coerce` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_رقم_فيلد` | `contentful.content_type_field_types.NumberField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_رقم_فيلد_كويرك` | `contentful.content_type_field_types.NumberField.coerce` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_ريتش_نص_فيلد` | `contentful.content_type_field_types.RichTextField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_ريتش_نص_فيلد_كويرك` | `contentful.content_type_field_types.RichTextField.coerce` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_ريساورك_لينك_فيلد` | `contentful.content_type_field_types.ResourceLinkField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_سيمبول_فيلد` | `contentful.content_type_field_types.SymbolField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_سيمبول_فيلد_كويرك` | `contentful.content_type_field_types.SymbolField.coerce` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_لوكاتيون_فيلد` | `contentful.content_type_field_types.LocationField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_لوكاتيون_فيلد_كويرك` | `contentful.content_type_field_types.LocationField.coerce` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_لينك_فيلد` | `contentful.content_type_field_types.LinkField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_نص_فيلد` | `contentful.content_type_field_types.TextField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_نص_فيلد_كويرك` | `contentful.content_type_field_types.TextField.coerce` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_وبجيكت_فيلد` | `contentful.content_type_field_types.ObjectField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_وبجيكت_فيلد_كويرك` | `contentful.content_type_field_types.ObjectField.coerce` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_ينتيجير_فيلد` | `contentful.content_type_field_types.IntegerField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_أنواع_ينتيجير_فيلد_كويرك` | `contentful.content_type_field_types.IntegerField.coerce` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_كونتينت_نوع_فيلد` | `contentful.content_type_field.ContentTypeField` | دالة |
| `كونتينتفول_كونتينت_نوع_فيلد_كونتينت_نوع_فيلد_كويرك` | `contentful.content_type_field.ContentTypeField.coerce` | دالة |
| `كونتينتفول_كونتينت_نوع_كونتينت_نوع` | `contentful.content_type.ContentType` | دالة |
| `كونتينتفول_كونتينت_نوع_كونتينت_نوع_فيلد_فور` | `contentful.content_type.ContentType.field_for` | دالة |
| `كونتينتفول_لغة_لغة` | `contentful.locale.Locale` | دالة |
| `كونتينتفول_وتيلس_إعادة_محاولة_ريكويست` | `contentful.utils.retry_request` | دالة |
| `كونتينتفول_وتيلس_جسون_خطأ_كلاس` | `contentful.utils.json_error_class` | دالة |
| `كونتينتفول_وتيلس_ريساورك_فور_لينك` | `contentful.utils.resource_for_link` | دالة |
| `كونتينتفول_وتيلس_سناك_كاس` | `contentful.utils.snake_case` | دالة |
| `كونتينتفول_وتيلس_كونفيجوراتيون_استثناء` | `contentful.utils.ConfigurationException` | دالة |
| `كونتينتفول_وتيلس_نص_كلاس` | `contentful.utils.string_class` | دالة |
| `كونتينتفول_وتيلس_نوت_سوبورتيد_استثناء` | `contentful.utils.NotSupportedException` | دالة |
| `كونتينتفول_وتيلس_هل_ريساورك_لينك` | `contentful.utils.is_resource_link` | دالة |
| `كونتينتفول_وتيلس_هل_لينك` | `contentful.utils.is_link` | دالة |
| `كونتينتفول_وتيلس_هل_لينك_اري` | `contentful.utils.is_link_array` | دالة |
| `كونتينتفول_وتيلس_ونريسولفابل` | `contentful.utils.unresolvable` | دالة |
| `كونتينتفول_وتيلس_ونيكود_كلاس` | `contentful.utils.unicode_class` | دالة |
| `كونتينتفول_يرورس_HTTP_خطأ` | `contentful.errors.HTTPError` | دالة |
| `كونتينتفول_يرورس_اكسيس_دينيد_خطأ` | `contentful.errors.AccessDeniedError` | دالة |
| `كونتينتفول_يرورس_باد_جاتيوي_خطأ` | `contentful.errors.BadGatewayError` | دالة |
| `كونتينتفول_يرورس_باد_ريكويست_خطأ` | `contentful.errors.BadRequestError` | دالة |
| `كونتينتفول_يرورس_جلب_خطأ` | `contentful.errors.get_error` | دالة |
| `كونتينتفول_يرورس_سيرفير_خطأ` | `contentful.errors.ServerError` | دالة |
| `كونتينتفول_يرورس_سيرفيك_ونافيلابل_خطأ` | `contentful.errors.ServiceUnavailableError` | دالة |
| `كونتينتفول_يرورس_معدل_حد_يكسيديد_خطأ` | `contentful.errors.RateLimitExceededError` | دالة |
| `كونتينتفول_يرورس_معدل_حد_يكسيديد_خطأ_ريسيت_وقت` | `contentful.errors.RateLimitExceededError.reset_time` | دالة |
| `كونتينتفول_يرورس_نوت_فاوند_خطأ` | `contentful.errors.NotFoundError` | دالة |
| `كونتينتفول_يرورس_وناوثوريزيد_خطأ` | `contentful.errors.UnauthorizedError` | دالة |
| `كونتينتفول_يرورس_ينتري_نوت_فاوند_خطأ` | `contentful.errors.EntryNotFoundError` | دالة |
| `كونتينتفول_ينتري_ينتري` | `contentful.entry.Entry` | دالة |
| `كونتينتفول_ينتري_ينتري_ينكومينج_ريفيرينسيس` | `contentful.entry.Entry.incoming_references` | دالة |
| `كونتينتفول_يرورس_معدل_حد_يكسيديد_خطأ_RATE_LIMIT_RESET_هيدير_KEY` | `contentful.errors.RateLimitExceededError.RATE_LIMIT_RESET_HEADER_KEY` | ثابت |
