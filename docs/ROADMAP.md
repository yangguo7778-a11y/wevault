# WeVault 开发路线图

## 1. 项目目标

WeVault 是一个面向多源数据场景的智能问数与工作流平台。
当前第一阶段目标是做出可运行的 MVP，而不是一次性完成完整商业平台。

核心能力包括：
- 自然语言问数
- 大模型调用
- Agent 执行
- Workflow 编排
- 数据库接入
- 工具 / Skill 调用
- 会话存储
- 最小前端交互

---

## 2. 当前技术基线

- Python 3.11
- FastAPI
- LangChain 1.x
- LangGraph 1.x
- SQLite（MVP）
- 原生 HTML + JS（MVP）
- Docker（后续）

技术约束：
1. 标准 Agent 使用 `langchain.agents.create_agent`
2. 复杂流程使用 LangGraph
3. 不使用 classic 风格 chain 作为新代码主路径
4. 路由层不直接写复杂业务逻辑
5. 所有配置来自 `.env`

---

## 3. 当前阶段划分

### Phase 0：工程初始化
目标：
- 仓库骨架
- AGENTS.md
- README.md
- `.codex/config.toml`
- `.env.example`
- `requirements.txt`

完成标准：
- 项目目录初始化完成
- Codex 可以稳定读取仓库级规范

状态：已完成

---

### Phase 1：后端基础服务
目标：
- FastAPI 启动
- `/health`
- 基础日志
- 配置加载

完成标准：
- 本地可启动服务
- 健康检查接口正常返回

状态：进行中（已完成配置加载与应用接入，基础日志仍待实现）

---

### Phase 2：模型与 Agent 基础层
目标：
- LangChain 模型工厂
- `create_agent` 基础封装
- 最小 system prompt
- 流式输出接口适配

完成标准：
- 可完成一次普通对话调用
- 模型供应商可通过配置切换

状态：未开始

---

### Phase 3：会话与记忆
目标：
- session_id 管理
- 对话消息保存
- 历史消息查询
- 兼容后续 LangGraph checkpoint 设计

完成标准：
- 同一个 session 能读写历史
- 会话接口可回溯消息

状态：未开始

---

### Phase 4：LangGraph 工作流骨架
目标：
- State 定义
- 基础 Node
- 基础路由
- graph builder
- 可扩展的 checkpointer 入口

完成标准：
- 能跑通一个最小 graph
- chat service 可调用 graph

状态：未开始

---

### Phase 5：数据库问数能力
目标：
- 数据库连接配置
- schema 读取
- 只读 SQL 执行
- SQL tool 封装
- 问数路由到数据库链路

完成标准：
- 能从示例数据库执行只读查询
- 返回结构化结果

状态：未开始

---

### Phase 6：最小前端
目标：
- 聊天页面
- 输入框
- 对话展示
- 流式返回显示
- 错误提示

完成标准：
- 浏览器可完成一次完整问答
- 可以看到流式输出

状态：未开始

---

### Phase 7：部署与可维护性
目标：
- Dockerfile
- docker-compose
- 启动文档
- 基础测试
- 首轮重构

完成标准：
- 本地一键启动
- 具备最小可维护性

状态：未开始

---

## 4. 后续规划（MVP 之后）

- 多数据源接入
- 更丰富的 skills
- 图表生成
- 报告生成
- RAG / 知识库
- 多 Agent 协同
- 中心站点 / 边缘站点架构
- MCP 接入
- 权限与审计

---

## 5. 使用说明

每次新增功能前：
1. 先更新本文件中的阶段状态
2. 在 `docs/TASKS.md` 新增任务条目
3. 再让 Codex 执行具体开发任务

每次完成功能后：
1. 更新阶段状态
2. 更新已完成项
3. 记录下一步待办
