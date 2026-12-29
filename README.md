Last updated: 2026-12-08

# مكتبة aiodav للغة APL

مكتبة aiodav للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiodav`.

## التثبيت

```
عمار مكتبة تحميل aiodav
```

أو من داخل مشروعك:

```apl
استورد aiodav
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiodav`، فلازم تكون متسطبة:

```
pip install aiodav
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 71، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوداف_كلينت_ريساورك` | `aiodav.client.Resource` | دالة |
| `يوداف_كلينت_ريساورك_احذف` | `aiodav.client.Resource.delete` | دالة |
| `يوداف_كلينت_ريساورك_انسخ` | `aiodav.client.Resource.copy` | دالة |
| `يوداف_كلينت_ريساورك_دونلود` | `aiodav.client.Resource.download` | دالة |
| `يوداف_كلينت_ريساورك_رينام` | `aiodav.client.Resource.rename` | دالة |
| `يوداف_كلينت_ريساورك_معلومات` | `aiodav.client.Resource.info` | دالة |
| `يوداف_كلينت_ريساورك_موف` | `aiodav.client.Resource.move` | دالة |
| `يوداف_كلينت_ريساورك_هل_ديريكتوري` | `aiodav.client.Resource.is_directory` | دالة |
| `يوداف_كلينت_ريساورك_ونلينك` | `aiodav.client.Resource.unlink` | دالة |
| `يوداف_كلينت_ريساورك_يكسيستس` | `aiodav.client.Resource.exists` | دالة |
| `يوداف_كلينت_كلينت` | `aiodav.client.Client` | دالة |
| `يوداف_كلينت_كلينت_أغلق` | `aiodav.client.Client.close` | دالة |
| `يوداف_كلينت_كلينت_إنشاء_ديريكتوري` | `aiodav.client.Client.create_directory` | دالة |
| `يوداف_كلينت_كلينت_احذف` | `aiodav.client.Client.delete` | دالة |
| `يوداف_كلينت_كلينت_انسخ` | `aiodav.client.Client.copy` | دالة |
| `يوداف_كلينت_كلينت_جلب_بروبيرتي` | `aiodav.client.Client.get_property` | دالة |
| `يوداف_كلينت_كلينت_جلب_فول_مسار` | `aiodav.client.Client.get_full_path` | دالة |
| `يوداف_كلينت_كلينت_دونلود` | `aiodav.client.Client.download` | دالة |
| `يوداف_كلينت_كلينت_دونلود_إلى` | `aiodav.client.Client.download_to` | دالة |
| `يوداف_كلينت_كلينت_دونلود_تكرار` | `aiodav.client.Client.download_iter` | دالة |
| `يوداف_كلينت_كلينت_دونلود_ديريكتوري` | `aiodav.client.Client.download_directory` | دالة |
| `يوداف_كلينت_كلينت_دونلود_ملف` | `aiodav.client.Client.download_file` | دالة |
| `يوداف_كلينت_كلينت_ريساورك` | `aiodav.client.Client.resource` | دالة |
| `يوداف_كلينت_كلينت_ضبط_بروبيرتي` | `aiodav.client.Client.set_property` | دالة |
| `يوداف_كلينت_كلينت_فري` | `aiodav.client.Client.free` | دالة |
| `يوداف_كلينت_كلينت_قائمة` | `aiodav.client.Client.list` | دالة |
| `يوداف_كلينت_كلينت_معلومات` | `aiodav.client.Client.info` | دالة |
| `يوداف_كلينت_كلينت_موف` | `aiodav.client.Client.move` | دالة |
| `يوداف_كلينت_كلينت_هل_ديريكتوري` | `aiodav.client.Client.is_directory` | دالة |
| `يوداف_كلينت_كلينت_وبلود` | `aiodav.client.Client.upload` | دالة |
| `يوداف_كلينت_كلينت_وبلود_إلى` | `aiodav.client.Client.upload_to` | دالة |
| `يوداف_كلينت_كلينت_وبلود_ديريكتوري` | `aiodav.client.Client.upload_directory` | دالة |
| `يوداف_كلينت_كلينت_وبلود_ملف` | `aiodav.client.Client.upload_file` | دالة |
| `يوداف_كلينت_كلينت_ونلينك` | `aiodav.client.Client.unlink` | دالة |
| `يوداف_كلينت_كلينت_يكسيستس` | `aiodav.client.Client.exists` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس` | `aiodav.utils.WebDavXmlUtils` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس_إنشاء_جلب_بروبيرتي_ريكويست_كونتينت` | `aiodav.utils.WebDavXmlUtils.create_get_property_request_content` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس_إنشاء_ضبط_بروبيرتي_باتش_ريكويست_كونتينت` | `aiodav.utils.WebDavXmlUtils.create_set_property_batch_request_content` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس_إنشاء_فري_سباك_ريكويست_كونتينت` | `aiodav.utils.WebDavXmlUtils.create_free_space_request_content` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس_بارس_جلب_بروبيرتي_ريسبونس` | `aiodav.utils.WebDavXmlUtils.parse_get_property_response` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس_بارس_جلب_قائمة_ريسبونس` | `aiodav.utils.WebDavXmlUtils.parse_get_list_response` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس_بارس_جلب_قائمة_معلومات_ريسبونس` | `aiodav.utils.WebDavXmlUtils.parse_get_list_info_response` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس_بارس_فري_سباك_ريسبونس` | `aiodav.utils.WebDavXmlUtils.parse_free_space_response` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس_بارس_معلومات_ريسبونس` | `aiodav.utils.WebDavXmlUtils.parse_info_response` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس_بارس_هل_دير_ريسبونس` | `aiodav.utils.WebDavXmlUtils.parse_is_dir_response` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس_جلب_معلومات_فروم_ريسبونس` | `aiodav.utils.WebDavXmlUtils.get_info_from_response` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس_يتري_إلى_نص` | `aiodav.utils.WebDavXmlUtils.etree_to_string` | دالة |
| `يوداف_وتيلس_ويب_داف_كسمل_وتيلس_يكستراكت_ريسبونس_فور_مسار` | `aiodav.utils.WebDavXmlUtils.extract_response_for_path` | دالة |
| `يوداف_ورن_ورن` | `aiodav.urn.Urn` | دالة |
| `يوداف_ورن_ورن_بارينت` | `aiodav.urn.Urn.parent` | دالة |
| `يوداف_ورن_ورن_فيلينام` | `aiodav.urn.Urn.filename` | دالة |
| `يوداف_ورن_ورن_كوت` | `aiodav.urn.Urn.quote` | دالة |
| `يوداف_ورن_ورن_كومبار_مسار` | `aiodav.urn.Urn.compare_path` | دالة |
| `يوداف_ورن_ورن_مسار` | `aiodav.urn.Urn.path` | دالة |
| `يوداف_ورن_ورن_نورماليز_مسار` | `aiodav.urn.Urn.normalize_path` | دالة |
| `يوداف_ورن_ورن_نيستينج_ليفيل` | `aiodav.urn.Urn.nesting_level` | دالة |
| `يوداف_ورن_ورن_هل_دير` | `aiodav.urn.Urn.is_dir` | دالة |
| `يوداف_يكسيبتيونس_خيار_نوت_فاليد` | `aiodav.exceptions.OptionNotValid` | دالة |
| `يوداف_يكسيبتيونس_ريسبونس_خطأ_كود` | `aiodav.exceptions.ResponseErrorCode` | دالة |
| `يوداف_يكسيبتيونس_ريموت_بارينت_نوت_فاوند` | `aiodav.exceptions.RemoteParentNotFound` | دالة |
| `يوداف_يكسيبتيونس_ريموت_ريساورك_نوت_فاوند` | `aiodav.exceptions.RemoteResourceNotFound` | دالة |
| `يوداف_يكسيبتيونس_سيرتيفيكات_نوت_فاليد` | `aiodav.exceptions.CertificateNotValid` | دالة |
| `يوداف_يكسيبتيونس_كونيكتيون_استثناء` | `aiodav.exceptions.ConnectionException` | دالة |
| `يوداف_يكسيبتيونس_لوكال_ريساورك_نوت_فاوند` | `aiodav.exceptions.LocalResourceNotFound` | دالة |
| `يوداف_يكسيبتيونس_ميثود_نوت_سوبورتيد` | `aiodav.exceptions.MethodNotSupported` | دالة |
| `يوداف_يكسيبتيونس_نو_كونيكتيون` | `aiodav.exceptions.NoConnection` | دالة |
| `يوداف_يكسيبتيونس_نوت_فاليد` | `aiodav.exceptions.NotValid` | دالة |
| `يوداف_يكسيبتيونس_نوت_فاوند` | `aiodav.exceptions.NotFound` | دالة |
| `يوداف_يكسيبتيونس_نوت_كونيكتيون` | `aiodav.exceptions.NotConnection` | دالة |
| `يوداف_يكسيبتيونس_نوت_يناوغ_سباك` | `aiodav.exceptions.NotEnoughSpace` | دالة |
| `يوداف_يكسيبتيونس_ويب_داف_استثناء` | `aiodav.exceptions.WebDavException` | دالة |
| `يوداف_كلينت_كلينت_ROOT` | `aiodav.client.Client.ROOT` | ثابت |
