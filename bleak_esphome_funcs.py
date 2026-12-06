"""مولّد تلقائياً — مكتبة bleak_esphome لـ APL.

مكتبة bleak_esphome للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bleak_esphome، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLEAK_ESPHOME_FUNCS = {
    "بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك": "bleak_esphome.backend.device.ESPHomeBluetoothDevice",
    "بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_تراك_كلينت": "bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_track_client",
    "بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_حدّث_بل_كونيكتيون_ليميتس": "bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_update_ble_connection_limits",
    "بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_سوبسكريب_كونيكتيون_سلوتس": "bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_subscribe_connection_slots",
    "بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_ضبط_ونافيلابل": "bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_set_unavailable",
    "بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_نوت_كونيكت_ريسبونس": "bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_note_connect_response",
    "بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_نوت_كونيكت_مهلة": "bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_note_connect_timeout",
    "بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_ونتراك_كلينت": "bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_untrack_client",
    "بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_انتظار_فور_بل_كونيكتيونس_فري": "bleak_esphome.backend.device.ESPHomeBluetoothDevice.wait_for_ble_connections_free",
    "بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة": "bleak_esphome.backend.cache.ESPHomeBluetoothCache",
    "بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة_امسح_جات_سيرفيسيس_ذاكرة_مؤقتة": "bleak_esphome.backend.cache.ESPHomeBluetoothCache.clear_gatt_services_cache",
    "بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة_امسح_جات_متو_ذاكرة_مؤقتة": "bleak_esphome.backend.cache.ESPHomeBluetoothCache.clear_gatt_mtu_cache",
    "بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة_جلب_جات_سيرفيسيس_ذاكرة_مؤقتة": "bleak_esphome.backend.cache.ESPHomeBluetoothCache.get_gatt_services_cache",
    "بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة_جلب_جات_متو_ذاكرة_مؤقتة": "bleak_esphome.backend.cache.ESPHomeBluetoothCache.get_gatt_mtu_cache",
    "بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة_ضبط_جات_سيرفيسيس_ذاكرة_مؤقتة": "bleak_esphome.backend.cache.ESPHomeBluetoothCache.set_gatt_services_cache",
    "بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة_ضبط_جات_متو_ذاكرة_مؤقتة": "bleak_esphome.backend.cache.ESPHomeBluetoothCache.set_gatt_mtu_cache",
    "بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير": "bleak_esphome.backend.scanner.ESPHomeScanner",
    "بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_اسينك_حدّث_سكانير_حالة": "bleak_esphome.backend.scanner.ESPHomeScanner.async_update_scanner_state",
    "بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_اسينك_ريكويست_اكتيف_نافذة": "bleak_esphome.backend.scanner.ESPHomeScanner.async_request_active_window",
    "بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_اسينك_سيتوب": "bleak_esphome.backend.scanner.ESPHomeScanner.async_setup",
    "بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_اسينك_ضبط_سكانينج_نمط": "bleak_esphome.backend.scanner.ESPHomeScanner.async_set_scanning_mode",
    "بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_اسينك_عند_ادفيرتيسيمينت": "bleak_esphome.backend.scanner.ESPHomeScanner.async_on_advertisement",
    "بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_اسينك_عند_راو_ادفيرتيسيمينتس": "bleak_esphome.backend.scanner.ESPHomeScanner.async_on_raw_advertisements",
    "بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_جلب_الوكاتيونس": "bleak_esphome.backend.scanner.ESPHomeScanner.get_allocations",
    "بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_ضبط_بلويتوث_ديفيك": "bleak_esphome.backend.scanner.ESPHomeScanner.set_bluetooth_device",
    "بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_ضبط_ريسوبسكريب_ادفيرتيسيمينتس": "bleak_esphome.backend.scanner.ESPHomeScanner.set_resubscribe_advertisements",
    "بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_ضبط_كلينت": "bleak_esphome.backend.scanner.ESPHomeScanner.set_client",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت": "bleak_esphome.backend.client.ESPHomeClient",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_إيقاف_نوتيفي": "bleak_esphome.backend.client.ESPHomeClient.stop_notify",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_اقرأ_جات_حرف": "bleak_esphome.backend.client.ESPHomeClient.read_gatt_char",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_اقرأ_جات_ديسكريبتور": "bleak_esphome.backend.client.ESPHomeClient.read_gatt_descriptor",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_اكتب_جات_حرف": "bleak_esphome.backend.client.ESPHomeClient.write_gatt_char",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_اكتب_جات_ديسكريبتور": "bleak_esphome.backend.client.ESPHomeClient.write_gatt_descriptor",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_امسح_ذاكرة_مؤقتة": "bleak_esphome.backend.client.ESPHomeClient.clear_cache",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_بدء_نوتيفي": "bleak_esphome.backend.client.ESPHomeClient.start_notify",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_بيانات": "bleak_esphome.backend.client.ESPHomeClientData",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_ديسكونيكت": "bleak_esphome.backend.client.ESPHomeClient.disconnect",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_زوج": "bleak_esphome.backend.client.ESPHomeClient.pair",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_ضبط_كونيكتيون_بارامس": "bleak_esphome.backend.client.ESPHomeClient.set_connection_params",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_كونيكت": "bleak_esphome.backend.client.ESPHomeClient.connect",
    "بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_ونبير": "bleak_esphome.backend.client.ESPHomeClient.unpair",
    "بليك_يسفوم_باكيند_كلينت_ابي_خطأ_اس_بليك_خطأ": "bleak_esphome.backend.client.api_error_as_bleak_error",
    "بليك_يسفوم_كونيكت_كونيكت_سكانير": "bleak_esphome.connect.connect_scanner",
    "بليك_يسفوم_كونيكتيون_ماناجير_API_كونيكتيون_ماناجير": "bleak_esphome.connection_manager.APIConnectionManager",
    "بليك_يسفوم_كونيكتيون_ماناجير_API_كونيكتيون_ماناجير_إيقاف": "bleak_esphome.connection_manager.APIConnectionManager.stop",
    "بليك_يسفوم_كونيكتيون_ماناجير_API_كونيكتيون_ماناجير_بدء": "bleak_esphome.connection_manager.APIConnectionManager.start",
    "بليك_يسفوم_كونيكتيون_ماناجير_ESP_هوم_بدء_ابورتيد": "bleak_esphome.connection_manager.ESPHomeStartAborted",
    "بليك_يسفوم_كونيكتيون_ماناجير_ESP_هوم_ديفيك_إعداد": "bleak_esphome.connection_manager.ESPHomeDeviceConfig",
}

BLEAK_ESPHOME_CONSTS = {
    "بليك_يسفوم_باكيند_ديفيك_MAX_تراكيد_ونانسويريد_كونيكتس": "bleak_esphome.backend.device.MAX_TRACKED_UNANSWERED_CONNECTS",
    "بليك_يسفوم_باكيند_ديفيك_TYPE_تشيكينج": "bleak_esphome.backend.device.TYPE_CHECKING",
    "بليك_يسفوم_باكيند_ذاكرة_مؤقتة_MAX_مخزّن_سيرفيسيس": "bleak_esphome.backend.cache.MAX_CACHED_SERVICES",
    "بليك_يسفوم_باكيند_ذاكرة_مؤقتة_TYPE_تشيكينج": "bleak_esphome.backend.cache.TYPE_CHECKING",
    "بليك_يسفوم_باكيند_سكانير_TYPE_تشيكينج": "bleak_esphome.backend.scanner.TYPE_CHECKING",
    "بليك_يسفوم_باكيند_كلينت_CCCD_UUID": "bleak_esphome.backend.client.CCCD_UUID",
    "بليك_يسفوم_باكيند_كلينت_CCCD_نوتيفي_BYTES": "bleak_esphome.backend.client.CCCD_NOTIFY_BYTES",
    "بليك_يسفوم_باكيند_كلينت_CCCD_ينديكات_BYTES": "bleak_esphome.backend.client.CCCD_INDICATE_BYTES",
    "بليك_يسفوم_باكيند_كلينت_GATT_READ_مهلة": "bleak_esphome.backend.client.GATT_READ_TIMEOUT",
    "بليك_يسفوم_باكيند_كلينت_GATT_نوتيفي_مهلة": "bleak_esphome.backend.client.GATT_NOTIFY_TIMEOUT",
    "بليك_يسفوم_باكيند_كلينت_GATT_هيدير_SIZE": "bleak_esphome.backend.client.GATT_HEADER_SIZE",
    "بليك_يسفوم_باكيند_كلينت_TYPE_تشيكينج": "bleak_esphome.backend.client.TYPE_CHECKING",
    "بليك_يسفوم_باكيند_كلينت_افتراضي_MAX_WRITE_ويثاوت_ريسبونس": "bleak_esphome.backend.client.DEFAULT_MAX_WRITE_WITHOUT_RESPONSE",
    "بليك_يسفوم_باكيند_كلينت_افتراضي_MTU": "bleak_esphome.backend.client.DEFAULT_MTU",
    "بليك_يسفوم_باكيند_كلينت_افتراضي_مهلة": "bleak_esphome.backend.client.DEFAULT_TIMEOUT",
    "بليك_يسفوم_باكيند_كلينت_ديسكونيكت_مهلة": "bleak_esphome.backend.client.DISCONNECT_TIMEOUT",
    "بليك_يسفوم_باكيند_كلينت_كونيكت_FREE_SLOT_مهلة": "bleak_esphome.backend.client.CONNECT_FREE_SLOT_TIMEOUT",
    "بليك_يسفوم_باكيند_كلينت_كونيكت_مهلة_WARN_ثريشولد": "bleak_esphome.backend.client.CONNECT_TIMEOUT_WARN_THRESHOLD",
    "بليك_يسفوم_باكيند_كلينت_كونيكت_مهلة_WARN_كرر_محاولات": "bleak_esphome.backend.client.CONNECT_TIMEOUT_WARN_REPEAT_ATTEMPTS",
    "بليك_يسفوم_كونيكت_TYPE_تشيكينج": "bleak_esphome.connect.TYPE_CHECKING",
    "بليك_يسفوم_كونيكتيون_ماناجير_TYPE_تشيكينج": "bleak_esphome.connection_manager.TYPE_CHECKING",
}

IMPORT_MODULES = ['bleak_esphome', 'bleak_esphome.backend.cache', 'bleak_esphome.backend.client', 'bleak_esphome.backend.device', 'bleak_esphome.backend.scanner', 'bleak_esphome.connect', 'bleak_esphome.connection_manager']
IMPORT_CHECK = r"(?<![\w.])(?:bleak_esphome)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLEAK_ESPHOME_HELP = [
    "# bleak_esphome - مكتبة bleak_esphome للغة APL",
]

_BLEAK_ESPHOME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bleak_esphome_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLEAK_ESPHOME_CONSTS:
        return BLEAK_ESPHOME_CONSTS[word]
    if word in BLEAK_ESPHOME_FUNCS:
        return BLEAK_ESPHOME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLEAK_ESPHOME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLEAK_ESPHOME_TOKEN.sub(_bleak_esphome_replace, text)
