## Harness
  > Harness的进化之路：Chat LLM →  ReAct Agent → Workflow/Multi Agent → Harness Agent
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
  