#!/bin/bash
# translate-tool 安装:OCR venv + 程序 + GNOME 快捷键
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"

# OCR 环境(RapidOCR 需要 onnxruntime,单独 venv 隔离)
if [ ! -x ~/.local/opt/ocr-venv/bin/python ]; then
  command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
  uv python install 3.12
  uv venv --python 3.12 ~/.local/opt/ocr-venv
  uv pip install --python ~/.local/opt/ocr-venv/bin/python rapidocr onnxruntime
fi
cp "$DIR/ocr_helper.py" ~/.local/opt/ocr-venv/ocr_helper.py

mkdir -p ~/.local/bin
cp "$DIR/translate-tool" ~/.local/bin/translate-tool
chmod +x ~/.local/bin/translate-tool

# GNOME 自定义快捷键 Alt+W / Alt+D(保留已有)
python3 - <<'PY'
import subprocess, ast
def get(k):
    return subprocess.run(["gsettings","get","org.gnome.settings-daemon.plugins.media-keys",k],
                          capture_output=True,text=True).stdout.strip()
def setv(k,v):
    subprocess.run(["gsettings","set","org.gnome.settings-daemon.plugins.media-keys",k,v])
cur = ast.literal_eval(get("custom-keybindings")) if get("custom-keybindings") not in ("@as []","[]") else []
base = "/org/gnome/settings-daemon/plugins/media-keys/custom-keybindings/"
for name, cmd, key in [("tt-shot","translate-tool shot","<Alt>w"),("tt-text","translate-tool text","<Alt>d")]:
    path = base + name + "/"
    if path not in cur: cur.append(path)
    for k,v in [("name",name),("command",cmd),("binding",key)]:
        subprocess.run(["gsettings","set","org.gnome.settings-daemon.plugins.media-keys.custom-keybinding:"+path,k,v])
setv("custom-keybindings", str(cur))
print("快捷键已绑定 Alt+W / Alt+D")
PY
echo "安装完成。本地模式需 OpenAI 兼容服务(如 llama.cpp 127.0.0.1:8080),或在窗口里切云端填 key。"
