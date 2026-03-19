# WeVault 任务清单

## 使用规则

1. 每次只派发一个清晰任务
2. 每个任务都要有目标、范围、验收标准
3. Codex 修改代码前，应先阅读：
   - `AGENTS.md`
   - `README.md`
   - `docs/ROADMAP.md`
   - 当前文件中对应任务
4. 完成后要补充：
   - 变更摘要
   - 修改文件
   - 验证方式
   - 剩余风险

---

## 任务模板

### [TASK-编号] 任务名称
- 状态：未开始 / 进行中 / 已完成 / 已阻塞
- 优先级：P0 / P1 / P2
- 负责人：Codex / 人工
- 所属阶段：Phase X
- 目标：
- 范围：
- 非目标：
- 输入：
- 输出：
- 验收标准：
- 备注：

---

## 当前任务

### [TASK-001] 初始化项目骨架
- 状态：已完成
- 优先级：P0
- 负责人：Codex
- 所属阶段：Phase 0
- 目标：
  建立 WeVault MVP 的基础工程目录与启动入口。
- 范围：
  - `app/`
  - `web/`
  - `tests/`
  - `README.md`
  - `.env.example`
  - `requirements.txt`
- 非目标：
  - 不实现业务逻辑
  - 不接数据库
  - 不做完整前端
- 输入：
  - `AGENTS.md`
  - `docs/ROADMAP.md`
- 输出：
  - 基础目录结构
  - `app/main.py`
  - `/health` 接口
- 验收标准：
  1. `uvicorn app.main:app --reload` 可启动
  2. `GET /health` 返回 200
  3. 项目结构清晰
- 备注：
  这是所有后续任务的前置任务

完成说明：
- 已创建 `app/`、`web/`、`tests/` 基础目录与子包骨架
- 已实现 `app/main.py`
- 已实现 `GET /health`
- 已实现 `app/core/config.py`，支持从 `.env` 读取 APP、LLM、DATABASE 配置
- 已完成本地 `.venv` 创建与依赖安装

---

### [TASK-002] 配置系统
- 状态：已完成
- 优先级：P0
- 负责人：Codex
- 所属阶段：Phase 1
- 目标：
  建立统一配置加载机制，支持 `.env`。
- 范围：
  - `app/core/config.py`
  - `.env.example`
- 非目标：
  - 不接入真实模型
- 输入：
  - 已完成的项目骨架
- 输出：
  - 配置类
  - 启动时配置加载
- 验收标准：
  1. 支持读取 APP、LLM、DB 基础配置
  2. 缺失关键配置时有清晰报错
- 备注：
  后续所有模块都依赖该配置模块

完成说明：
- 已将配置系统按 `app`、`llm`、`database`、`session`、`features`、`cors` 分组
- 已提供缓存化的 `get_settings()` 统一入口
- 已补充关键配置校验，包括 `APP_ENV`、`APP_PORT`、`DATABASE_URL` 和 LLM 关键字段
- `app/main.py` 已最小化接入配置，不包含额外业务逻辑

---

### [TASK-003] LangChain 模型工厂
- 状态：未开始
- 优先级：P0
- 负责人：Codex
- 所属阶段：Phase 2
- 目标：
  基于 LangChain 1.x 建立统一模型初始化入口。
- 范围：
  - `app/llm/`
- 非目标：
  - 不实现复杂 agent
- 输入：
  - 配置系统
- 输出：
  - 模型工厂
  - provider 适配初始化
- 验收标准：
  1. 能从配置初始化模型
  2. 业务层不直接依赖底层 SDK
- 备注：
  统一为后续 Agent 和 Graph 服务

---

### [TASK-004] 基础 Agent 封装
- 状态：未开始
- 优先级：P0
- 负责人：Codex
- 所属阶段：Phase 2
- 目标：
  使用 `langchain.agents.create_agent` 封装最小 Agent。
- 范围：
  - `app/agent/`
- 非目标：
  - 不做复杂工作流
- 输入：
  - 模型工厂
- 输出：
  - agent builder
  - 基础 system prompt
- 验收标准：
  1. 可完成一次普通问答
  2. 可预留工具绑定入口
- 备注：
  不允许使用 classic 风格 chain

---

### [TASK-005] 会话存储
- 状态：未开始
- 优先级：P0
- 负责人：Codex
- 所属阶段：Phase 3
- 目标：
  建立 session 历史读写能力。
- 范围：
  - `app/memory/`
  - `app/api/sessions.py`
- 非目标：
  - 不做复杂持久化优化
- 输入：
  - 基础服务
- 输出：
  - session store
  - 查询接口
- 验收标准：
  1. 同一 session 可查询历史消息
  2. 结构清晰，后续可兼容 graph checkpoint
- 备注：
  MVP 阶段可优先简化实现

---

### [TASK-006] /chat 与 /chat/stream
- 状态：未开始
- 优先级：P0
- 负责人：Codex
- 所属阶段：Phase 2 / 3
- 目标：
  建立基础对话接口。
- 范围：
  - `app/api/chat.py`
  - `app/services/chat_service.py`
- 非目标：
  - 不做数据库问数
- 输入：
  - agent
  - memory
- 输出：
  - 非流式接口
  - 流式接口
- 验收标准：
  1. 可完成普通问答
  2. 可返回流式响应
- 备注：
  需要保持路由层与业务层解耦

---

### [TASK-007] LangGraph 最小工作流
- 状态：未开始
- 优先级：P1
- 负责人：Codex
- 所属阶段：Phase 4
- 目标：
  建立最小 graph 执行链路。
- 范围：
  - `app/graph/`
- 非目标：
  - 不做多 agent
- 输入：
  - session
  - agent
- 输出：
  - state
  - node
  - builder
- 验收标准：
  1. graph 可以运行
  2. chat service 可挂接 graph
- 备注：
  后续数据库问数、审批流等都基于它扩展

---

### [TASK-008] SQL Tool
- 状态：未开始
- 优先级：P1
- 负责人：Codex
- 所属阶段：Phase 5
- 目标：
  建立数据库只读查询能力。
- 范围：
  - `app/data/`
  - `app/tools/`
- 非目标：
  - 不允许写操作 SQL
- 输入：
  - 数据库配置
- 输出：
  - schema reader
  - sql runner
  - sql tool
- 验收标准：
  1. 支持读取表结构
  2. 支持执行只读 SQL
  3. 返回结构化结果
- 备注：
  后续问数场景的基础能力

---

## 已完成任务

### [TASK-001] 初始化项目骨架
- 完成时间：2026-03-19
- 验证：
  - `./.venv/bin/pytest -q tests/test_health.py`
  - `./.venv/bin/fastapi --help`

### [TASK-002] 配置系统
- 完成时间：2026-03-19
- 验证：
  - `cp .env.example .env`
  - `./.venv/bin/python -c "from app.core.config import get_settings; s=get_settings(); print(s.app.name, s.app.env, s.database.url)"`
  - `./.venv/bin/python -c "from app.main import app; print(app.title)"`
