#!/usr/bin/env bash
# ============================================================================
# dev.sh — 一键启动 nanobot gateway + WebUI dev server
#
# 用法:
#   ./dev.sh              启动 gateway + webui dev server (默认)
#   ./dev.sh gateway      仅启动 gateway
#   ./dev.sh webui        仅启动 webui dev server
#   ./dev.sh build        构建 webui 生产资源到 nanobot/web/dist
#   ./dev.sh install      安装/更新所有依赖
#
# 所有依赖仅安装在项目目录内 (.venv/ 和 webui/node_modules/)，
# 不会污染系统环境。
# ============================================================================
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
VENV_DIR="$ROOT_DIR/.venv"
WEBUI_DIR="$ROOT_DIR/webui"

# 颜色输出
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

info()  { echo -e "${CYAN}[INFO]${NC} $*"; }
ok()    { echo -e "${GREEN}[OK]${NC} $*"; }
warn()  { echo -e "${YELLOW}[WARN]${NC} $*"; }
fail()  { echo -e "${RED}[ERROR]${NC} $*" >&2; exit 1; }

# ---- Python 虚拟环境检查 ----
ensure_venv() {
    if [ ! -f "$VENV_DIR/bin/python" ]; then
        info "未检测到 Python 虚拟环境，正在创建 .venv ..."
        # 尝试找到 Python 3.11+
        local py=""
        for candidate in python3.14 python3.13 python3.12 python3.11 python3; do
            if command -v "$candidate" &>/dev/null; then
                local ver
                ver="$("$candidate" --version 2>&1 | grep -oE '[0-9]+\.[0-9]+')"
                local major minor
                major="$(echo "$ver" | cut -d. -f1)"
                minor="$(echo "$ver" | cut -d. -f2)"
                if [ "$major" -ge 3 ] && [ "$minor" -ge 11 ]; then
                    py="$candidate"
                    break
                fi
            fi
        done
        if [ -z "$py" ]; then
            fail "需要 Python >= 3.11，但系统未找到。请安装后重试。"
        fi
        "$py" -m venv "$VENV_DIR"
        ok "虚拟环境创建完成 ($("$VENV_DIR/bin/python" --version))"
    fi
}

# ---- 安装 Python 依赖 ----
ensure_python_deps() {
    ensure_venv
    if ! "$VENV_DIR/bin/python" -c "import nanobot" &>/dev/null; then
        info "安装 Python 依赖 (pip install -e .) ..."
        "$VENV_DIR/bin/pip" install -e "$ROOT_DIR" --quiet
        ok "Python 依赖安装完成"
    fi
}

# ---- 安装 WebUI 依赖 ----
ensure_webui_deps() {
    if [ ! -d "$WEBUI_DIR/node_modules" ]; then
        info "安装 WebUI 前端依赖 (npm install) ..."
        if ! command -v npm &>/dev/null; then
            fail "需要 Node.js/npm，但系统未找到。请安装 Node.js >= 18。"
        fi
        (cd "$WEBUI_DIR" && npm install --no-fund --no-audit)
        ok "前端依赖安装完成"
    fi
}

# ---- 确保 websocket 通道已启用 ----
ensure_websocket_config() {
    local config_dir="$HOME/.nanobot"
    local config_file="$config_dir/config.json"

    if [ ! -f "$config_file" ]; then
        warn "未找到 ~/.nanobot/config.json，正在运行 nanobot onboard ..."
        "$VENV_DIR/bin/nanobot" onboard
    fi

    # 检查 websocket 是否已启用
    if ! grep -q '"websocket"' "$config_file" 2>/dev/null || \
       ! "$VENV_DIR/bin/python" -c "
import json, sys
with open('$config_file') as f:
    cfg = json.load(f)
ws = cfg.get('channels', {}).get('websocket', {})
sys.exit(0 if ws.get('enabled', False) else 1)
" 2>/dev/null; then
        info "启用 WebSocket 通道 ..."
        "$VENV_DIR/bin/python" -c "
import json
config_path = '$config_file'
with open(config_path) as f:
    cfg = json.load(f)
cfg.setdefault('channels', {}).setdefault('websocket', {})['enabled'] = True
with open(config_path, 'w') as f:
    json.dump(cfg, f, indent=2, ensure_ascii=False)
"
        ok "WebSocket 通道已启用"
    fi
}

