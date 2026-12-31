## 一、LangGraph入门
  ### 1.1 基本概念
  > 图Grapth是由Edge和Node组成的按照特定顺序执行的工作流。输入是state,输出的是加工后的state，所以图就是加工处理state的流水线
  - **State状态**：整个工作流中流转的数据
  - **Node节点**：工作流中的关键 工作步骤，用函数来定义，主要任务是加工处理State中的数据
  - **Edge边**：把各个节点连接起来的路径，是控制工作流走向的关键
  ### 1.2 节点Node
  > 节点是图的执行单元，用来加工数据，多数情况下节点就是一个Python函数
  ```py
    def my_node(state:State) -> dict :
      # c从state读取数据，执行计算逻辑（可以调用LLM,工具，数据库等）
      return {"age":new_age}
  ```
  ### 1.3 自定义Reducer
  ```py
    def add_reducer(old, new):
      return old + new
    class CustomReducerState(TypeDict):
      count: int
      nodes: Annotated[list[str], add_reducer]
  ```
  ### 1.4 边
  > 边可以定义图中节点的执行顺序，连接节点，形成图
  - normal edge:串行和并行
  - conditional edge
  ### 1.5 工具调用
  - 工具节点获取AIMessage中的tool_calling信息，根据工具名寻找并调用工具，封装ToolMessage,更新到state的messages中
  ### 1.6 workflow工作流
  - 顺序执行
  - 并行执行
  - 路由Routing
  - Orchestrator-worker + send API：编排器-工作者模型。
  - Evaluator-Optimizer:评估-优化循环
  - 字体嵌套
