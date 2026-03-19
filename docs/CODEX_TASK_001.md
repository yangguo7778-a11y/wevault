# TASK-001：初始化 WeVault 项目骨架

请先阅读以下文件后再开始实现：
- AGENTS.md
- README.md
- docs/ROADMAP.md
- docs/TASKS.md

## 项目固定约束

本项目强制使用 LangChain 1.x 与 LangGraph 1.x。

新代码中必须遵守：
1. 标准 Agent 使用 `langchain.agents.create_agent`
2. 复杂流程使用 LangGraph Graph API 或 Functional API
3. 不使用 `LLMChain`、`ConversationChain` 等 classic 风格组件
4. 路由层不直接写复杂业务逻辑
5. 所有配置来自 `.env`
6. 小步修改，避免无关重构

---

## 任务目标

完成 WeVault MVP 的最小项目骨架，使项目可以本地启动，并提供基础健康检查接口。

---

## 本次允许修改的范围

- `app/`
- `web/`
- `tests/`
- `README.md`
- `.env.example`
- `requirements.txt`

如果发现需要额外新增少量初始化文件，可以补充，但不要扩展到本任务之外。

---

## 本次必须完成的内容

1. 创建基础目录结构：
   - `app/api/`
   - `app/core/`
   - `app/llm/`
   - `app/agent/`
   - `app/graph/`
   - `app/memory/`
   - `app/data/`
   - `app/tools/`
   - `app/skills/`
   - `app/schemas/`
   - `app/services/`
   - `web/`
   - `tests/`

2. 创建最小 FastAPI 启动入口：
   - `app/main.py`

3. 创建健康检查接口：
   - `GET /health`

4. 创建基础配置模块：
   - `app/core/config.py`
   - 能读取 `.env`
   - 至少包含 APP、LLM、DATABASE 三类配置

5. 创建最小路由注册结构：
   - `app/api/health.py`

6. 保持代码可运行，不提前实现业务逻辑

---

## 明确非目标

本次不要做以下事情：

1. 不要实现真正的聊天逻辑
2. 不要实现 Agent 具体调用
3. 不要实现 LangGraph 具体工作流
4. 不要接入数据库查询逻辑
5. 不要写完整前端页面
6. 不要额外引入 React / Vue / Celery / Kafka 等框架
7. 不要为了“更优雅”重写 README 或目录规划

---

## 验收标准

完成后必须满足：

1. 能通过以下命令启动项目：

   ```bash
   fastapi dev app/main.py