# ---- 启动 gateway ----
start_gateway() {
    ensure_python_deps
    ensure_websocket_config
    info "启动 nanobot gateway ..."
    exec "$VENV_DIR/bin/nanobot" gateway "$@"
}

# ---- 启动 webui dev server ----
start_webui() {
    ensure_webui_deps
    info "启动 WebUI dev server (http://127.0.0.1:5173) ..."
    (cd "$WEBUI_DIR" && exec npx vite "$@")
}

# ---- 构建 webui ----
build_webui() {
    ensure_webui_deps
    info "构建 WebUI 生产资源 ..."
    (cd "$WEBUI_DIR" && npx tsc -p tsconfig.build.json && npx vite build)
    ok "WebUI 构建完成 -> nanobot/web/dist/"
}

# ---- 安装所有依赖 ----
install_all() {
    ensure_venv
    info "安装 Python 依赖 ..."
    "$VENV_DIR/bin/pip" install -e "$ROOT_DIR"
    ok "Python 依赖安装完成"
    info "安装 WebUI 前端依赖 ..."
    if ! command -v npm &>/dev/null; then
        fail "需要 Node.js/npm。"
    fi
    (cd "$WEBUI_DIR" && npm install)
    ok "所有依赖安装完成"
}

# ---- 同时启动 gateway + webui ----
start_all() {
    ensure_python_deps
    ensure_webui_deps
    ensure_websocket_config

    info "同时启动 gateway + WebUI dev server ..."
    echo ""
    echo -e "  ${CYAN}Gateway${NC}     : 启动中 (WebSocket @ 127.0.0.1:8765)"
    echo -e "  ${CYAN}WebUI${NC}       : http://127.0.0.1:5173"
    echo -e "  ${CYAN}Health${NC}      : http://127.0.0.1:18790/health"
    echo ""
    echo -e "  按 ${YELLOW}Ctrl+C${NC} 停止所有服务"
    echo ""

    # 存储子进程 PID
    GATEWAY_PID=""
    WEBUI_PID=""

    cleanup() {
        echo ""
        info "正在停止所有服务 ..."
        [ -n "$GATEWAY_PID" ] && kill "$GATEWAY_PID" 2>/dev/null && wait "$GATEWAY_PID" 2>/dev/null
        [ -n "$WEBUI_PID" ] && kill "$WEBUI_PID" 2>/dev/null && wait "$WEBUI_PID" 2>/dev/null
        ok "所有服务已停止"
        exit 0
    }

    trap cleanup INT TERM

    # 启动 gateway (后台)
    "$VENV_DIR/bin/nanobot" gateway &
    GATEWAY_PID=$!

    # 等一小会让 gateway 先起来
    sleep 2

    # 启动 webui dev server (后台)
    (cd "$WEBUI_DIR" && npx vite) &
    WEBUI_PID=$!

    # 等待任一进程退出
    wait -n "$GATEWAY_PID" "$WEBUI_PID" 2>/dev/null || true
    cleanup
}

# ---- 主入口 ----
case "${1:-}" in
    gateway)
        shift
        start_gateway "$@"
        ;;
    webui)
        shift
        start_webui "$@"
        ;;
    build)
        build_webui
        ;;
    install)
        install_all
        ;;
    ""|dev|start)
        start_all
        ;;
    -h|--help|help)
        echo "用法: $0 [command]"
        echo ""
        echo "命令:"
        echo "  (无参数)   同时启动 gateway + webui dev server"
        echo "  gateway    仅启动 gateway"
        echo "  webui      仅启动 webui dev server"
        echo "  build      构建 webui 生产资源"
        echo "  install    安装/更新所有依赖"
        echo "  help       显示此帮助"
        ;;
    *)
        fail "未知命令: $1 (使用 --help 查看帮助)"
        ;;
esac