## 二、图的状态(State)管理
  > 状态的定义实际上是在声明状态的Schema,后者是状态字段的完整描述。官方推荐三种定义Schema的方式：TypedDict(字典),dataclass(注释),Pydantic
  ### 2.1 三种方式对比
  - (1)Pydantic对格式要求最严格，如果模型返回的内容不符合结构化Schema的要求。则输出`validationError`
  - (2)输入字段不匹配
    - TypeDict将输入字段视为字典的`key`,不匹配时抛出`keyError`异常
    - dataclass:将输入字段视为类的`属性`,不匹配时抛出`TypeError`异常
    - Pydantic：对输入字段进行校验，不匹配时抛出`validationError`异常
  - (3)节点返回字段不匹配：图节点返回的是对于状态的更新，如果返回字段和状态字段不匹配，上述三种Schema定义方式的行为是统一的：状态更新会被忽略
  ```py
    # =====================方式一=====================
    from typing import TypeDict

    # 1.State：定义共享数据结构
    class SimpleState(TypeDict):
      name:str
      greeting:str
    # =====================方式二=====================
    from dataclasses import dataclass
    from typing import Annotated


    @dataclass
    class OverAllState:
        logs: Annotated[list[str], add]
        cur_id:str

    def node_1(state: OverAllState) -> OverAllState:
        pre_id = state.cur_id
        return OverAllState(
            logs = state.logs + ['node_1运行完毕'],
            cur_id = pre_id + ",node_1"
        )
    # =====================方式三=====================
  ```
  ### 2.2 State Reducer
  > State Reducer是LangGraph用于合并状态更新的核心机制，在langGraph的stateGraph中，每一个节点可以读取和写入共享状态，而reducer定义了如何将多个节点对同一状态键的更新合并
  - (1)Reducer的核心特征：
    - 函数签名：`(value, value) -> value`,接收当前值和更新值，返回合并后的新值
    - 注解定义：通过`Annotated[Type, reducer_function]`为状态键值指定Reducer
    - 默认行为：未指定Reducer的状态键使用覆盖策略 
    ```py
      def add_reducer(old, new):
        return old + new
    ```
  - (2)将Reducer和状态字段关联：**Annotated[Type, reducer_function]**
    ```py
      from typing import TypeDict, Annotated
      class OverAllState(TypeDict):
        logs: Annotated[list[str], my_reducer]
        cur_id: str
    ```
  - (3)常用内置Reducer函数
    - **operator.add**
    - **langgraph.graph.message.add_messages**
    ```py
      from operator import add
      print(f"{add(1,2) = }")

      from langchain.messages import SystemMessage,HumanMessage,AIMessage
      from langgraph.graph.message import add_messages
      left = [
          SystemMessage(content="你是一个专业的翻译",id = '1'),
          HumanMessage(content="你好",id = '2'),
          AIMessage(content="你好,我是一名专业的翻译",id = '3')
      ]

      right = [
          HumanMessage(content="我是老师，你是学生",id = '2'),
          AIMessage(content="好的我知道了",id = '3'),
          HumanMessage(content="你是谁", id='4'),
          AIMessage(content="我是学生",id = '5'),
          HumanMessage(content="你是学生吗", id='1'),
      ]

      merged = add_messages(left, right)
      print(merged)
    ```
  - (4)默认行为：如果某个state字段没有显示定义Reducer,langgraph会使用默认的状态更新行为，后一次更新会替换前一次 
  - (5)节点中调用状态
    - 图节点中读取State
    - 图节点更新State：如果节点没有返回某个字段，langGraph会保留它的原有状态值，返回了就更新(有reducer和无reducer)
    - overwrite绕过reducer:告诉langgraph本次状态更新不走该字段原本定义的Reducer,而是直接用新值覆盖状态中的旧值
  - (6)节点的并行执行
  ```py
    from time import sleep
    from typing import TypedDict, Annotated
    from operator import add
    from langgraph.graph import START,END
    from langgraph.graph import StateGraph
    from langgraph.types import Overwrite


    class OverAllState(TypedDict):
        logs:Annotated[list[str], add]
        # 如果出现并行节点同时更新状态，往下游节点传递的时候，必须要有reducer函数
        cur_id:str

    def node_1(state:OverAllState) -> OverAllState:
        for k,v in state.items():
            print(f"1{k}: {v}")
        return {
            "logs": ["node_1运行完毕"],
        }

    def node_2(state:OverAllState) -> OverAllState:
        for k,v in state.items():
            print(f"2{k}: {v}")
        return {
            "logs": Overwrite(["node_2运行完毕"])
        }

    def node_3(state:OverAllState) -> OverAllState:
        # sleep(1)
        for k,v in state.items():
            print(f"3{k}: {v}")
        return {
            "logs": ["node_3运行完毕"],
        }

    def node_4(state:OverAllState) -> OverAllState:
        # sleep(2)
        for k,v in state.items():
            print(f"4{k}: {v}")
        return {
            "logs": ["node_4运行完毕"],
        }

    builder = StateGraph(OverAllState)

    builder.add_node("node_1", node_1)
    builder.add_node("node_2", node_2)
    builder.add_node("node_3", node_3)
    builder.add_node("node_4", node_4)
    builder.add_edge(START, "node_1")
    builder.add_edge("node_1", "node_2")
    builder.add_edge("node_2", "node_3")
    # builder.add_edge("node_2", "node_4")
    builder.add_edge("node_3", "node_4")
    builder.add_edge("node_4", END)

    graph = builder.compile()
    result = graph.invoke({"logs":["START"], "cur_id":"start"})
    print("="* 30, "-> result <-", "=" * 30)
    print(result)
  ```
  ### 2.3 Multi Schema用法
  > LangGraph支持一个图中使用多个状态Schema,用于区分图的外部输入，外部输出，内部共享状态以及节点间的临时状态
  > 常见的状态包括：全局状态，输入状态，输出状态，私有状态
  - (1)常见状态
    - **全局状态**：图内部主要是一个的状态，创建StateGraph时传递给state_schema参数，它通常包括图运行时需要 读写的大部分字段
    - **输入状态**：图对外接收输入时使用的状态。
    - **输出状态**：图最终对外返回结果时使用的状态
    - **私有状态**：图内部节点之间传递的临时状态
  - (2)设计规范
    - 节点函数应明确入参类型和返回类型
    - 节点函数中不应该访问入参状态中不存在的字段
  - (3)源码层面的约束
   - 私有状态通常在调用add_node()添加节点时，根据节点入参类型注解被记录
  ### 2.4 预定义状态
  > LangGraph提供的预定义状态类型`langgraph.graph.message`
  - MessagesState
  - AgentState

