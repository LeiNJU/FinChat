下面是重新整理后的完整 demo 演示稿。重点从“启动后端、启动前端、打开网页、正式演示功能”开始；配置和依赖安装部分只作为已经完成的前置准备简要带过。

项目主线仍然围绕你 PPT 中的定位：FinChat 不是普通聊天机器人，而是面向金融场景的 agentic assistant，能够完成市场分析、组合风险评估、再平衡策略建议，以及带人工确认的模拟执行闭环。

---

# FinChat Demo 演示稿

建议总时长：6–8 分钟。

演示结构：

1. 简要说明环境已经配置完成
2. 启动后端 gateway
3. 启动前端 web UI
4. 打开 FinChat 网页
5. 询问 FinChat 能做什么
6. 演示市场趋势分析
7. 演示投资组合风险分析
8. 演示再平衡策略
9. 演示 demo-mode 模拟执行与人工确认
10. 总结项目价值

---

## 0. 演示开始：说明环境已经准备好

操作步骤描述：

提前打开一个 PowerShell 窗口，停留在项目根目录。可以展示 `.venv`、`webui`、项目文件已经存在，说明依赖和配置已经完成，不需要现场重新安装。

建议展示路径：

```powershell
D:\CUHK\Course\5660 Agentic AI for Business and FinTech\Group Project\finchat-demo 2\nanobot-main-5660
```

旁白 English：

“Before starting the live demo, the local environment has already been prepared. The Python virtual environment has been created, backend dependencies have been installed, frontend packages have been installed, and the model provider and market data token have been configured. So in this demo, I will focus on the actual user experience: starting the services, opening the web interface, and showing how FinChat performs financial analysis and strategy generation.”

旁白中文译文：

“在开始现场演示之前，本地环境已经提前准备好了。Python 虚拟环境已经创建，后端依赖和前端依赖都已经安装完成，模型服务商和市场数据 token 也已经配置好。因此这次演示会重点展示实际用户体验：启动服务、打开网页，以及展示 FinChat 如何完成金融分析和策略生成。”

---

# Part 1 — 启动后端服务

## Step 1：打开第一个 PowerShell，启动后端 gateway

操作步骤描述：

在第一个 PowerShell 窗口中运行：

```powershell
cd "D:\CUHK\Course\5660 Agentic AI for Business and FinTech\Group Project\finchat-demo 2\nanobot-main-5660"
.venv\Scripts\nanobot gateway
```

等待终端显示 gateway 已启动，保持窗口不要关闭。

旁白 English：

“First, I start the backend gateway. This backend is responsible for running the agent runtime and handling real-time communication with the web frontend. Once this gateway is active, FinChat is ready to receive user messages and route them to the financial agent.”

旁白中文译文：

“首先，我启动后端 gateway。这个后端负责运行智能体运行时，并处理与网页前端的实时通信。gateway 启动后，FinChat 就可以接收用户消息，并将请求路由给金融智能体。”

补充讲述 English：

“In a production system, this part would be deployed as a backend service. For this demo, we run it locally so that we can clearly see the complete workflow.”

补充讲述中文译文：

“在生产环境中，这部分会作为后端服务部署。为了演示方便，我们在本地运行它，这样可以清楚地看到完整工作流。”

---

# Part 2 — 启动前端服务

## Step 2：打开第二个 PowerShell，启动 Vite 前端

操作步骤描述：

打开第二个 PowerShell 窗口，运行：

```powershell
cd "D:\CUHK\Course\5660 Agentic AI for Business and FinTech\Group Project\finchat-demo 2\nanobot-main-5660\webui"
npx vite
```

等待终端显示本地访问地址，例如：

```text
http://127.0.0.1:5173
```

旁白 English：

“Next, I start the frontend development server. The web interface is built with Vite, and it provides a clean chat-based interface for users to interact with FinChat.”

旁白中文译文：

