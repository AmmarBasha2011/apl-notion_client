"""مولّد تلقائياً — مكتبة notion_client لـ APL.

مكتبة notion_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية notion_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOTION_CLIENT_FUNCS = {
    "نوتيون_كلينت_ابي_يندبوينتس_O_اوث_يندبوينت": "notion_client.api_endpoints.OAuthEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_O_اوث_يندبوينت_توكين": "notion_client.api_endpoints.OAuthEndpoint.token",
    "نوتيون_كلينت_ابي_يندبوينتس_O_اوث_يندبوينت_ريفوك": "notion_client.api_endpoints.OAuthEndpoint.revoke",
    "نوتيون_كلينت_ابي_يندبوينتس_O_اوث_يندبوينت_ينتروسبيكت": "notion_client.api_endpoints.OAuthEndpoint.introspect",
    "نوتيون_كلينت_ابي_يندبوينتس_باجيس_بروبيرتيس_يندبوينت": "notion_client.api_endpoints.PagesPropertiesEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_باجيس_بروبيرتيس_يندبوينت_ريتريف": "notion_client.api_endpoints.PagesPropertiesEndpoint.retrieve",
    "نوتيون_كلينت_ابي_يندبوينتس_باجيس_يندبوينت": "notion_client.api_endpoints.PagesEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_باجيس_يندبوينت_إنشاء": "notion_client.api_endpoints.PagesEndpoint.create",
    "نوتيون_كلينت_ابي_يندبوينتس_باجيس_يندبوينت_حدّث": "notion_client.api_endpoints.PagesEndpoint.update",
    "نوتيون_كلينت_ابي_يندبوينتس_باجيس_يندبوينت_حدّث_ماركدون": "notion_client.api_endpoints.PagesEndpoint.update_markdown",
    "نوتيون_كلينت_ابي_يندبوينتس_باجيس_يندبوينت_ريتريف": "notion_client.api_endpoints.PagesEndpoint.retrieve",
    "نوتيون_كلينت_ابي_يندبوينتس_باجيس_يندبوينت_ريتريف_ماركدون": "notion_client.api_endpoints.PagesEndpoint.retrieve_markdown",
    "نوتيون_كلينت_ابي_يندبوينتس_باجيس_يندبوينت_موف": "notion_client.api_endpoints.PagesEndpoint.move",
    "نوتيون_كلينت_ابي_يندبوينتس_بلوكس_تشيلدرين_يندبوينت": "notion_client.api_endpoints.BlocksChildrenEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_بلوكس_تشيلدرين_يندبوينت_ألحق": "notion_client.api_endpoints.BlocksChildrenEndpoint.append",
    "نوتيون_كلينت_ابي_يندبوينتس_بلوكس_تشيلدرين_يندبوينت_قائمة": "notion_client.api_endpoints.BlocksChildrenEndpoint.list",
    "نوتيون_كلينت_ابي_يندبوينتس_بلوكس_ميتينج_نوتيس_يندبوينت": "notion_client.api_endpoints.BlocksMeetingNotesEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_بلوكس_ميتينج_نوتيس_يندبوينت_كويري": "notion_client.api_endpoints.BlocksMeetingNotesEndpoint.query",
    "نوتيون_كلينت_ابي_يندبوينتس_بلوكس_يندبوينت": "notion_client.api_endpoints.BlocksEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_بلوكس_يندبوينت_احذف": "notion_client.api_endpoints.BlocksEndpoint.delete",
    "نوتيون_كلينت_ابي_يندبوينتس_بلوكس_يندبوينت_حدّث": "notion_client.api_endpoints.BlocksEndpoint.update",
    "نوتيون_كلينت_ابي_يندبوينتس_بلوكس_يندبوينت_ريتريف": "notion_client.api_endpoints.BlocksEndpoint.retrieve",
    "نوتيون_كلينت_ابي_يندبوينتس_بيانات_ساورسيس_يندبوينت": "notion_client.api_endpoints.DataSourcesEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_بيانات_ساورسيس_يندبوينت_إنشاء": "notion_client.api_endpoints.DataSourcesEndpoint.create",
    "نوتيون_كلينت_ابي_يندبوينتس_بيانات_ساورسيس_يندبوينت_حدّث": "notion_client.api_endpoints.DataSourcesEndpoint.update",
    "نوتيون_كلينت_ابي_يندبوينتس_بيانات_ساورسيس_يندبوينت_ريتريف": "notion_client.api_endpoints.DataSourcesEndpoint.retrieve",
    "نوتيون_كلينت_ابي_يندبوينتس_بيانات_ساورسيس_يندبوينت_قائمة_تيمبلاتيس": "notion_client.api_endpoints.DataSourcesEndpoint.list_templates",
    "نوتيون_كلينت_ابي_يندبوينتس_بيانات_ساورسيس_يندبوينت_كويري": "notion_client.api_endpoints.DataSourcesEndpoint.query",
    "نوتيون_كلينت_ابي_يندبوينتس_داتاباسيس_يندبوينت": "notion_client.api_endpoints.DatabasesEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_داتاباسيس_يندبوينت_إنشاء": "notion_client.api_endpoints.DatabasesEndpoint.create",
    "نوتيون_كلينت_ابي_يندبوينتس_داتاباسيس_يندبوينت_حدّث": "notion_client.api_endpoints.DatabasesEndpoint.update",
    "نوتيون_كلينت_ابي_يندبوينتس_داتاباسيس_يندبوينت_ريتريف": "notion_client.api_endpoints.DatabasesEndpoint.retrieve",
    "نوتيون_كلينت_ابي_يندبوينتس_سيرتش_يندبوينت": "notion_client.api_endpoints.SearchEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_عروض_كويريس_يندبوينت": "notion_client.api_endpoints.ViewsQueriesEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_عروض_كويريس_يندبوينت_إنشاء": "notion_client.api_endpoints.ViewsQueriesEndpoint.create",
    "نوتيون_كلينت_ابي_يندبوينتس_عروض_كويريس_يندبوينت_احذف": "notion_client.api_endpoints.ViewsQueriesEndpoint.delete",
    "نوتيون_كلينت_ابي_يندبوينتس_عروض_كويريس_يندبوينت_ريسولتس": "notion_client.api_endpoints.ViewsQueriesEndpoint.results",
    "نوتيون_كلينت_ابي_يندبوينتس_عروض_يندبوينت": "notion_client.api_endpoints.ViewsEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_عروض_يندبوينت_إنشاء": "notion_client.api_endpoints.ViewsEndpoint.create",
    "نوتيون_كلينت_ابي_يندبوينتس_عروض_يندبوينت_احذف": "notion_client.api_endpoints.ViewsEndpoint.delete",
    "نوتيون_كلينت_ابي_يندبوينتس_عروض_يندبوينت_حدّث": "notion_client.api_endpoints.ViewsEndpoint.update",
    "نوتيون_كلينت_ابي_يندبوينتس_عروض_يندبوينت_ريتريف": "notion_client.api_endpoints.ViewsEndpoint.retrieve",
    "نوتيون_كلينت_ابي_يندبوينتس_عروض_يندبوينت_قائمة": "notion_client.api_endpoints.ViewsEndpoint.list",
    "نوتيون_كلينت_ابي_يندبوينتس_كوستوم_يموجيس_يندبوينت": "notion_client.api_endpoints.CustomEmojisEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_كوستوم_يموجيس_يندبوينت_قائمة": "notion_client.api_endpoints.CustomEmojisEndpoint.list",
    "نوتيون_كلينت_ابي_يندبوينتس_كومينتس_يندبوينت": "notion_client.api_endpoints.CommentsEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_كومينتس_يندبوينت_إنشاء": "notion_client.api_endpoints.CommentsEndpoint.create",
    "نوتيون_كلينت_ابي_يندبوينتس_كومينتس_يندبوينت_احذف": "notion_client.api_endpoints.CommentsEndpoint.delete",
    "نوتيون_كلينت_ابي_يندبوينتس_كومينتس_يندبوينت_حدّث": "notion_client.api_endpoints.CommentsEndpoint.update",
    "نوتيون_كلينت_ابي_يندبوينتس_كومينتس_يندبوينت_ريتريف": "notion_client.api_endpoints.CommentsEndpoint.retrieve",
    "نوتيون_كلينت_ابي_يندبوينتس_كومينتس_يندبوينت_قائمة": "notion_client.api_endpoints.CommentsEndpoint.list",
    "نوتيون_كلينت_ابي_يندبوينتس_ملف_وبلودس_يندبوينت": "notion_client.api_endpoints.FileUploadsEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_ملف_وبلودس_يندبوينت_إنشاء": "notion_client.api_endpoints.FileUploadsEndpoint.create",
    "نوتيون_كلينت_ابي_يندبوينتس_ملف_وبلودس_يندبوينت_ريتريف": "notion_client.api_endpoints.FileUploadsEndpoint.retrieve",
    "نوتيون_كلينت_ابي_يندبوينتس_ملف_وبلودس_يندبوينت_سيند": "notion_client.api_endpoints.FileUploadsEndpoint.send",
    "نوتيون_كلينت_ابي_يندبوينتس_ملف_وبلودس_يندبوينت_قائمة": "notion_client.api_endpoints.FileUploadsEndpoint.list",
    "نوتيون_كلينت_ابي_يندبوينتس_ملف_وبلودس_يندبوينت_كومبليت": "notion_client.api_endpoints.FileUploadsEndpoint.complete",
    "نوتيون_كلينت_ابي_يندبوينتس_وسيرس_يندبوينت": "notion_client.api_endpoints.UsersEndpoint",
    "نوتيون_كلينت_ابي_يندبوينتس_وسيرس_يندبوينت_ريتريف": "notion_client.api_endpoints.UsersEndpoint.retrieve",
    "نوتيون_كلينت_ابي_يندبوينتس_وسيرس_يندبوينت_قائمة": "notion_client.api_endpoints.UsersEndpoint.list",
    "نوتيون_كلينت_ابي_يندبوينتس_وسيرس_يندبوينت_مي": "notion_client.api_endpoints.UsersEndpoint.me",
    "نوتيون_كلينت_ابي_يندبوينتس_يندبوينت": "notion_client.api_endpoints.Endpoint",
    "نوتيون_كلينت_تسجيل_ماك_كونسول_لوجير": "notion_client.logging.make_console_logger",
    "نوتيون_كلينت_كلينت_أساس_كلينت": "notion_client.client.BaseClient",
    "نوتيون_كلينت_كلينت_أساس_كلينت_ريكويست": "notion_client.client.BaseClient.request",
    "نوتيون_كلينت_كلينت_إعادة_محاولة_خيارات": "notion_client.client.RetryOptions",
    "نوتيون_كلينت_كلينت_اسينك_كلينت": "notion_client.client.AsyncClient",
    "نوتيون_كلينت_كلينت_اسينك_كلينت_اكلوس": "notion_client.client.AsyncClient.aclose",
    "نوتيون_كلينت_كلينت_اسينك_كلينت_ريكويست": "notion_client.client.AsyncClient.request",
    "نوتيون_كلينت_كلينت_كلينت": "notion_client.client.Client",
    "نوتيون_كلينت_كلينت_كلينت_أغلق": "notion_client.client.Client.close",
    "نوتيون_كلينت_كلينت_كلينت_خيارات": "notion_client.client.ClientOptions",
    "نوتيون_كلينت_كلينت_كلينت_ريكويست": "notion_client.client.Client.request",
    "نوتيون_كلينت_هيلبيرس_اسينك_كرر_باجيناتيد_ابي": "notion_client.helpers.async_iterate_paginated_api",
    "نوتيون_كلينت_هيلبيرس_اسينك_كرر_بيانات_ساورك_تيمبلاتيس": "notion_client.helpers.async_iterate_data_source_templates",
    "نوتيون_كلينت_هيلبيرس_اسينك_كوليكت_باجيناتيد_ابي": "notion_client.helpers.async_collect_paginated_api",
    "نوتيون_كلينت_هيلبيرس_اسينك_كوليكت_بيانات_ساورك_تيمبلاتيس": "notion_client.helpers.async_collect_data_source_templates",
    "نوتيون_كلينت_هيلبيرس_بيك": "notion_client.helpers.pick",
    "نوتيون_كلينت_هيلبيرس_جلب_ورل": "notion_client.helpers.get_url",
    "نوتيون_كلينت_هيلبيرس_جلب_يد": "notion_client.helpers.get_id",
    "نوتيون_كلينت_هيلبيرس_كرر_باجيناتيد_ابي": "notion_client.helpers.iterate_paginated_api",
    "نوتيون_كلينت_هيلبيرس_كرر_بيانات_ساورك_تيمبلاتيس": "notion_client.helpers.iterate_data_source_templates",
    "نوتيون_كلينت_هيلبيرس_كوليكت_باجيناتيد_ابي": "notion_client.helpers.collect_paginated_api",
    "نوتيون_كلينت_هيلبيرس_كوليكت_بيانات_ساورك_تيمبلاتيس": "notion_client.helpers.collect_data_source_templates",
    "نوتيون_كلينت_هيلبيرس_هل_فول_باج": "notion_client.helpers.is_full_page",
    "نوتيون_كلينت_هيلبيرس_هل_فول_باج_ور_بيانات_ساورك": "notion_client.helpers.is_full_page_or_data_source",
    "نوتيون_كلينت_هيلبيرس_هل_فول_بلوك": "notion_client.helpers.is_full_block",
    "نوتيون_كلينت_هيلبيرس_هل_فول_بيانات_ساورك": "notion_client.helpers.is_full_data_source",
    "نوتيون_كلينت_هيلبيرس_هل_فول_داتاباس": "notion_client.helpers.is_full_database",
    "نوتيون_كلينت_هيلبيرس_هل_فول_عرض": "notion_client.helpers.is_full_view",
    "نوتيون_كلينت_هيلبيرس_هل_فول_كومينت": "notion_client.helpers.is_full_comment",
    "نوتيون_كلينت_هيلبيرس_هل_فول_وسير": "notion_client.helpers.is_full_user",
    "نوتيون_كلينت_هيلبيرس_هل_مينتيون_ريتش_نص_عنصر_ريسبونس": "notion_client.helpers.is_mention_rich_text_item_response",
    "نوتيون_كلينت_هيلبيرس_هل_نص_ريتش_نص_عنصر_ريسبونس": "notion_client.helpers.is_text_rich_text_item_response",
    "نوتيون_كلينت_هيلبيرس_هل_يكواتيون_ريتش_نص_عنصر_ريسبونس": "notion_client.helpers.is_equation_rich_text_item_response",
    "نوتيون_كلينت_هيلبيرس_يكستراكت_باج_يد": "notion_client.helpers.extract_page_id",
    "نوتيون_كلينت_هيلبيرس_يكستراكت_بلوك_يد": "notion_client.helpers.extract_block_id",
    "نوتيون_كلينت_هيلبيرس_يكستراكت_داتاباس_يد": "notion_client.helpers.extract_database_id",
    "نوتيون_كلينت_هيلبيرس_يكستراكت_نوتيون_يد": "notion_client.helpers.extract_notion_id",
    "نوتيون_كلينت_يرورس_API_خطأ_كود": "notion_client.errors.APIErrorCode",
    "نوتيون_كلينت_يرورس_API_ريسبونس_خطأ": "notion_client.errors.APIResponseError",
    "نوتيون_كلينت_يرورس_API_ريسبونس_خطأ_هل_ابي_ريسبونس_خطأ": "notion_client.errors.APIResponseError.is_api_response_error",
    "نوتيون_كلينت_يرورس_HTTP_ريسبونس_خطأ": "notion_client.errors.HTTPResponseError",
    "نوتيون_كلينت_يرورس_بويلد_ريكويست_خطأ": "notion_client.errors.build_request_error",
    "نوتيون_كلينت_يرورس_ريكويست_مهلة_خطأ": "notion_client.errors.RequestTimeoutError",
    "نوتيون_كلينت_يرورس_ريكويست_مهلة_خطأ_ريجيكت_بعد_مهلة": "notion_client.errors.RequestTimeoutError.reject_after_timeout",
    "نوتيون_كلينت_يرورس_ريكويست_مهلة_خطأ_هل_ريكويست_مهلة_خطأ": "notion_client.errors.RequestTimeoutError.is_request_timeout_error",
    "نوتيون_كلينت_يرورس_فاليدات_ريكويست_مسار": "notion_client.errors.validate_request_path",
    "نوتيون_كلينت_يرورس_كلينت_خطأ_كود": "notion_client.errors.ClientErrorCode",
    "نوتيون_كلينت_يرورس_نوتيون_كلينت_خطأ_أساس": "notion_client.errors.NotionClientErrorBase",
    "نوتيون_كلينت_يرورس_هل_نوتيون_كلينت_خطأ": "notion_client.errors.is_notion_client_error",
    "نوتيون_كلينت_يرورس_هل_هتب_ريسبونس_خطأ": "notion_client.errors.is_http_response_error",
    "نوتيون_كلينت_يرورس_ونكنون_HTTP_ريسبونس_خطأ": "notion_client.errors.UnknownHTTPResponseError",
    "نوتيون_كلينت_يرورس_ونكنون_HTTP_ريسبونس_خطأ_هل_ونكنون_هتب_ريسبونس_خطأ": "notion_client.errors.UnknownHTTPResponseError.is_unknown_http_response_error",
    "نوتيون_كلينت_يرورس_ينفاليد_مسار_باراميتير_خطأ": "notion_client.errors.InvalidPathParameterError",
    "نوتيون_كلينت_يرورس_ينفاليد_مسار_باراميتير_خطأ_هل_ينفاليد_مسار_باراميتير_خطأ": "notion_client.errors.InvalidPathParameterError.is_invalid_path_parameter_error",
}

NOTION_CLIENT_CONSTS = {
    "نوتيون_كلينت_MIN_VIEW_كولومن_WIDTH": "notion_client.MIN_VIEW_COLUMN_WIDTH",
    "نوتيون_كلينت_ابي_يندبوينتس_TYPE_تشيكينج": "notion_client.api_endpoints.TYPE_CHECKING",
    "نوتيون_كلينت_افتراضي_BASE_URL": "notion_client.DEFAULT_BASE_URL",
    "نوتيون_كلينت_افتراضي_MAX_RETRY_DELAY_MS": "notion_client.DEFAULT_MAX_RETRY_DELAY_MS",
    "نوتيون_كلينت_افتراضي_MAX_ريتريس": "notion_client.DEFAULT_MAX_RETRIES",
    "نوتيون_كلينت_افتراضي_مهلة_MS": "notion_client.DEFAULT_TIMEOUT_MS",
    "نوتيون_كلينت_افتراضي_ينيتيال_RETRY_DELAY_MS": "notion_client.DEFAULT_INITIAL_RETRY_DELAY_MS",
    "نوتيون_كلينت_كلينت_افتراضي_BASE_URL": "notion_client.client.DEFAULT_BASE_URL",
    "نوتيون_كلينت_كلينت_افتراضي_MAX_RETRY_DELAY_MS": "notion_client.client.DEFAULT_MAX_RETRY_DELAY_MS",
    "نوتيون_كلينت_كلينت_افتراضي_MAX_ريتريس": "notion_client.client.DEFAULT_MAX_RETRIES",
    "نوتيون_كلينت_كلينت_افتراضي_مهلة_MS": "notion_client.client.DEFAULT_TIMEOUT_MS",
    "نوتيون_كلينت_كلينت_افتراضي_ينيتيال_RETRY_DELAY_MS": "notion_client.client.DEFAULT_INITIAL_RETRY_DELAY_MS",
    "نوتيون_كلينت_كونستانتس_MIN_VIEW_كولومن_WIDTH": "notion_client.constants.MIN_VIEW_COLUMN_WIDTH",
    "نوتيون_كلينت_كونستانتس_افتراضي_BASE_URL": "notion_client.constants.DEFAULT_BASE_URL",
    "نوتيون_كلينت_كونستانتس_افتراضي_MAX_RETRY_DELAY_MS": "notion_client.constants.DEFAULT_MAX_RETRY_DELAY_MS",
    "نوتيون_كلينت_كونستانتس_افتراضي_MAX_ريتريس": "notion_client.constants.DEFAULT_MAX_RETRIES",
    "نوتيون_كلينت_كونستانتس_افتراضي_مهلة_MS": "notion_client.constants.DEFAULT_TIMEOUT_MS",
    "نوتيون_كلينت_كونستانتس_افتراضي_ينيتيال_RETRY_DELAY_MS": "notion_client.constants.DEFAULT_INITIAL_RETRY_DELAY_MS",
}

IMPORT_MODULES = ['notion_client', 'notion_client.api_endpoints', 'notion_client.client', 'notion_client.constants', 'notion_client.errors', 'notion_client.helpers', 'notion_client.logging']
IMPORT_CHECK = r"(?<![\w.])(?:notion_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOTION_CLIENT_HELP = [
    "# notion_client - مكتبة notion_client للغة APL",
]

_NOTION_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _notion_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOTION_CLIENT_CONSTS:
        return NOTION_CLIENT_CONSTS[word]
    if word in NOTION_CLIENT_FUNCS:
        return NOTION_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOTION_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOTION_CLIENT_TOKEN.sub(_notion_client_replace, text)
