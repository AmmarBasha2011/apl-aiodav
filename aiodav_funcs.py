"""مولّد تلقائياً — مكتبة aiodav لـ APL.

مكتبة aiodav للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiodav، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIODAV_FUNCS = {
    "يوداف_كلينت_ريساورك": "aiodav.client.Resource",
    "يوداف_كلينت_ريساورك_احذف": "aiodav.client.Resource.delete",
    "يوداف_كلينت_ريساورك_انسخ": "aiodav.client.Resource.copy",
    "يوداف_كلينت_ريساورك_دونلود": "aiodav.client.Resource.download",
    "يوداف_كلينت_ريساورك_رينام": "aiodav.client.Resource.rename",
    "يوداف_كلينت_ريساورك_معلومات": "aiodav.client.Resource.info",
    "يوداف_كلينت_ريساورك_موف": "aiodav.client.Resource.move",
    "يوداف_كلينت_ريساورك_هل_ديريكتوري": "aiodav.client.Resource.is_directory",
    "يوداف_كلينت_ريساورك_ونلينك": "aiodav.client.Resource.unlink",
    "يوداف_كلينت_ريساورك_يكسيستس": "aiodav.client.Resource.exists",
    "يوداف_كلينت_كلينت": "aiodav.client.Client",
    "يوداف_كلينت_كلينت_أغلق": "aiodav.client.Client.close",
    "يوداف_كلينت_كلينت_إنشاء_ديريكتوري": "aiodav.client.Client.create_directory",
    "يوداف_كلينت_كلينت_احذف": "aiodav.client.Client.delete",
    "يوداف_كلينت_كلينت_انسخ": "aiodav.client.Client.copy",
    "يوداف_كلينت_كلينت_جلب_بروبيرتي": "aiodav.client.Client.get_property",
    "يوداف_كلينت_كلينت_جلب_فول_مسار": "aiodav.client.Client.get_full_path",
    "يوداف_كلينت_كلينت_دونلود": "aiodav.client.Client.download",
    "يوداف_كلينت_كلينت_دونلود_إلى": "aiodav.client.Client.download_to",
    "يوداف_كلينت_كلينت_دونلود_تكرار": "aiodav.client.Client.download_iter",
    "يوداف_كلينت_كلينت_دونلود_ديريكتوري": "aiodav.client.Client.download_directory",
    "يوداف_كلينت_كلينت_دونلود_ملف": "aiodav.client.Client.download_file",
    "يوداف_كلينت_كلينت_ريساورك": "aiodav.client.Client.resource",
    "يوداف_كلينت_كلينت_ضبط_بروبيرتي": "aiodav.client.Client.set_property",
    "يوداف_كلينت_كلينت_فري": "aiodav.client.Client.free",
    "يوداف_كلينت_كلينت_قائمة": "aiodav.client.Client.list",
    "يوداف_كلينت_كلينت_معلومات": "aiodav.client.Client.info",
    "يوداف_كلينت_كلينت_موف": "aiodav.client.Client.move",
    "يوداف_كلينت_كلينت_هل_ديريكتوري": "aiodav.client.Client.is_directory",
    "يوداف_كلينت_كلينت_وبلود": "aiodav.client.Client.upload",
    "يوداف_كلينت_كلينت_وبلود_إلى": "aiodav.client.Client.upload_to",
    "يوداف_كلينت_كلينت_وبلود_ديريكتوري": "aiodav.client.Client.upload_directory",
    "يوداف_كلينت_كلينت_وبلود_ملف": "aiodav.client.Client.upload_file",
    "يوداف_كلينت_كلينت_ونلينك": "aiodav.client.Client.unlink",
    "يوداف_كلينت_كلينت_يكسيستس": "aiodav.client.Client.exists",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس": "aiodav.utils.WebDavXmlUtils",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس_إنشاء_جلب_بروبيرتي_ريكويست_كونتينت": "aiodav.utils.WebDavXmlUtils.create_get_property_request_content",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس_إنشاء_ضبط_بروبيرتي_باتش_ريكويست_كونتينت": "aiodav.utils.WebDavXmlUtils.create_set_property_batch_request_content",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس_إنشاء_فري_سباك_ريكويست_كونتينت": "aiodav.utils.WebDavXmlUtils.create_free_space_request_content",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس_بارس_جلب_بروبيرتي_ريسبونس": "aiodav.utils.WebDavXmlUtils.parse_get_property_response",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس_بارس_جلب_قائمة_ريسبونس": "aiodav.utils.WebDavXmlUtils.parse_get_list_response",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس_بارس_جلب_قائمة_معلومات_ريسبونس": "aiodav.utils.WebDavXmlUtils.parse_get_list_info_response",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس_بارس_فري_سباك_ريسبونس": "aiodav.utils.WebDavXmlUtils.parse_free_space_response",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس_بارس_معلومات_ريسبونس": "aiodav.utils.WebDavXmlUtils.parse_info_response",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس_بارس_هل_دير_ريسبونس": "aiodav.utils.WebDavXmlUtils.parse_is_dir_response",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس_جلب_معلومات_فروم_ريسبونس": "aiodav.utils.WebDavXmlUtils.get_info_from_response",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس_يتري_إلى_نص": "aiodav.utils.WebDavXmlUtils.etree_to_string",
    "يوداف_وتيلس_ويب_داف_كسمل_وتيلس_يكستراكت_ريسبونس_فور_مسار": "aiodav.utils.WebDavXmlUtils.extract_response_for_path",
    "يوداف_ورن_ورن": "aiodav.urn.Urn",
    "يوداف_ورن_ورن_بارينت": "aiodav.urn.Urn.parent",
    "يوداف_ورن_ورن_فيلينام": "aiodav.urn.Urn.filename",
    "يوداف_ورن_ورن_كوت": "aiodav.urn.Urn.quote",
    "يوداف_ورن_ورن_كومبار_مسار": "aiodav.urn.Urn.compare_path",
    "يوداف_ورن_ورن_مسار": "aiodav.urn.Urn.path",
    "يوداف_ورن_ورن_نورماليز_مسار": "aiodav.urn.Urn.normalize_path",
    "يوداف_ورن_ورن_نيستينج_ليفيل": "aiodav.urn.Urn.nesting_level",
    "يوداف_ورن_ورن_هل_دير": "aiodav.urn.Urn.is_dir",
    "يوداف_يكسيبتيونس_خيار_نوت_فاليد": "aiodav.exceptions.OptionNotValid",
    "يوداف_يكسيبتيونس_ريسبونس_خطأ_كود": "aiodav.exceptions.ResponseErrorCode",
    "يوداف_يكسيبتيونس_ريموت_بارينت_نوت_فاوند": "aiodav.exceptions.RemoteParentNotFound",
    "يوداف_يكسيبتيونس_ريموت_ريساورك_نوت_فاوند": "aiodav.exceptions.RemoteResourceNotFound",
    "يوداف_يكسيبتيونس_سيرتيفيكات_نوت_فاليد": "aiodav.exceptions.CertificateNotValid",
    "يوداف_يكسيبتيونس_كونيكتيون_استثناء": "aiodav.exceptions.ConnectionException",
    "يوداف_يكسيبتيونس_لوكال_ريساورك_نوت_فاوند": "aiodav.exceptions.LocalResourceNotFound",
    "يوداف_يكسيبتيونس_ميثود_نوت_سوبورتيد": "aiodav.exceptions.MethodNotSupported",
    "يوداف_يكسيبتيونس_نو_كونيكتيون": "aiodav.exceptions.NoConnection",
    "يوداف_يكسيبتيونس_نوت_فاليد": "aiodav.exceptions.NotValid",
    "يوداف_يكسيبتيونس_نوت_فاوند": "aiodav.exceptions.NotFound",
    "يوداف_يكسيبتيونس_نوت_كونيكتيون": "aiodav.exceptions.NotConnection",
    "يوداف_يكسيبتيونس_نوت_يناوغ_سباك": "aiodav.exceptions.NotEnoughSpace",
    "يوداف_يكسيبتيونس_ويب_داف_استثناء": "aiodav.exceptions.WebDavException",
}

AIODAV_CONSTS = {
    "يوداف_كلينت_كلينت_ROOT": "aiodav.client.Client.ROOT",
}

IMPORT_MODULES = ['aiodav', 'aiodav.client', 'aiodav.exceptions', 'aiodav.urn', 'aiodav.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aiodav)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIODAV_HELP = [
    "# aiodav - مكتبة aiodav للغة APL",
]

_AIODAV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiodav_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIODAV_CONSTS:
        return AIODAV_CONSTS[word]
    if word in AIODAV_FUNCS:
        return AIODAV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIODAV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIODAV_TOKEN.sub(_aiodav_replace, text)
