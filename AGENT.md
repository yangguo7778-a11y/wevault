# WeVault 仓库协作说明

## 1. 项目目标

WeVault 是一个面向企业、医院、科研等场景的智能问数与工作流平台。

当前第一阶段目标不是做“大而全”的完整系统，而是优先完成一个可运行的 MVP，具备以下基础能力：

- FastAPI 后端服务
- 基础聊天接口 `/chat`
- 流式聊天接口 `/chat/stream`
- 会话历史存储
- 基于 LangChain 1.x 的统一模型与 Agent 接入
- 基于 LangGraph 1.x 的工作流编排与状态管理
- 最小数据库问数能力
- 最小前端聊天页面

---

## 2. 当前技术基线（强制）

本仓库当前强制采用以下框架基线：

- Python 3.11
- FastAPI
- LangChain 1.x
- LangGraph 1.x
- langchain-openai
- Pydantic / pydantic-settings
- 原生 HTML + JS + CSS（MVP 前端）
- SQLite（MVP 阶段优先）
- Docker / docker-compose（后续部署）

除非任务明确要求，否则不要绕开 LangChain / LangGraph 自己重新封装一套 Agent 主框架。

---

## 3. Agent 与 Workflow 设计约束

### 3.1 高层 Agent
默认使用 `langchain.agents.create_agent` 构建标准 Agent。
适用于：
- 单轮或多轮对话
- 基础工具调用
- 简单问答路由
- MVP 阶段的通用智能助手能力

### 3.2 底层编排
凡是涉及以下需求，优先使用 LangGraph 1.x：
- 多步骤状态化执行
- 可恢复执行
- 人工审核 / 人机协同
- 流式事件输出
- 会话持久化
- 分支路由
- 子流程编排
- 多 Agent 协作

### 3.3 工作流建模
工作流优先抽象为：
- State：共享状态
- Node：节点函数
- Edge：路由/条件跳转

不要把复杂流程直接写成一个巨大的 route handler。

### 3.4 工具执行
工具能力优先封装为：
- LangChain tools
- 或可挂接到 LangGraph 的工具节点

当需要更细粒度的工具执行控制时，优先考虑 ToolNode 或自定义 LangGraph 节点，而不是把工具逻辑散落在 service 或 route 中。

---

## 4. 禁止事项（与版本基线相关）

除非明确要求兼容旧代码，否则不要在新代码中默认使用以下旧式模式：

- `LLMChain`
- `ConversationChain`
- 其它 classic 风格 chains
- 直接依赖 `langchain-classic` 作为主实现路径
- 使用 `langgraph.prebuilt.create_react_agent` 作为新项目默认入口

新项目默认规则：
- Agent 入口：`langchain.agents.create_agent`
- 编排入口：LangGraph Graph API 或 Functional API

---

## 5. 当前开发原则

在本仓库中工作时，必须遵循以下原则：

1. 小步修改，避免大面积无关重构
2. 一次只完成一个清晰任务
3. 优先保证可运行，再考虑扩展性
4. API 层、服务层、Agent 层、模型层、数据层必须解耦
5. 不要把业务逻辑直接写在 API 路由中
6. 所有配置必须来自 `.env` 或配置模块，禁止硬编码密钥
7. 新增公共函数、类、模块时，应补充类型标注与必要注释
8. 修改行为时，应尽量补充最小可验证测试或验证说明
9. 未经明确要求，不要引入重量级框架
10. 未经明确要求，不要改动前端技术栈

---

## 6. 推荐目录结构

```text
wevault/
├─ app/
│  ├─ main.py
│  ├─ api/
│  │  ├─ health.py
│  │  ├─ chat.py
│  │  ├─ sessions.py
│  ├─ core/
│  │  ├─ config.py
│  │  ├─ logger.py
│  │  ├─ exceptions.py
│  ├─ llm/
│  │  ├─ models.py
│  │  ├─ factory.py
│  │  ├─ callbacks.py
│  ├─ agent/
│  │  ├─ builder.py
│  │  ├─ middleware.py
│  │  ├─ prompts.py
│  ├─ graph/
│  │  ├─ state.py
│  │  ├─ nodes/
│  │  ├─ edges/
│  │  ├─ builder.py
│  │  ├─ checkpointer.py
│  ├─ memory/
│  │  ├─ store.py
│  │  ├─ session_store.py
│  ├─ data/
│  │  ├─ db.py
│  │  ├─ schema_reader.py
│  │  ├─ sql_runner.py
│  ├─ tools/
│  │  ├─ sql_tools.py
│  │  ├─ schema_tools.py
│  ├─ skills/
│  │  ├─ base.py
│  │  ├─ registry.py
│  ├─ schemas/
│  │  ├─ chat.py
│  │  ├─ session.py
│  ├─ services/
│  │  ├─ chat_service.py
│  │  ├─ workflow_service.py
├─ web/
├─ tests/
├─ AGENTS.md
├─ README.md
├─ .env.example
├─ requirements.txt
├─ Dockerfile
└─ docker-compose.yml