---

### 三、控制流
  ### 3.1 顺序结构
  - (1)**add_edge**
  - (2)**add_sequence**:构建一组按顺序执行的节点
  - (3)**省略指向END的边**,最后一步指向end的边可以省略
    ```py
      builder.add_node("node_a", node_a)
      builder.add_node("llm_node", llm_node)
      builder.add_edge(START, "node_a")
      builder.add_edge("node_a", "llm_node")
      builder.add_edge("llm_node", END)
      # ============add_squence=================
      builder.add_edge(START, "node_a")
      builder.add_sequence(['node_a','llm_node'])
      builder.add_edge("llm_node", END)
    ```
  ### 3.2 分支结构-1-静态分支
  - (1)**并行节点**：并行节点是最简单的静态分支形式。当多个节点都从同一个上游节点触发时，它们会在同一个超步被激活。
    ```py
      builder.add_edge("START", "node_a")
      builder.add_edge("START", "node_b")
    ```
  - (2)**条件分支**:add_conditional_edges：用于从某个上游节点出发，根据运行时状态选择下游节点
    - source:条件的起始节点
    - path：路由规则，是一个可执行对象，通常是函数
    - path_map：路由规则的返回值到真实节点名之间的映射关系。path_map为可选参数，path_map = {"node_a": "node_a", "node_b":"node_b"}
    ```py
      def node_a(state:OverAllState) -> OverAllState:
          poem = model.invoke([f"写一首关于{state['topic']}主题的诗"]).content
          return {
              "poem": poem,
          }

      def node_b(state:OverAllState) -> OverAllState:
          joke = model.invoke([f"写一个关于{state['topic']}主题的笑话"]).content
          return {
              "joke": joke,
          }

      def route(state:OverAllState) -> Literal["node_a", "node_b"]:
          if "诗" in state["content_type"]:
              return "poem"
          else:
              return "joke"

      builder = StateGraph(state_schema=OverAllState)

      builder.add_node("node_a", node_a)
      builder.add_node("node_b", node_b)
      builder.add_conditional_edges(START, route, path_map = {
          "poem":["node_a", "node_c"],
          "joke": "node_b",
      })
      builder.add_edge("node_a", END)
      builder.add_edge("node_b", END)
    ```
  - (3)**映射多节点**：add_conditional_edges也支持一次路由到多个下游节点
    ```py
      def route(state:OverAllState) -> Swquence[Literal["node_a", "node_b", "node_c"]]:
          if "诗" in state["content_type"]:
              return "poem"
          else:
              return "joke"
    ```
  - (4)defer node execution:defer = True适合最后执行的收尾节点
    ```py
      builder.add_node("audit_node", audit_node, defer = True)
    ```
  ### 3.3 分支结构-2-动态分支
  > 根据当前状态，输入数据或者中间结果决定要出发哪些下游任务，常见用法包括`Send`和`Command`
  - Send:动态扇出任务、数据
  - Command(goto=...)运行时跳转到下游节点
  - (1)并行节点：Send + `add_conditional_edges()`,可以用于动态扇出任务。扇出是指一个上游节点像扇子一样，向外分发出多个下游任务
    ```py
      def __init__(self, node:str, arg:Any) -> None:
        self.node = node # node：待启动的下游节点名称，必须是已经在状态图中注册的合法名称
        self.arg = arg # 传递给下游节点的信息，仅对node指向的节点可见，通常应该是私有状态。每个send实例
    ```
  - (2)条件分支：Command(goto=...),Command接收两个四个参数：update,goto,graph,resume
  ### 3.4 多分支汇聚-1-静态扇入
  - (1)与触发
  - (2)或触发
  ```py
    builder.add_edge(["node_c","node_d"],"node_e")
  ```
  ### 3.5 多分支汇聚-2-动态扇入-MapReduce结构
  > MapReduce包含两个核心阶段：Map映射阶段，Reduce归约阶段(将多个子任务产生的中间结果进行汇总，合并或者聚合得到最终结果)
  ### 3.6 循环结构
  - (1)静态实现
  - (2)动态实现
  ### 3.7 递归限制
  > 限制单次图运行时允许最大步数 
  - 主动退出,RemainingSteps:剩余步数
  - 异常中断-被动退出
  ```py
    try:
      graph.invoke({}, config = {"recursion_limit":10})
    except GraphRecursionError as e:
      logger.info("抛出异常")
  ``` 