“接下来，我启动前端开发服务器。这个网页界面基于 Vite 构建，为用户提供了一个简洁的聊天式交互界面。”

补充讲述 English：

“The frontend does not perform the financial reasoning by itself. It works as the interaction layer, while the backend agent handles reasoning, tool usage, and response generation.”

补充讲述中文译文：

“前端本身不负责金融推理。它主要是交互层，真正的推理、工具调用和回复生成由后端智能体完成。”

---

# Part 3 — 打开网页并介绍界面

## Step 3：在浏览器中打开 FinChat

操作步骤描述：

在浏览器地址栏输入：

```text
http://127.0.0.1:5173
```

打开后展示首页界面。

旁白 English：

“Now I open the FinChat web interface. On the left side, we can see the conversation sidebar. In the center, we have the main chat area. At the bottom, there is the input box and the model indicator. The green connection status shows that the frontend has successfully connected to the backend.”

旁白中文译文：

“现在我打开 FinChat 网页界面。左侧是对话侧边栏，中间是主聊天区域，底部是输入框和模型状态。左下角绿色连接状态说明前端已经成功连接到后端。”

操作步骤描述：

可以用鼠标指向以下区域：

左侧：“新建对话”和“最近对话”
中间：FinChat logo 和功能卡片
底部：输入框、模型标签、发送按钮
左下角：连接状态

旁白 English：

“The interface is intentionally simple. The user does not need to operate complicated financial dashboards. They can describe their financial question or goal directly in natural language.”

旁白中文译文：

“这个界面刻意保持简单。用户不需要操作复杂的金融仪表盘，只需要用自然语言直接描述自己的金融问题或目标。”

---

# Part 4 — 询问 FinChat 能做什么

## Step 4：新建对话并输入能力介绍问题

操作步骤描述：

点击左侧“新建对话”，在输入框输入：

对话框问题输入 English：

```text
What can you do? Please introduce your main FinChat demo capabilities in three areas: market intelligence, portfolio risk analysis, and rebalancing strategy.
```

按 Enter 发送。

旁白 English：

“Before asking a specific market question, I first ask FinChat to introduce what it can do. This helps show that FinChat is not just a general chatbot. It is designed as a financial assistant that can support market intelligence, portfolio risk analysis, and rebalancing strategy generation.”

旁白中文译文：

“在提出具体市场问题之前，我先让 FinChat 介绍它能做什么。这可以展示 FinChat 不是一个普通聊天机器人，而是一个面向金融场景的助手，可以支持市场智能、投资组合风险分析和再平衡策略生成。”

等待回复后讲述 English：

“In this answer, we can see the three main demo capabilities. First, FinChat can analyze market trends and identify support and resistance levels. Second, it can evaluate portfolio risk exposure and concentration risk. Third, it can propose rebalancing or hedging strategies based on the user’s risk objective.”

等待回复后中文译文：

“在这个回答中，我们可以看到三个主要 demo 能力。第一，FinChat 可以分析市场趋势，识别支撑位和阻力位。第二，它可以评估投资组合风险敞口和集中度风险。第三，它可以根据用户的风险目标提出再平衡或对冲策略。”

---

# Part 5 — 功能演示一：市场趋势分析

## Step 5：询问上证指数近一个月走势

操作步骤描述：

在输入框输入：

对话框问题输入 English：

```text
Analyze the Shanghai Composite Index over the last month. Please identify the main trend, key support levels, key resistance levels, and trading implications.
```

按 Enter 发送。

旁白 English：

“Now I demonstrate the market intelligence capability. I ask FinChat to analyze the Shanghai Composite Index over the last month. This task requires the agent to retrieve market data, summarize recent price movement, and convert the raw trend into actionable insights.”

旁白中文译文：

“现在我演示市场智能能力。我让 FinChat 分析上证指数近一个月走势。这个任务要求智能体获取市场数据，总结近期价格变化，并将原始趋势转化为可操作的洞察。”

