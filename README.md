```md
# WeVault

WeVault 是一个面向多源数据场景的智能问数与工作流平台，目标是将大模型能力、数据连接能力、工具调用能力和工作流编排能力整合到统一系统中，支撑企业、医院、科研机构等场景下的自然语言问数、分析、总结与决策辅助。

当前仓库处于第一阶段开发中，优先目标是完成一个可运行的 MVP。

当前已完成的最小骨架包括：
- FastAPI 启动入口 `app/main.py`
- 健康检查接口 `GET /health`
- 基础配置模块 `app/core/config.py`
- `app/`、`web/`、`tests/` 目录骨架

---

## 一、当前技术路线

从当前版本开始，WeVault 明确采用以下核心技术路线：

- **LangChain 1.x**：负责模型接入、工具绑定、标准 Agent 能力
- **LangGraph 1.x**：负责状态化工作流、持久化、流式执行、复杂编排
- **FastAPI**：负责对外 API 服务
- **SQLite / 后续 PostgreSQL**：负责 MVP 阶段的轻量存储
- **原生 HTML + JS**：负责 MVP 前端

这意味着：
- 标准 Agent 默认使用 LangChain 1.x
- 复杂业务流程默认使用 LangGraph 1.x
- 不再以旧式 Chain 风格作为新代码的默认实现路径

---

## 二、架构分层

### 1. 模型层
基于 LangChain 统一接入不同大模型提供方，屏蔽底层 API 差异。

### 2. Agent 层
基于 LangChain 的标准 Agent 机制实现：
- system prompt
- tools 绑定
- 基础对话能力
- 基础工具调用

### 3. Workflow / Graph 层
基于 LangGraph 实现：
- 状态定义
- 节点执行
- 路由跳转
- checkpoint
- 多步骤任务编排
- 持久化会话流程

### 4. 数据层
负责数据库连接、表结构读取、SQL 查询执行、结果格式化。

### 5. 服务层
负责把 API、Agent、Graph、Memory、Data 串起来，形成业务闭环。

---

## 三、第一阶段目标（MVP）

当前阶段只关注最小可运行版本，主要包括：

### 1. 基础后端能力
- FastAPI 服务启动
- 健康检查接口
- 聊天接口
- 流式聊天接口
- 会话查询接口

### 2. Agent 能力
- 基于 LangChain 1.x 的统一 Agent 构建
- 支持工具绑定
- 支持流式输出

### 3. Workflow 能力
- 基于 LangGraph 1.x 的最小状态图
- 支持节点编排
- 支持后续接入 checkpoint / memory

### 4. 会话能力
- 保存 session_id
- 保存用户与助手消息
- 支持按 session 查询历史

### 5. 数据接入能力
- 数据库连接
- 表结构读取
- 基础只读 SQL 执行

### 6. 前端最小页面
- 输入问题
- 查看返回
- 支持流式展示

---

## 四、推荐目录结构

```text
wevault/
├─ app/
│  ├─ main.py
│  ├─ api/
│  ├─ core/
│  ├─ llm/
│  ├─ agent/
│  ├─ graph/
│  ├─ memory/
│  ├─ data/
│  ├─ tools/
│  ├─ skills/
│  ├─ schemas/
│  ├─ services/
├─ web/
├─ tests/
├─ AGENTS.md
├─ README.md
├─ .env.example
├─ requirements.txt
├─ Dockerfile
└─ docker-compose.yml
```

## 五、当前启动方式

启动前先准备环境变量文件：

```bash
cp .env.example .env
```

建议先创建并使用项目本地虚拟环境：

```bash
python3 -m venv .venv
./.venv/bin/pip install -r requirements.txt
```

启动开发服务：

```bash
./.venv/bin/fastapi dev app/main.py
```

或：

```bash
./.venv/bin/python -m uvicorn app.main:app --reload
```

健康检查：

```bash
curl http://127.0.0.1:8000/health
```

运行当前测试：

```bash
./.venv/bin/pytest -q tests/test_health.py
```

## 六、当前配置说明

当前配置系统位于 `app/core/config.py`，统一通过 `get_settings()` 访问，并按职责分组：

- `app`：应用基础信息，如 `APP_NAME`、`APP_ENV`、`APP_PORT`
- `llm`：模型接入预留配置，如 `LLM_PROVIDER`、`LLM_MODEL`
- `database`：数据库连接字符串 `DATABASE_URL`
- `session`：会话与消息表配置
- `features`：`ENABLE_GRAPH`、`ENABLE_SQL_TOOL` 等功能开关
- `cors`：跨域设置，多个值用逗号分隔

当前已做的基础校验包括：
- `APP_ENV` 限制为 `dev`、`test`、`prod`
- `APP_PORT` 必须为合法端口
- `DATABASE_URL` 不允许为空
- 当 `LLM_PROVIDER` 非空时，`LLM_BASE_URL`、`LLM_API_KEY`、`LLM_MODEL` 必须同时提供