## 四、节点执行与容错机制

  ### 4.1
  | 问题/场景    | 对应机制              | 机制类型     | 说明 |
  |--------------|-----------------------|--------------|-------------|
  | **临时故障** | 重试Retry             | 节点容错机制 | 网络都懂，接口偶发失败时可以通过重试机制 |
  | **超时**     | 超时设置Timeout       | 节点容错机制 | ❌ 不需要 |
  | **异常恢复** | 异常处理Error Handing | 节点容错机制 | ❌ 不需要 |
  | **重复计算** | 缓存cache             | 节点容错机制 | 低（基本概念即可） |
  ### 4.2 LangGraph的异常处理机制
  - (1)retries
    - max_attempts
    - initial_interval:表示第一次重试前的等待时间
    - backoff_factor：表示重试间隔的增长倍数
    - jitter
    - retry_on 
  - (2)Timeouts:超时控制
  - (3)error handling:错误处理
  ```py
    builder.add_node("node_a", node_a,retry_policy = RetryPolicy(max_attempts = 3, jitter = False))
    builder.add_node("node_a", node_a, timeout = TimeoutPolicy(run_timeout = 60))
    builder.add_node("node_a", node_a,retry_policy = RetryPolicy(max_attempts = 3), error_handler = handle_api_error)
  ```
## 五、节点缓存
  ### 5.1 节点缓存适用场景
  > 节点缓存通常适用于同时满足以下条件的场景
  - 1.节点函数具有确定性:相同输入应该产生相同输出
  - 2.节点执行成本较高
  - 3.相同输入会重复出现：例如多次调式图
  - 4.输入能够被缓存键函数稳定处理
  ### 5.2 缓存配置方法
  ```py
    # 第一步：为节点配置cache_policy
    builder.add_node("node_a", node_a, cache_policy = cachePolicy(ttl = 10))
    # 第二步：编译图时启用缓存后端
    graph = builder.compile(cache = InMemorycache())
  ```

