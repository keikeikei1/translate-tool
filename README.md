# 超极简翻译 translate-tool

极简 Linux 截图翻译：框选屏幕文字，OCR 识别后翻译，译文盖回原图位置。

![演示](docs/demo.png)

## 功能

- **Alt+W** 截图翻译（译文覆盖原图，逐行对齐、统一字号；横向标签栏自动拆分逐个对位，异常框高不放大字号；取消截图静默退出）
- **Alt+D** 划词翻译
- 目标语种可切换（中/繁/英/日/韩/法/德/西/俄），记住选择
- **本地 / 云端**双模式切换：
  - 本地：任意 OpenAI 兼容接口（如 llama.cpp），免费离线，服务没开会自动拉起 llama-server，自动读当前加载的模型
  - 云端：任意 OpenAI 兼容 API（如 DeepSeek），窗口内「接入设置」填地址/模型/key；余额不足/限流/鉴权错误会分别提示
- 整屏一次请求翻译，保留上下文；失败逐行补译；超时不盲目重试
- 复制译文 / 复制原文（含纯数字行）/ 保存翻译截图（翻译中禁用，防存半成品）
- OCR：RapidOCR (PP-OCRv6 small)，失败自动回退 Tesseract；无缓存、无历史记录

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

PolyForm Noncommercial 1.0.0（不允许商用）
