# 超极简翻译 translate-tool

极简 Linux 截图翻译：框选屏幕文字，OCR 识别后翻译，译文盖回原图位置。

![演示](docs/demo.png)

## 功能

- **Alt+W** 截图翻译（译文覆盖原图，逐行对齐、统一字号）
- **Alt+D** 划词翻译
- 目标语种可切换（中/繁/英/日/韩/法/德/西/俄），记住选择
- **本地 / 云端**双模式切换：
  - 本地：任意 OpenAI 兼容接口（如 llama.cpp），免费离线
  - 云端：任意 OpenAI 兼容 API（如 DeepSeek），窗口内「接入设置」填地址/模型/key
- 整屏一次请求翻译，保留上下文；失败自动重试、逐行补译
- OCR：RapidOCR (PP-OCRv6 small)，失败自动回退 Tesseract

## 环境

- Linux + GNOME Wayland（快捷键走 GNOME 自定义快捷键）
- Python 3 + PyGObject (GTK4)、pycairo、gnome-screenshot
- RapidOCR 独立 venv（见 install.sh），或系统 tesseract + 语言包

## 安装

```bash
./install.sh
```

脚本会：建 OCR venv、装程序到 `~/.local/bin/`、绑定 Alt+W / Alt+D。

## 配置

`~/.config/translate-tool/config.ini`，本地与云端各一段，接口地址/模型/key 都可改，不写死。云端 key 只存本地该文件（权限 600）。

## License

MIT