等待回复后讲述 English：

“Here, the key point is that FinChat does not only return a simple number. It gives a structured interpretation: the overall trend, recent high and low points, support levels, resistance levels, and what these levels may imply for short-term trading decisions.”

等待回复后中文译文：

“这里的重点是，FinChat 不只是返回一个简单数字。它会给出结构化解释：整体趋势、近期高低点、支撑位、阻力位，以及这些位置对短期交易决策可能意味着什么。”

操作展示重点：

用鼠标或口头强调回复中的：

main trend
support levels
resistance levels
trading implications
risk warning

过渡旁白 English：

“This shows the first layer of FinChat: market perception. It helps users understand what is happening in the market before making portfolio decisions.”

过渡旁白中文译文：

“这展示了 FinChat 的第一层能力：市场感知。它帮助用户在做投资组合决策之前，先理解市场正在发生什么。”

---

# Part 6 — 功能演示二：投资组合风险分析

## Step 6：询问组合中的科技股集中度风险

操作步骤描述：

在输入框输入：

对话框问题输入 English：

```text
Analyze my current portfolio risk exposure, especially the concentration risk in technology stocks.
```

按 Enter 发送。

旁白 English：

“Next, I move from market analysis to portfolio analysis. I ask FinChat to analyze the user’s current portfolio risk exposure, especially the concentration risk in technology stocks. This is important because market movement only matters when we connect it to the user’s actual holdings.”

旁白中文译文：

“接下来，我从市场分析进入投资组合分析。我让 FinChat 分析用户当前投资组合的风险敞口，尤其是科技股集中度风险。这很重要，因为市场变化只有和用户实际持仓联系起来，才真正有决策价值。”

等待回复后讲述 English：

“In this response, FinChat identifies whether the portfolio is overly exposed to technology stocks. It may highlight major holdings, sector concentration, beta risk, and potential downside if the technology sector continues to pull back.”

等待回复后中文译文：

“在这个回答中，FinChat 会识别投资组合是否过度暴露于科技股。它可能会指出主要持仓、行业集中度、beta 风险，以及如果科技板块继续回调可能带来的下行风险。”

操作展示重点：

强调回复中的：

technology allocation
concentration risk
large positions
market sensitivity
risk exposure

过渡旁白 English：

“This demonstrates the second layer of FinChat: personalized portfolio understanding. Instead of giving generic market commentary, it connects market conditions to the user’s own financial position.”

过渡旁白中文译文：

“这展示了 FinChat 的第二层能力：个性化组合理解。它不是泛泛地评论市场，而是把市场环境和用户自己的金融仓位联系起来。”

---

# Part 7 — 功能演示三：生成再平衡策略

## Step 7：让 FinChat 设计降低风险的再平衡方案

操作步骤描述：

在输入框输入：

对话框问题输入 English：

```text
The market is experiencing a technology stock pullback. Please design a portfolio rebalancing strategy to reduce risk. Compare at least three options and explain the trade-offs.
```

按 Enter 发送。

旁白 English：

“Now I ask FinChat to generate a rebalancing strategy. This is where the demo moves from analysis to decision support. I also ask for at least three options, because a useful financial agent should compare alternatives instead of giving a single one-size-fits-all answer.”

旁白中文译文：

“现在我让 FinChat 生成再平衡策略。这里 demo 从分析进入了决策支持阶段。我还要求它至少比较三个方案，因为一个有用的金融智能体不应该只给出单一答案，而应该比较不同选择。”

等待回复后讲述 English：

“In the answer, we expect to see multiple strategies. For example, one option may reduce technology exposure, another may hedge the portfolio with index options or ETFs, and another may rotate part of the portfolio into defensive sectors or cash. The important part is that FinChat explains the trade-off between risk reduction, cost, upside participation, and implementation complexity.”

等待回复后中文译文：

