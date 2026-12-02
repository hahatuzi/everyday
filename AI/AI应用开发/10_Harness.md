## Harness
  > Harness的进化之路：Chat LLM →  ReAct Agent → Workflow/Multi Agent → Harness Agent
  ### Agent项目最重要的三大工程
  - Prompt Engineering：重点是提示词该怎么写，模型才能更容易给出想要的结果
  - Context Engineering：动态构建知识，记忆，RAG,解“决模型看什么”的问题，减少幻觉，提高检索命中率
  - Harness Engineering:重点构建整个运行环境，解决了模型怎么把长链路任务稳定做完的系统级问题
  ### Harness的六层结构
  - 上下文精细化 Context Refinement
    - 上下文过滤
    - 上下文压缩
    - 上下文剪裁
    - 上下文注入
    - 状态恢复
    - 记忆检索
  - 工具系统
  - 执行编排
    - 在执行过程中决定：先做什么，后做什么，什么时候转交SubAgent,什么时候调用工具，什么时候等待用户确认，什么时候结束任务
  - 记忆与状态
  - 评估与观测
    - 观察Agent中间做了什么，为什么这么做，工具有没有失败，结果是否符合预期
  - 约束与恢复
    - 给Agent设置边界，并在出错后可恢复
  ### 上下文精细化
  > 用户输入 → task_intent.py任务分类 → 代码开发/代码审查/方案设计/问答核查 → 生成动态系统提示词 → 根据repo_url定位仓库记忆 → 注入仓库背景 → 清晰历史消息和tool_calls → 保持记忆/