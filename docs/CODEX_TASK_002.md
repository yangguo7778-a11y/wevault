# TASK-002：完善 WeVault 配置系统

请先阅读以下文件后再开始实现：
- AGENTS.md
- README.md
- docs/ROADMAP.md
- docs/TASKS.md

---

## 一、项目固定约束

本项目强制使用 LangChain 1.x 与 LangGraph 1.x。

新代码中必须遵守：
1. 标准 Agent 使用 `langchain.agents.create_agent`
2. 复杂流程使用 LangGraph Graph API 或 Functional API
3. 不使用 `LLMChain`、`ConversationChain` 等 classic 风格组件
4. 路由层不直接写复杂业务逻辑
5. 所有配置来自 `.env`
6. 小步修改，避免无关重构

---

## 二、任务背景

TASK-001 已经完成了项目骨架、FastAPI 启动入口和 `/health` 接口。

接下来需要把 WeVault 的配置系统正式搭建起来，作为后续所有模块的统一入口。

本任务的重点不是“实现业务功能”，而是为后续模块建立稳定、清晰、可扩展的配置基础。

---

## 三、任务目标

建立一套清晰、统一、可复用的配置管理机制，使 WeVault 后续所有模块都通过同一套配置系统读取运行参数。

需要满足以下目标：

1. 所有运行配置均来自 `.env`
2. 配置结构按职责分组，而不是全部堆在一个大类里
3. 能提供统一的 settings 访问入口
4. 对关键配置进行校验
5. 为后续 LangChain、LangGraph、数据库、会话存储等模块预留配置字段
6. README 和任务文档同步更新

---

## 四、本次允许修改的范围

本次允许修改以下内容：

- `app/core/config.py`
- `app/main.py`
- `.env.example`
- `README.md`
- `docs/TASKS.md`
- `docs/ROADMAP.md`

如果确有必要，可以少量新增辅助文件，例如：
- `app/core/__init__.py`

但不要超出本任务边界。

---

## 五、本次必须完成的内容

### 1. 完善配置模块

在 `app/core/config.py` 中实现统一配置系统，建议使用：
- `pydantic-settings`
- Pydantic v2 风格

配置应至少按以下分组组织：

#### 1.1 App 基础配置
至少包含：
- `APP_NAME`
- `APP_ENV`
- `APP_HOST`
- `APP_PORT`
- `APP_DEBUG`
- `LOG_LEVEL`

#### 1.2 LLM 配置
至少包含：
- `LLM_PROVIDER`
- `LLM_BASE_URL`
- `LLM_API_KEY`
- `LLM_MODEL`
- `LLM_TEMPERATURE`
- `LLM_MAX_TOKENS`
- `LLM_TIMEOUT`
- `LLM_STREAM`

说明：
- 当前先支持 OpenAI 兼容接口方向
- 这里只做配置，不做真实模型调用

#### 1.3 Database 配置
至少包含：
- `DATABASE_URL`

说明：
- 只做配置准备，不实现数据库逻辑

#### 1.4 Session / Memory 配置
至少包含：
- `SESSION_BACKEND`
- `SESSION_TABLE`
- `MESSAGE_TABLE`

说明：
- 为后续 session store 和 graph checkpoint 做准备

#### 1.5 Agent / Graph 功能配置
至少包含：
- `DEFAULT_AGENT_MODE`
- `ENABLE_GRAPH`
- `ENABLE_SQL_TOOL`

说明：
- 为 LangChain / LangGraph 后续模块预留开关

#### 1.6 CORS 配置
至少包含：
- `CORS_ALLOW_ORIGINS`
- `CORS_ALLOW_CREDENTIALS`
- `CORS_ALLOW_METHODS`
- `CORS_ALLOW_HEADERS`

---

### 2. 提供统一配置入口

需要提供统一访问方式，便于后续模块调用，例如：
- `Settings`
- `get_settings()`

要求：
1. 避免每次都重复实例化配置对象
2. 结构清晰，后续模块可以方便导入使用
3. 配置对象命名明确，不要混乱

---

### 3. 关键配置校验

需要对关键字段进行基本校验，至少包括：

#### 3.1 App 配置校验
- `APP_PORT` 应为合法端口
- `APP_ENV` 应限制在合理范围内，例如：
  - `dev`
  - `test`
  - `prod`

