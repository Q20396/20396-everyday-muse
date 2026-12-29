# Seeed reTerminal E1002 刷 ESPHome（2026-12-30实测）

7.3寸彩色墨水屏 800x480，ESP32-S3，无背光/前光（晚上要开灯，下次换屏提醒客户买带前光的，如 LILYGO T5 S3 Pro 4.7寸；Seeed E系列全无前光）。
只放家庭/孩子简报，绝不放主人私人信息。

## 刷机
1. 先配网绑 SenseCraft HMI 确认硬件在线（可选）。
2. 编 ESPHome 固件：venv 装 esphome，YAML 要点 board esp32-s3-devkitc-1 / esp-idf，spi clk GPIO7 mosi GPIO9，display epaper_spi model Seeed-reTerminal-E1002，update_interval 1d（彩屏全刷25-30秒闪烁伤眼，绝不频繁刷）。
3. compile 出 firmware.factory.bin，传到客户电脑。
4. Chrome 打开 web.esphome.io，Connect 选 USB Serial 口，Install 选 factory bin，擦除安装别拔线。
5. 重启屏显内容即通。底层接管完成，之后 OTA 更新。

## 待配（回客户家）
改家里 Wi-Fi SSID、中文简报、自动拉图、深睡定时唤醒。未实测前不许诺自动。
