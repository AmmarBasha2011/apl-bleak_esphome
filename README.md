# مكتبة bleak_esphome للغة APL

مكتبة bleak_esphome للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bleak_esphome`.

## التثبيت

```
عمار مكتبة تحميل bleak_esphome
```

أو من داخل مشروعك:

```apl
استورد bleak_esphome
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bleak_esphome`، فلازم تكون متسطبة:

```
pip install bleak-esphome
```

## الكلمات اللي بتضيفها

**69 عنصراً عربياً** (الدوال: 48، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك` | `bleak_esphome.backend.device.ESPHomeBluetoothDevice` | دالة |
| `بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_تراك_كلينت` | `bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_track_client` | دالة |
| `بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_حدّث_بل_كونيكتيون_ليميتس` | `bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_update_ble_connection_limits` | دالة |
| `بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_سوبسكريب_كونيكتيون_سلوتس` | `bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_subscribe_connection_slots` | دالة |
| `بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_ضبط_ونافيلابل` | `bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_set_unavailable` | دالة |
| `بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_نوت_كونيكت_ريسبونس` | `bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_note_connect_response` | دالة |
| `بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_نوت_كونيكت_مهلة` | `bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_note_connect_timeout` | دالة |
| `بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_اسينك_ونتراك_كلينت` | `bleak_esphome.backend.device.ESPHomeBluetoothDevice.async_untrack_client` | دالة |
| `بليك_يسفوم_باكيند_ديفيك_ESP_هوم_بلويتوث_ديفيك_انتظار_فور_بل_كونيكتيونس_فري` | `bleak_esphome.backend.device.ESPHomeBluetoothDevice.wait_for_ble_connections_free` | دالة |
| `بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة` | `bleak_esphome.backend.cache.ESPHomeBluetoothCache` | دالة |
| `بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة_امسح_جات_سيرفيسيس_ذاكرة_مؤقتة` | `bleak_esphome.backend.cache.ESPHomeBluetoothCache.clear_gatt_services_cache` | دالة |
| `بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة_امسح_جات_متو_ذاكرة_مؤقتة` | `bleak_esphome.backend.cache.ESPHomeBluetoothCache.clear_gatt_mtu_cache` | دالة |
| `بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة_جلب_جات_سيرفيسيس_ذاكرة_مؤقتة` | `bleak_esphome.backend.cache.ESPHomeBluetoothCache.get_gatt_services_cache` | دالة |
| `بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة_جلب_جات_متو_ذاكرة_مؤقتة` | `bleak_esphome.backend.cache.ESPHomeBluetoothCache.get_gatt_mtu_cache` | دالة |
| `بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة_ضبط_جات_سيرفيسيس_ذاكرة_مؤقتة` | `bleak_esphome.backend.cache.ESPHomeBluetoothCache.set_gatt_services_cache` | دالة |
| `بليك_يسفوم_باكيند_ذاكرة_مؤقتة_ESP_هوم_بلويتوث_ذاكرة_مؤقتة_ضبط_جات_متو_ذاكرة_مؤقتة` | `bleak_esphome.backend.cache.ESPHomeBluetoothCache.set_gatt_mtu_cache` | دالة |
| `بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير` | `bleak_esphome.backend.scanner.ESPHomeScanner` | دالة |
| `بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_اسينك_حدّث_سكانير_حالة` | `bleak_esphome.backend.scanner.ESPHomeScanner.async_update_scanner_state` | دالة |
| `بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_اسينك_ريكويست_اكتيف_نافذة` | `bleak_esphome.backend.scanner.ESPHomeScanner.async_request_active_window` | دالة |
| `بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_اسينك_سيتوب` | `bleak_esphome.backend.scanner.ESPHomeScanner.async_setup` | دالة |
| `بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_اسينك_ضبط_سكانينج_نمط` | `bleak_esphome.backend.scanner.ESPHomeScanner.async_set_scanning_mode` | دالة |
| `بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_اسينك_عند_ادفيرتيسيمينت` | `bleak_esphome.backend.scanner.ESPHomeScanner.async_on_advertisement` | دالة |
| `بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_اسينك_عند_راو_ادفيرتيسيمينتس` | `bleak_esphome.backend.scanner.ESPHomeScanner.async_on_raw_advertisements` | دالة |
| `بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_جلب_الوكاتيونس` | `bleak_esphome.backend.scanner.ESPHomeScanner.get_allocations` | دالة |
| `بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_ضبط_بلويتوث_ديفيك` | `bleak_esphome.backend.scanner.ESPHomeScanner.set_bluetooth_device` | دالة |
| `بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_ضبط_ريسوبسكريب_ادفيرتيسيمينتس` | `bleak_esphome.backend.scanner.ESPHomeScanner.set_resubscribe_advertisements` | دالة |
| `بليك_يسفوم_باكيند_سكانير_ESP_هوم_سكانير_ضبط_كلينت` | `bleak_esphome.backend.scanner.ESPHomeScanner.set_client` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت` | `bleak_esphome.backend.client.ESPHomeClient` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_إيقاف_نوتيفي` | `bleak_esphome.backend.client.ESPHomeClient.stop_notify` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_اقرأ_جات_حرف` | `bleak_esphome.backend.client.ESPHomeClient.read_gatt_char` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_اقرأ_جات_ديسكريبتور` | `bleak_esphome.backend.client.ESPHomeClient.read_gatt_descriptor` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_اكتب_جات_حرف` | `bleak_esphome.backend.client.ESPHomeClient.write_gatt_char` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_اكتب_جات_ديسكريبتور` | `bleak_esphome.backend.client.ESPHomeClient.write_gatt_descriptor` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_امسح_ذاكرة_مؤقتة` | `bleak_esphome.backend.client.ESPHomeClient.clear_cache` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_بدء_نوتيفي` | `bleak_esphome.backend.client.ESPHomeClient.start_notify` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_بيانات` | `bleak_esphome.backend.client.ESPHomeClientData` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_ديسكونيكت` | `bleak_esphome.backend.client.ESPHomeClient.disconnect` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_زوج` | `bleak_esphome.backend.client.ESPHomeClient.pair` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_ضبط_كونيكتيون_بارامس` | `bleak_esphome.backend.client.ESPHomeClient.set_connection_params` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_كونيكت` | `bleak_esphome.backend.client.ESPHomeClient.connect` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ESP_هوم_كلينت_ونبير` | `bleak_esphome.backend.client.ESPHomeClient.unpair` | دالة |
| `بليك_يسفوم_باكيند_كلينت_ابي_خطأ_اس_بليك_خطأ` | `bleak_esphome.backend.client.api_error_as_bleak_error` | دالة |
| `بليك_يسفوم_كونيكت_كونيكت_سكانير` | `bleak_esphome.connect.connect_scanner` | دالة |
| `بليك_يسفوم_كونيكتيون_ماناجير_API_كونيكتيون_ماناجير` | `bleak_esphome.connection_manager.APIConnectionManager` | دالة |
| `بليك_يسفوم_كونيكتيون_ماناجير_API_كونيكتيون_ماناجير_إيقاف` | `bleak_esphome.connection_manager.APIConnectionManager.stop` | دالة |
| `بليك_يسفوم_كونيكتيون_ماناجير_API_كونيكتيون_ماناجير_بدء` | `bleak_esphome.connection_manager.APIConnectionManager.start` | دالة |
| `بليك_يسفوم_كونيكتيون_ماناجير_ESP_هوم_بدء_ابورتيد` | `bleak_esphome.connection_manager.ESPHomeStartAborted` | دالة |
| `بليك_يسفوم_كونيكتيون_ماناجير_ESP_هوم_ديفيك_إعداد` | `bleak_esphome.connection_manager.ESPHomeDeviceConfig` | دالة |
| `بليك_يسفوم_باكيند_ديفيك_MAX_تراكيد_ونانسويريد_كونيكتس` | `bleak_esphome.backend.device.MAX_TRACKED_UNANSWERED_CONNECTS` | ثابت |
| `بليك_يسفوم_باكيند_ديفيك_TYPE_تشيكينج` | `bleak_esphome.backend.device.TYPE_CHECKING` | ثابت |
| `بليك_يسفوم_باكيند_ذاكرة_مؤقتة_MAX_مخزّن_سيرفيسيس` | `bleak_esphome.backend.cache.MAX_CACHED_SERVICES` | ثابت |
| `بليك_يسفوم_باكيند_ذاكرة_مؤقتة_TYPE_تشيكينج` | `bleak_esphome.backend.cache.TYPE_CHECKING` | ثابت |
| `بليك_يسفوم_باكيند_سكانير_TYPE_تشيكينج` | `bleak_esphome.backend.scanner.TYPE_CHECKING` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_CCCD_UUID` | `bleak_esphome.backend.client.CCCD_UUID` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_CCCD_نوتيفي_BYTES` | `bleak_esphome.backend.client.CCCD_NOTIFY_BYTES` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_CCCD_ينديكات_BYTES` | `bleak_esphome.backend.client.CCCD_INDICATE_BYTES` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_GATT_READ_مهلة` | `bleak_esphome.backend.client.GATT_READ_TIMEOUT` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_GATT_نوتيفي_مهلة` | `bleak_esphome.backend.client.GATT_NOTIFY_TIMEOUT` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_GATT_هيدير_SIZE` | `bleak_esphome.backend.client.GATT_HEADER_SIZE` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_TYPE_تشيكينج` | `bleak_esphome.backend.client.TYPE_CHECKING` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_افتراضي_MAX_WRITE_ويثاوت_ريسبونس` | `bleak_esphome.backend.client.DEFAULT_MAX_WRITE_WITHOUT_RESPONSE` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_افتراضي_MTU` | `bleak_esphome.backend.client.DEFAULT_MTU` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_افتراضي_مهلة` | `bleak_esphome.backend.client.DEFAULT_TIMEOUT` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_ديسكونيكت_مهلة` | `bleak_esphome.backend.client.DISCONNECT_TIMEOUT` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_كونيكت_FREE_SLOT_مهلة` | `bleak_esphome.backend.client.CONNECT_FREE_SLOT_TIMEOUT` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_كونيكت_مهلة_WARN_ثريشولد` | `bleak_esphome.backend.client.CONNECT_TIMEOUT_WARN_THRESHOLD` | ثابت |
| `بليك_يسفوم_باكيند_كلينت_كونيكت_مهلة_WARN_كرر_محاولات` | `bleak_esphome.backend.client.CONNECT_TIMEOUT_WARN_REPEAT_ATTEMPTS` | ثابت |
| `بليك_يسفوم_كونيكت_TYPE_تشيكينج` | `bleak_esphome.connect.TYPE_CHECKING` | ثابت |
| `بليك_يسفوم_كونيكتيون_ماناجير_TYPE_تشيكينج` | `bleak_esphome.connection_manager.TYPE_CHECKING` | ثابت |
