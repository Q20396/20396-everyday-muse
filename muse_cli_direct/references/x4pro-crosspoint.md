# 阅星瞳 X4 Pro 刷 CrossPoint（2026-12-30 实测）

适用：中国版 X4 Pro（ESP32-S3），刷 CrossPoint 做家庭简报屏。实测通：刷机 + Wi-Fi 推送图片显示。

## 刷机
1. 先官方激活并 OTA 到最新 Licorice OS（实测 26120902），否则卡刷可能不认。
2. 固件用 x4pro 版，如 crosspoint-2.1.0-x4pro.bin；不要用 x3-x4 版（ESP32-C3，不通用）。下载后核 SHA256。
3. 改名 update.bin 放 microSD 根目录。没读卡器：设备进 USB 模式，磁吸探针线连电脑，盘名 NO NAME，把 update.bin 拷到根目录，推出再拔线。
4. 关机/休眠屏（快速开始二维码屏）下，插电源，按住电源+往上（左侧键）约5秒，进「卡刷固件」。
5. 核对文件 update.bin 后点「开始刷写」，别拔线别关机。刷完自动重启进 CrossPoint 英文主页（Browse Files / Library / File Transfer / Settings）。
6. 按键：右侧上=电源（按半秒关机/休眠，再按唤醒桌面），左侧=往上，右侧下=往下，顶部小孔=复位。

## Wi-Fi 推送简报图
1. Settings 连 Wi-Fi（2.4GHz；手机热点也行，实测 iphoneU 热点通）。
2. 主页 File Transfer → Join a Network，屏幕显示 IP（如 172.20.10.4）和 crosspoint.local。
3. 电脑必须和设备同一网络（同一 Wi-Fi/同一热点），浏览器开该 IP → File Manager → Upload。
4. 简报图做 480×800 BMP 上传根目录；设备退出 File Transfer → Browse Files 点图片显示。实测 briefing-test.bmp 显示正常。
5. 注意：File Transfer 页开着才有 web 服务；上传页无密码，只在可信网络开，用完退出。

## 边界
- 刷机可能失去官方保修，先跟客户说清再刷。
- 横屏冰箱简报：图片按横屏方向做（旋转90度），磁吸固定；不常供电时定时唤醒拉图后深睡，频率客户定。
- 屏上不放客户本人私人信息，只放家庭/孩子内容（客户规则）。

## 中文界面
CrossPoint 2.1.0 x4pro 实测 Settings 里没有中文选项（界面英文，中文内容/简报图正常显示）。
客户需要中文界面：刷 ChinesePoint（CrossPoint 分支，X4 Pro 已测试，中文阅读/查词/生词），GitHub pngjaico/ChinesePoint，刷前备份、核对 Tested 设备表。客户不需要就不刷，简报图中文即可。