“在回答中，我们预期会看到多个策略。例如，一个方案可能是降低科技股敞口，另一个方案可能是使用指数期权或 ETF 对冲组合，还有一个方案可能是把部分仓位转向防御性行业或现金。关键在于 FinChat 会解释风险降低、成本、上涨参与度和执行复杂度之间的取舍。”

操作展示重点：

强调回复中的三个策略类型：

Option A：reduce technology exposure
Option B：hedge with QQQ puts or ETF-based hedge
Option C：rotate to defensive assets or cash

过渡旁白 English：

“This is the third layer of FinChat: strategy generation. The system is not only describing the problem; it is helping the user evaluate possible actions.”

过渡旁白中文译文：

“这展示了 FinChat 的第三层能力：策略生成。系统不只是描述问题，而是在帮助用户评估可能采取的行动。”

---

# Part 8 — 功能演示四：模拟执行与人工确认

## Step 8：选择一个策略，要求 demo-mode 模拟执行

操作步骤描述：

在输入框输入：

对话框问题输入 English：

```text
I choose the hedging strategy. Please run the risk checks and compliance checks, then simulate the execution in demo mode only. Do not place any real trades.
```

按 Enter 发送。

旁白 English：

“Now I demonstrate the execution-oriented workflow. I choose the hedging strategy and ask FinChat to run risk checks and compliance checks before simulating execution. In this demo, no real trades are placed. The purpose is to show the controlled execution workflow.”

旁白中文译文：

“现在我演示面向执行的工作流。我选择对冲策略，并要求 FinChat 在模拟执行前进行风险检查和合规检查。在这个 demo 中不会发生任何真实交易，目的是展示受控执行流程。”

等待回复后讲述 English：

“This is the key difference between FinChat and a passive chatbot. A passive chatbot usually stops at advice. FinChat goes one step further: it checks the risk, explains the execution conditions, asks for user confirmation, and only then proceeds in demo mode.”

等待回复后中文译文：

“这是 FinChat 和被动聊天机器人的关键区别。被动聊天机器人通常只停留在建议层面。FinChat 会进一步检查风险，说明执行条件，请求用户确认，然后才在 demo 模式下继续。”

操作展示重点：

强调回复中的：

risk check
compliance check
demo mode
human confirmation
no real trades

---

## Step 9：如果系统要求确认，输入确认语句

操作步骤描述：

如果 FinChat 回复中要求用户确认，在输入框输入：

对话框问题输入 English：

```text
Confirmed. Please execute the hedge simulation in demo mode only.
```

按 Enter 发送。

旁白 English：

“FinChat requires explicit human confirmation before execution. This reflects a safety-first design. The agent can analyze, recommend, and prepare an action, but the human user remains in control of critical decisions.”

旁白中文译文：

“FinChat 在执行前要求用户明确确认。这体现了安全优先的设计。智能体可以分析、推荐并准备行动，但关键决策仍然由人类用户控制。”

等待最终回复后讲述 English：

“After confirmation, the system completes the simulated execution summary. This closes the loop from natural language intent, to market analysis, to portfolio risk assessment, to strategy generation, and finally to controlled demo execution.”

等待最终回复后中文译文：

“确认后，系统会完成模拟执行摘要。这就完成了从自然语言意图，到市场分析、组合风险评估、策略生成，再到受控 demo 执行的完整闭环。”

---

# Part 9 — 可选演示：个股分析

如果时间还有 1 分钟，可以加入个股分析。这个部分不是必须，但可以增强 demo 的金融场景感。

## Optional Step：分析贵州茅台

操作步骤描述：

在输入框输入：

对话框问题输入 English：

```text
Give me a quick analysis of Kweichow Moutai, stock code 600519.SH. Please include recent price movement, valuation indicators, major risks, and whether it fits a defensive portfolio allocation.
```

旁白 English：

