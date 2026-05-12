# FinChat — 部署与演示指南

> **FinChat**: AI-Powered Financial Services through Autonomous Agent Orchestration
> Team Hachimi | HKMA Agentic AI Competition 2026

---

## 前提条件

| 工具 | 版本要求 | 说明 |
|------|---------|------|
| **Python** | >= 3.11 | 用于运行 nanobot 后端 |
| **Node.js** | >= 18 | 用于运行 WebUI 前端 |
| **npm** | 随 Node.js 安装即可 | 前端包管理 |

> **注意**：如果你的系统 Python 版本低于 3.11，启动脚本会提示安装。macOS 可通过 `brew install python@3.12` 安装。

---

## 从零部署（完整步骤）

### 1. 克隆项目

```bash
git clone <仓库地址>
cd nanobot-main
```

### 2. 一键安装所有依赖

```bash
./dev.sh install
```

这会自动：
- 在项目根目录创建 Python 虚拟环境 `.venv/`
- 安装所有 Python 后端依赖（包括 nanobot + tushare）
- 在 `webui/` 下安装前端依赖

> 所有依赖**仅存放在项目目录内**，不影响系统环境。

### 3. 安装 Tushare（如果 dev.sh install 后仍缺少）

```bash
.venv/bin/pip install tushare tabulate
```

### 4. 初始化 nanobot 配置

```bash
.venv/bin/nanobot onboard
```

### 5. 配置大模型 API 和 Tushare Token

编辑 `~/.nanobot/config.json`，添加以下配置：

```json
{
  "providers": {
    "openrouter": {
      "apiKey": "sk-or-v1-你的OpenRouter密钥"
    }
  },
  "agents": {
    "defaults": {
      "provider": "openrouter",
      "model": "anthropic/claude-sonnet-4"
    }
  },
  "channels": {
    "websocket": {
      "enabled": true
    }
  }
}
```

**获取 API Key**:
- OpenRouter (推荐，支持多种模型): https://openrouter.ai/keys
- 也可使用其他提供商（OpenAI、Anthropic 等），参见 nanobot 文档

### 6. 配置 Tushare Token

Tushare 是真实的金融数据接口。获取 Token：

1. 注册 Tushare Pro: https://tushare.pro/register
2. 获取 Token: https://tushare.pro/user/token

设置环境变量（选择一种方式）：

**方式 A：直接 export（临时）**
```bash
export TUSHARE_TOKEN="你的Tushare_Token"
```

**方式 B：写入 .env 文件（推荐）**
```bash
echo 'TUSHARE_TOKEN=你的Tushare_Token' >> ~/.nanobot/.env
```

> Tushare 免费用户有接口频率限制。建议积分 >= 120 分以获取更多数据权限。

---

## 启动项目

### 一键启动（推荐）

```bash
# 先设置环境变量
export TUSHARE_TOKEN="你的Token"

# 启动
./dev.sh
```

这会同时启动：
- **nanobot Gateway** (WebSocket @ 127.0.0.1:8765)
- **WebUI Dev Server** (http://127.0.0.1:5173)

### 分别启动

**终端 1 — Gateway**:
```bash
export TUSHARE_TOKEN="你的Token"
./dev.sh gateway
```

**终端 2 — WebUI**:
```bash
./dev.sh webui
```

---

## 打开 FinChat

启动后，在浏览器中访问：

**http://127.0.0.1:5173**

---

## 演示场景

### 场景 1：实时市场分析
> 输入："分析一下上证指数最近一个月的走势"

FinChat 会：
1. 调用 Tushare 获取真实指数数据
2. 分析趋势、成交量
3. 给出关键支撑位和阻力位

### 场景 2：投资组合风险评估
> 输入："分析我当前投资组合的风险敞口"

FinChat 会：
1. 读取 Mock 用户组合数据（35% 科技股集中度）
2. 分析各板块配置和集中风险
3. 指出 NVDA(8%) 和 AAPL(7%) 的集中风险

### 场景 3：个股深度分析
> 输入："查询贵州茅台最近的行情并分析估值"

FinChat 会：
1. 调用 Tushare 获取 600519.SH 真实行情数据
2. 分析价格走势和技术指标
3. 评估当前估值水平

### 场景 4：财富再平衡（核心场景）
> 输入："市场科技股大跌，帮我制定保护组合的策略"

FinChat 会：
1. 分析当前暴露程度
2. 提出 3 种策略选项（降仓、对冲、轮动）
3. 询问用户确认
4. 模拟执行交易（Demo）
5. 显示合规检查结果

### 场景 5：英文交互
> 输入："Protect my portfolio from the sudden tech stock dip"

FinChat 同样支持英文交互，展示国际化能力。

---

## 项目结构

```
nanobot-main/
├── dev.sh                    # 一键启动脚本
├── Makefile                  # 开发命令集
├── .venv/                    # Python 虚拟环境（自动创建）
├── nanobot/                  # 后端核心
│   ├── agent/tools/tushare.py  # Tushare 金融工具
│   └── skills/finchat/SKILL.md # FinChat 助手 Skill
├── webui/                    # 前端（FinChat 主题）
│   ├── src/                  # React 源码
│   └── public/brand/         # FinChat 品牌资源
└── SETUP.md                  # 本文档
```

---

## 常见问题

**Q: 启动报错 "TUSHARE_TOKEN not set"**
A: 需要设置 `export TUSHARE_TOKEN="你的Token"` 然后重新启动。

**Q: 大模型没有回复**
A: 检查 `~/.nanobot/config.json` 中的 API Key 是否正确设置。

**Q: 端口被占用**
A: 默认 5173(WebUI) 和 8765(Gateway)。可关闭占用进程或修改端口。

**Q: npm install 报错**
A: 尝试 `cd webui && rm -rf node_modules && npm install`

**Q: Python 版本不够**
A: 需要 Python >= 3.11。macOS: `brew install python@3.12`
