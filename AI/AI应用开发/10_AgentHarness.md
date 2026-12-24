## Harness
  > Harness的进化之路：Chat LLM →  ReAct Agent → Workflow/Multi Agent → Harness Agent
  > **Agent 是 “任务执行者 / 智能体逻辑”；Agent Harness 是承载、运行、管控 Agent 的调度底座（运行环境）**
  ### Agent项目最重要的三大工程
  - Prompt Engineering：重点是提示词该怎么写，模型才能更容易给出想要的结果
  - Context Engineering：动态构建知识，记忆，RAG,解“决模型看什么”的问题，减少幻觉，提高检索命中率
  - Harness Engineering:重点构建整个运行环境，解决了模型怎么把长链路任务稳定做完的系统级问题
  ### Harness的六层结构
  - (1)上下文精细化 Context Refinement
    - 上下文过滤
    - 上下文压缩
    - 上下文剪裁
    - 上下文注入
    - 状态恢复
    - 记忆检索
  - (2)工具系统
    - SanitizeToolInputsMiddleware:工具执行前清洗参数，比如路径，gitee URL,PR编号
    - ToolErrorMiddleware:捕获工具异常，转为结构化ToolMessage
    - MessageSanitizeMiddleware:清理异常tool_call历史，防止模型请求400
    - AgentRunLimitTracker:限制工具调用次数和运行时间
  - (3)执行编排
    - 在执行过程中决定：先做什么，后做什么，什么时候转交SubAgent,什么时候调用工具，什么时候等待用户确认，什么时候结束任务
  - (4)记忆与状态
  - (5)约束与恢复
    - 给Agent设置边界，并在出错后可恢复
    - 操作权限约束
    - 恢复机制1：工具失败转
    - 恢复机制2：循环调用保护
    - 恢复机制3：用户确认机制
  - (6)评估与观测
    - 观察Agent中间做了什么，为什么这么做，工具有没有失败，结果是否符合预期,Langfuse评估观测闭环
  ### 上下文精细化
  > 用户输入 → task_intent.py任务分类 → 代码开发/代码审查/方案设计/问答核查 → 生成动态系统提示词 → 根据repo_url定位仓库记忆 → 注入仓库背景 → 清晰历史消息和tool_calls → 保持记忆/
  ### 执行编排
  > 用户输入 → 任务分类 → 主Agent任务转交判断 → 拆解生成任务计划 → 调用工具、调用skills,等待确认
  ### 记忆与状态

## 面试题
  ### 1.Agent项目
  ### 3.你的Agent项目为什么要使用subAgent构架，有什么特点
## Agent和Agent Harness的关系
**Agent 是 “任务执行者 / 智能体逻辑”；Agent Harness 是承载、运行、管控 Agent 的调度底座（运行环境）。**

- **Agent**：是具备思考、规划、选择工具、循环执行、反思校验能力的智能体本身。
核心逻辑：接收问题 → 思考 → 决定要不要调用工具（RAG、查库、MinerU 解析文档）→ 拿到结果 → 判断是否继续，直到任务完成。
Agent 关心：**我要做什么、下一步选哪个工具、怎么回答用户**。
- **Agent Harness（智能体运行框架）**：是一套给 Agent 提供运行规则的基础设施。
它负责：状态保存、节点流转、分支判断、循环控制、超时、最大迭代次数、日志追踪、异常兜底、工具路由、记忆调度。
Harness 关心：**流程怎么走、状态怎么存、循环怎么停、出错怎么处理**。

### 关系类比

- Agent = 司机（会思考、判断、选择路线）
- Agent Harness = 汽车 + 交通规则（提供方向盘、刹车、里程统计、限速，约束司机不能无限绕圈）

### 代码层面的关系

像 LangGraph、Spring AI Graph、CrewAI 内置调度器，本身就是 Agent Harness：

- 你在 Harness 里面定义节点（规划节点、检索节点、校验节点），写好 Agent 的思考逻辑；
- Harness 驱动这个 Agent 跑 ReAct 循环、来回跳转、保存中间状态；
- 没有 Harness 也可以手写简单 Agent（自己写循环、判断），但复杂场景容易失控。

### 两种常见形态

1. **简单 Agent**：`ChatClient + @Tool + ToolCallingAdvisor`，框架自带简易 harness，不需要显式图定义。
2. **复杂 Agent（多跳、多子 Agent、分支校验）**：依赖独立图式 Harness（LangGraph / Spring AI Graph）做编排。

### 面试口述版

Agent 是具备规划、工具调用、反思能力的智能体；Agent Harness 是它的运行底座，负责状态流转、循环控制、流程调度、异常和停止条件。Agent 负责 “思考业务”，Harness 负责 “管控流程”。