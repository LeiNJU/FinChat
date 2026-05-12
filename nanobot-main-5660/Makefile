# ============================================================================
# Makefile — nanobot 本地开发命令集
#
# 所有依赖仅安装在项目目录内:
#   Python  → .venv/
#   Node.js → webui/node_modules/
# ============================================================================

SHELL   := /bin/bash
ROOT    := $(shell pwd)
VENV    := $(ROOT)/.venv
PY      := $(VENV)/bin/python
PIP     := $(VENV)/bin/pip
NANOBOT := $(VENV)/bin/nanobot
WEBUI   := $(ROOT)/webui

.PHONY: help dev gateway webui build install clean test lint

help: ## 显示帮助信息
	@echo ""
	@echo "  nanobot 开发命令:"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36mmake %-12s\033[0m %s\n", $$1, $$2}'
	@echo ""

dev: ## 一键启动 gateway + webui dev server
	@./dev.sh

gateway: $(VENV)/bin/nanobot ## 仅启动 gateway
	@./dev.sh gateway

webui: $(WEBUI)/node_modules ## 仅启动 webui dev server
	@./dev.sh webui

build: $(WEBUI)/node_modules ## 构建 webui 生产资源到 nanobot/web/dist
	@./dev.sh build

install: ## 安装所有依赖 (Python + Node.js)
	@./dev.sh install

# ---- 依赖目标 ----

$(VENV)/bin/python:
	@echo "[INFO] 创建 Python 虚拟环境 ..."
	@python3 -m venv $(VENV)

$(VENV)/bin/nanobot: $(VENV)/bin/python
	@echo "[INFO] 安装 Python 依赖 ..."
	@$(PIP) install -e $(ROOT) --quiet
	@echo "[OK] Python 依赖就绪"

$(WEBUI)/node_modules:
	@echo "[INFO] 安装 WebUI 前端依赖 ..."
	@cd $(WEBUI) && npm install --no-fund --no-audit
	@echo "[OK] 前端依赖就绪"

# ---- 辅助命令 ----

test: $(VENV)/bin/nanobot ## 运行 Python 测试
	@$(VENV)/bin/pytest tests/ -x -q

lint: $(VENV)/bin/nanobot ## 代码格式检查
	@$(VENV)/bin/ruff check nanobot/

clean: ## 清理所有本地依赖和构建产物
	@echo "[INFO] 清理中 ..."
	@rm -rf $(VENV)
	@rm -rf $(WEBUI)/node_modules
	@rm -rf $(ROOT)/nanobot/web/dist
	@rm -rf $(WEBUI)/dist
	@echo "[OK] 清理完成"