“As an optional example, I can also ask FinChat to analyze an individual A-share stock. Here I use Kweichow Moutai, stock code 600519.SH. This shows that FinChat can move from index-level market analysis to stock-level analysis.”

旁白中文译文：

“作为可选示例，我也可以让 FinChat 分析一只具体 A 股。这里我选择贵州茅台，股票代码 600519.SH。这说明 FinChat 不仅可以做指数层面的市场分析，也可以进入个股层面的分析。”

等待回复后讲述 English：

“In this response, we can focus on recent price movement, valuation, business risk, and whether the stock can serve as a defensive allocation. This gives the demo a more concrete investment research scenario.”

等待回复后中文译文：

“在这个回答中，我们可以重点看近期价格变化、估值、业务风险，以及这只股票是否适合作为防御性配置。这让 demo 更接近真实的投资研究场景。”

---

# Part 10 — 结束总结

操作步骤描述：

回到当前对话页面，快速向观众展示完整对话历史，包括能力介绍、市场分析、组合分析、策略生成和模拟执行。

总结旁白 English：

“To summarize, this demo shows FinChat as an agentic financial assistant. It starts from a simple natural language request, retrieves market information, analyzes portfolio risk, generates rebalancing strategies, and demonstrates a controlled execution workflow with compliance checks and human confirmation. The main value of FinChat is closing the gap between financial insight and financial action.”

总结旁白中文译文：

“总结一下，这个 demo 展示了 FinChat 作为 agentic financial assistant 的能力。它从简单的自然语言请求出发，获取市场信息，分析投资组合风险，生成再平衡策略，并通过合规检查和人工确认展示受控执行流程。FinChat 的核心价值，就是弥合金融洞察和金融行动之间的缺口。”

结束语 English：

“FinChat is not just a chatbot that talks about finance. It is a financial agent that helps users understand, decide, and act — safely, transparently, and with human oversight. Thank you.”

结束语中文译文：

“FinChat 不只是一个讨论金融问题的聊天机器人。它是一个帮助用户理解、决策并行动的金融智能体，同时保持安全、透明和人工监督。谢谢大家。”

---

# 正式演示时的输入问题汇总

按这个顺序复制输入即可：

```text
What can you do? Please introduce your main FinChat demo capabilities in three areas: market intelligence, portfolio risk analysis, and rebalancing strategy.
```

```text
Analyze the Shanghai Composite Index over the last month. Please identify the main trend, key support levels, key resistance levels, and trading implications.
```

```text
Analyze my current portfolio risk exposure, especially the concentration risk in technology stocks.
```

```text
The market is experiencing a technology stock pullback. Please design a portfolio rebalancing strategy to reduce risk. Compare at least three options and explain the trade-offs.
```

```text
I choose the hedging strategy. Please run the risk checks and compliance checks, then simulate the execution in demo mode only. Do not place any real trades.
```

```text
Confirmed. Please execute the hedge simulation in demo mode only.
```

可选：

```text
Give me a quick analysis of Kweichow Moutai, stock code 600519.SH. Please include recent price movement, valuation indicators, major risks, and whether it fits a defensive portfolio allocation.
```

---

# 现场演示注意事项

配置和依赖安装不要现场重新跑，只展示已经准备好的终端状态，然后一句话带过。

不要在投屏中展示真实 DeepSeek API Key 或 Tushare Token。可以说：“The credentials have already been configured securely.”

两个 PowerShell 窗口不要关闭。一个保持后端 gateway 运行，一个保持 Vite 前端运行。

如果某个金融数据请求比较慢，可以继续讲解“the agent is retrieving and processing market data”。不要中途反复点击发送。

如果返回内容和预期略有不同，不要强行解释成完全一样。重点抓住四个关键词：market analysis、portfolio risk、strategy comparison、demo-mode execution。

演示“Confirmed”这一步很重要。它能突出 FinChat 的安全机制：AI 可以建议和准备行动，但不能绕过用户确认。