---
## 六、持久化机制与可恢复执行
  ### 6.1 持久化机制
  > langgraph内置了持久化机制,将图在某个时刻的快照checkpoint保存在基于内存的存储或者数据存储中.
  - 保存的是什么？图在某个时刻的状态快照，也就是`checkpoint`
  - 保存到哪里去？基于内存的`InMemorySaver`或者数据库存储，比如`postgresSaver`
  - 如何区分不同会话？通过`thread_id`区分不同的执行线程
  - 开发者看到的是什么？开发者只能通过`get_state()`和`get_state_history()`查看checkpoint的开发者视图`StateSnapShot`
  ### 6.2 可恢复执行
  > 可恢复执行依托于持久化机制，使用场景包括多轮对话，中断恢复，失败恢复
  ```py
    # 基于内存的检查点存储器
    checkpointer = InMemorySaver()
    graph = builder.compile(checkpointer)

    config = {"configure":{"thread_id":"chapter_1"}}
    graph.invoke({"messages":[HumanMessage("你好，我是lisa")]}, config = config)
  ```
  ### 6.3 持久化模式
  > LangGraph支持三种持久化模式，采用不同的检查点保存时机
  - exit：运行退出时写入
  - async：每个超步末尾写入主检查点，任务完成后写入中间结果，后台异步写入
  - sync:同步模式，进入下一个超步之前等待当前主检查点的写入任务完成
  
  ### 6.4 查看历史检查点
  - (1)查看完整历史检查点列表
  - (2)查看最新检查点
  - (3)根据ID查看特定检查点
  ```py
    # 查看完整历史检查点列表
    history_checkpoints - list(graph.get_state_history(config = config))
    print(history_checkpoints)
    # 查看最新检查点
    latest_history_pointer = graph.get_state(config = config)
    print(latest_history_pointer)
    # 根据ID查看特定检查点
    target_config = {
      "configurable":{
        "thread_id": config["configurable"]["thread_id"],
        "checkpoint_id": checkpoint_id
      }
    }
    specific_history_checkpoint = graph.get_state(config = target_config)
    print(specific_history_checkpoint)
  ```
  ### 6.5 失败后恢复运行
  - 错误恢复运行
  ### 6.6 time travel检查点回溯
  > 检查点回溯有两种形式：`Replay`和`Fork`
  - (1)Replay:检查点重放，回到某个历史检查点，沿着原先的执行路径重新执行后续节点
  - (2)Fork:检查点分叉，回到某个历史检查点，修改状态，从该位置创建一条新的执行分支
  ```py
    before_router_checkpoint = next(h for h in history_checkpoints if h.next == ("router_node",))

    change_input = graph.update_state(
      config = before_router_checkpoint.config,
      values = {"user_input":"帮我写一个荷花的笑话"},
      as_node = START
    )
    graph.get_state(change_input)
    # 改状态跳过某些节点
    skip_router_config = graph.update_state(
      config = before_router_checkpoint.config,
      values = {"topic":"狸花猫","mode":"笑话"},
      as_node = "router_node"
    )
    print(skip_router_config)
  ```

## 七、图记忆管理
  > Agent的三种记忆：短期记忆，长期记忆，运行时上下文
  - 短期记忆：通过运行时状态state访问,并由检查点存储器checkpointer保存，它按照thread_id组织，可以实现线程内的记忆共享
  - 长期记忆：通过长期记忆存储器store访问和存储
  - 运行时上下文：通过上下文对象context访问，只对本次调用生效，不会被持久化
  ### 7.1 Node总结：LangGraph的节点
  - (1)节点的本质：LangGraph的节点通常是一个可调用对象，最常见额是同步或者异步Python函数
  ```py
    
  ```
  - (2)节点函数的完整形态:LangGraph可以在运行时注入运行时配置，运行时对象和流式写入器等参数。普通图节点通常使用以下四个参数：
    - state：输入节点的图状态
    - config：状态图的运行时配置，它是一个RunnableConfig实例
    - runtime：状态图的运行时对象，可以通过它访问运行时上下文，长期记忆存储器等信息。
    - writer：流式写入器，通常用于自定义流式输出
    ```py
      def node(state:State, config: RunnableConfig, runtime: Runtime[Context]) -> State:
    ```
    - 编译图时传入checkpointer，并在调用时传入config，可以在节点中通过config间接访问当前调用的配置信息，如thread_id
    - 编译图时传入store后，可以在节点中通过runtime.store访问长期记忆存储器
    - 初始化状态图时传入context_schema,并在调用时传入context后，可以在节点中通过runtime.context访问运行时上下文
  - (3)节点的触发和执行
  
