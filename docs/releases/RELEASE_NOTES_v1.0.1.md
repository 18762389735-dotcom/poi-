# POICollector v1.0.1

修复高德 POI 类型代码前导 0 丢失，以及 Windows 打包版启动时 Qt DLL 冲突的问题。

## 主要修复

- 所有高德 POI typecode 统一作为字符串处理，并在提交 API 前规范为 6 位代码。
- 修复 `010000`、`050118`、`080503`、`100000`、`140100`、`170400` 等类型代码。
- 修复 PySide6 / QtWidgets 在 PyInstaller EXE 中无法加载的问题。
- 排除与 Qt ABI 不兼容的 Poppler ICU DLL，避免启动时报 `DLL load failed`。

## 下载与运行

在本 Release 的 Assets 中直接下载 `POICollector.exe`，无需安装 Python，双击即可运行。

需要自行申请高德 Web 服务 API Key。项目仅供个人学习和科研使用，请遵守高德服务条款、接口配额及适用法律法规。

## 文件校验

`POICollector.exe`

SHA-256：`07689F50DBB17815192DF1EBBE06B3BB05E70A41BCD0ADC6A6724177516B4E52`