#### 3.2 LLM 配置校验
- 当 `LLM_PROVIDER` 非空时，应保证模型相关关键配置结构合理
- 字段类型要正确，例如：
  - `LLM_TIMEOUT` 为数字
  - `LLM_STREAM` 为布尔值
  - `LLM_TEMPERATURE` 为数值

说明：
- 不要求在本任务中做非常复杂的 provider 分支校验
- 但至少不能让明显错误的配置无提示通过

#### 3.3 Database 配置校验
- `DATABASE_URL` 不应为空

---

### 4. 与应用启动入口衔接

需要让 `app/main.py` 至少能够安全读取配置，例如：
- 在应用初始化时加载 settings
- 将 `APP_NAME` 等基础配置用于应用元信息
- 为后续中间件和依赖注入保留清晰入口

要求：
- 不要把复杂逻辑塞到 `main.py`
- 只做必要的配置接入

---

### 5. 更新 `.env.example`

需要让 `.env.example` 与配置模块保持一致。

要求：
1. 字段名与配置类一致
2. 分组清晰
3. 注释清晰
4. 不要保留已经无效的字段
5. 为后续任务预留字段，但不要过度堆砌无关项

---

### 6. 更新 README

如果配置系统完成后 README 中的以下内容需要同步，请一并更新：

- 环境变量说明
- 启动前准备
- 项目当前配置项说明
- 本地运行说明（如有变化）

要求：
- 保持 README 清晰
- 不要重写整个 README
- 只更新与本任务相关的内容

---

### 7. 更新项目任务与路线图文档

完成代码后，必须同步更新：

#### 7.1 `docs/TASKS.md`
至少更新：
- `TASK-002` 的状态
- 如有必要，补充备注或结果说明

#### 7.2 `docs/ROADMAP.md`
至少更新：
- 如果配置系统完成，更新对应阶段状态
- 若该阶段仍未完全完成，可写明“部分完成”或保持合理状态说明

---

## 六、推荐实现方式

建议采用以下设计思路：

1. 使用 `BaseSettings` / `pydantic-settings`
2. 按配置职责拆分子配置类
3. 使用一个总配置类聚合
4. 提供 `get_settings()` 统一访问
5. 必要时使用缓存
6. 配置类尽量清晰、可读、可扩展

---

## 七、明确非目标

本次不要做以下事情：

1. 不要实现真实的 LangChain 模型调用
2. 不要实现真实的 LangGraph 工作流
3. 不要实现 Session 存储逻辑
4. 不要实现数据库连接或 SQL 执行
5. 不要实现聊天接口
6. 不要引入额外复杂依赖
7. 不要大改项目目录结构
8. 不要顺手做 TASK-003、TASK-004 或其他后续任务

---

## 八、验收标准

完成后必须满足以下标准：

### 8.1 配置可正常加载
项目启动时能够正确加载 `.env` 中的配置项。

### 8.2 配置结构清晰
配置代码不是单一巨大类的混乱堆叠，而是按职责分组，具备可维护性。

### 8.3 关键配置具备基础校验
对于明显错误或缺失的关键配置，能够给出清晰报错。

### 8.4 应用入口已接入配置
`app/main.py` 已合理接入配置模块，但不包含复杂业务逻辑。

### 8.5 文档已同步更新
以下文档至少完成必要更新：
- `README.md`
- `docs/TASKS.md`
- `docs/ROADMAP.md`

### 8.6 不提前实现后续功能
本次只完成配置系统，不提前进入模型、Agent、Graph、SQL、聊天等后续任务。

---

## 九、建议验证方式

完成后请至少给出以下验证方式：

1. 如何复制 `.env.example` 为 `.env`
2. 如何启动项目
3. 如何确认配置系统生效
4. 如果修改某个环境变量，如何验证应用读取到了新值
5. 如果缺失关键配置，如何观察到明确报错

---

## 十、输出格式要求

完成后请严格按以下格式输出：

1. 变更摘要
2. 修改文件列表
3. 配置系统设计说明
4. 验证方式
5. 当前未完成项
6. 风险或建议
7. 已更新的文档列表

---

## 十一、额外要求

- 代码尽量加类型标注
- 公共函数和类补充必要 docstring
- 保持最小可运行
- 不做与本任务无关的重构
- 如果你发现 TASK-001 中已有的最小配置实现需要整理，可在本任务范围内进行“小幅重构”，但不要扩大影响面