## 八、中断
  > LangGraph提供了两种中断机制：动态中断和静态中断
  ### 8.1 动态中断
  > 动态中断允许用户在图执行过程中设置暂停点，等待外部输入后再继续执行，提供了人机交互接口。中断通过interrupt()实现
  - 启动中断：配置检查点存储器，设置thread_id
  - 恢复中断:
  - 常见使用模式
    - (1)基础HITL模式:调用interrupt()可以暂停状态图的执行，并等待外部输入后恢复运行，因此它是实现HITL的核心机制
    - (2)多个并行中断
    - (3)审批模式
    - (4)审核与编辑模式
    - (5)工具执行审批模式
    - (6)单节点串行中断模式
    - 
  ```py
    prompt = res["__interrupt__"][0].value
    print(prompt)
    username = input(prompt)
    resume_res = graph.invoke(Command(resume= username), config= config)
    print(resume_res)
  ```
  ### 8.2 静态断点
  > 静态断点分为编译时设置断点和调用时设置断点两种。
  ```py
    # 编译时设置断点
    graph = builder.compile(
      checkpointer = checkpointer,
      interrupt_before = ["node_a", "node_b"],
      interrupt_after = ["node_a", "node_b"],
    )
    # 调用时设置断点
    res = builder.invoke(
      {},
      config = config,
      interrupt_before = ["node_a", "node_b"],
      interrupt_after = ["node_a", "node_b"],
    )
  ```

## 九、项目部署
  ### 9.1 langsmith
  ### 9.2 AgentChatUI是langchain-ai的另一个开源框架
  
## 十、工具调用
  ### 10.1 用ToolNode工具节点处理工具调用
  ```py
    builder = StateGraph(state_schema= OverAllState)
    builder.add_node("llm_node", llm_node)
    builder.add_node("tool_node", ToolNode(tools = tools))
  ```
  ### 10.2 进阶用法：ToolRuntime介绍
  ### 10.3 工具节点执行与容错机制
  - 实现重试机制
  - 实现缓存机制
  ```py
    def wrap_tool_call(request, execute):
      cache_key = (tool_name, tool_args)
      cache = global_cache.get(cache_key)

      if cache:
        logger.info("{}调用缓存命中", tool_name)
        tool_msg = {}
      else:
        tool_msg = execute(request)
        logger.info("将{}的调用结果写入缓存，tool_name")
        global_cache[cache_key] = tool_msg.content
      return tool_msg
  ```

## 十一、流式执行
  > 一边执行，一边产生事件，一边向调用方返回结果
  ### stream_mode
  - values
  - updates:
  - messages
  - checkpoints
  - tasks
  - debug
  - custom,用户自定义输出
  ```py
    for chunk in graph.stream({initial_state:"初始状态"}, stream_mode = ["values"])
  ```
  ### astream_events:用于异步获取图运行时产生的Runnable事件
  ```py
    for chunk in graph.stream({initial_state:"初始状态"}, stream_mode = ["values"])
    asynv for chunk in graph.astream()
  ```
## 十二、子图
  ### 子图嵌入方式
  - 节点函数中调用子图：subgraph.invoke(),父子图状态完全隔离
  - 子图直接作为父图节点：add_node("name", compiled_subgraph),父子图共享状态字段
  ```py
    # =======节点函数中调用子图============
    class ParentState(TypedDict):
    input_text :str
    cleaned_text:str

    def call_subgraph(state:ParentState) -> ParentState:
      input_text = state["input_text"]
      res = subgraph.invoke({"raw_text":input_text})
      cleaned_text = res["punctuted_text"]
      return {
          "cleaned_text": cleaned_text,
      }

    parent_builder = StateGraph(state_schema= ParentState)
    parent_builder.add_node("call_subgraph", call_subgraph)
    parent_builder.add_edge(START, "call_subgraph")
    parent_builder.add_edge( "call_subgraph", END)
    # =======子图直接作为父图节点：add_node============
    parent_builder = StateGraph(state_schema= OverAllState)
    parent_builder.add_node("subgraph_node", subgraph)
    parent_builder.add_edge(START, "subgraph_node")
    parent_builder.add_edge( "call_subgraph", END)
  ```
  ### 12.2 持久化策略
  - per-invocation:checkpoint
  - per-thread
  - stateless