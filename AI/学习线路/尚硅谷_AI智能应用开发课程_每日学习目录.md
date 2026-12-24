# 尚硅谷最新「AI 智能应用开发」培训课程：内容、章节与每日学习目录

> **重要说明（先读）**
> 1. 尚硅谷（atguigu）2026 年与 AI 智能应用开发相关的最新旗舰课程主要有三套，名称相近、内容高度重叠：
>    - **《AI 全能开发》**（Vibe Coding + 智能体，官方标注 **5.5 个月**，9 大阶段）——主推的"AI 全端全栈"就业课，`atguigu.com/aicoding`
>    - **《大模型 AI 全栈工程师》**（9 大阶段 + 选修大模型全套算法课）——`atguigu.com/fsllm`
>    - **《大模型 / 人工智能培训》**（9 大阶段、18 个企业级项目、含最详细的"关键技术清单"）——`atguigu.com:8080/ai`
>    - 另有 **《大模型（极速版）》**（RAG + 智能体，4 个月）及免费视频教程《企业级 Agent 应用与 Skills 开发实战》《小智医疗 LangChain4J》等。
> 2. **与你第一轮视频的直接关联**：你之前看的 B 站《智能客服系统》视频中反复出现的 `atguy_ai` 包、`atgpt` 命令、Rasa 二次开发、DIET 多任务模型、Rule+TED 混合对话策略、对话栈、Flow、命令系统，正是尚硅谷这套课程体系里的核心项目 **「项目二：电商小二（Harness+单智能体）」** 及其前置的对话系统原理部分。`atguy` 即尚硅谷（atguigu）的缩写。
> 3. 尚硅谷官网**公开到「9 大阶段 + 每项关键技术清单 + 18 个项目 + 5.5 个月时间线」**，**不发布精确到"第 N 天学哪一节"的逐日课表**。本报告先给出官方原样的阶段与完整章节，再结合 5.5 个月时间线整理出**逐日参考排期（Day 1–120）**，已明确标注为参考拆分。

---

## 第一部分：课程定位与 4 大核心能力

- **培养目标**：AI 时代的全端全栈开发者，Vibe Coding + 智能体一课贯通产品 / 开发 / 测试 / 运维，"一人可抵千军万码"。
- **四大能力**：①智能体开发能力 ②全栈开发能力 ③大模型开发能力 ④工程化落地能力。
- **周期**：官方《AI 全能开发》约 **5.5 个月**（另有 4 个月极速版）。
- **项目库**：18 个企业级实战项目，涵盖电商、医疗、教育、金融、文旅、音频、工业、通用等领域，项目之间彼此关联、闭环。

---

## 第二部分：官方 9 大阶段与完整章节（关键技术清单）

### 阶段一：Python 核心基础 — AI 开发必备编程能力（考试一）
1. Python 环境与 IDE 高阶配置
2. 基础语法、流程控制
3. 字符串 / 列表 / 字典 / 集合等容器
4. 函数、递归、匿名函数、文件 IO
5. 面向对象全体系（封装 / 继承 / 多态、多继承、设计模式、魔术方法）
6. 异常机制、模块打包工程化
7. 深浅拷贝、property、装饰器、元类、垃圾回收等高阶语法
8. 多线程 / 进程 / 协程并发、Socket 网络编程、Starlette 框架
9. 正则表达式
10. 综合项目：愤怒的小鸟、客户信息管理系统

### 阶段二：工程底座与数据分析 — 环境、数据库、容器与数据处理实战（考试二）
- **Linux 基础 & Shell**：Linux 环境部署、核心命令；Shell 脚本编程（变量、流程控制、自定义函数、文本处理、正则实战）
- **MySQL**：安装使用、SQL 语句、库/表操作、约束、多表操作、开窗函数、远程连接
- **Docker**：安装、镜像/容器管理与核心命令实操
- **FastAPI**：FastAPI + Uvicorn、SQLAlchemy ORM 整合、接口开发、小型项目与部署
- **Numpy**：Anaconda、Jupyter、数组体系、切片索引、矩阵运算、统计、向量化运算
- **Pandas**：Series/DataFrame、导入导出、数据清洗、缺失值处理、concat/merge、分组聚合、apply、时间序列、Matplotlib/Seaborn 可视化

### 阶段三：大模型算法基石 — 深度学习 & NLP（考试三）
- **数学基础**：高数（导数、偏导、梯度）；线代（向量、矩阵运算、逆矩阵）；概率论（常见分布、贝叶斯、极大似然）
- **深度学习**：ML/DL 概念；PyTorch 环境、张量、自动微分、线性回归；激活函数、多层神经网络；损失函数、梯度下降（MSE/交叉熵）；精确率/准确率/召回率/F1；反向传播、链式求导；权重初始化、正则化、过/欠拟合、学习率衰减、梯度消失爆炸
- **NLP 核心**：NLP 导论；中英文分词、词向量；RNN、Seq2Seq；Attention 注意力机制；Transformer 架构、训练推理与翻译案例

### 阶段四：智能体架构与工程落地 — Agent 框架核心开发（考试四）
- **智能体架构**：提示词入门、LLM Agent 构成、工具配置、规划执行、LLM 记忆机制
- **LangChain 框架**：框架基础；模型 IO、提示模板、输出解析、函数调用、Chains、Memory；ReAct 范式 Agent、RAG 检索链路；**电商商家对话助手项目实战**
- **LangGraph 框架**：图范式思想、State/Node/Edge；图构建编译、持久化记忆、可控智能体、流式输出；**内部文档查询助手案例**
- **智能体工程化**：Agent 提示词工程、自定义 Tool、会话状态管理、Trace 可观测性；RAGA 评测体系、RAG 典型问题调优、故障分析；Agent 服务器规划（向量模型/重排序/大模型推理服务部署、多模型服务拆分上线）

### 阶段五：RAG 应用开发实战 — 检索增强知识库构建（考试五）
- **Git / Github / Gitee / Gitlab**：安装配置、本地库、基本操作、工作流
- **Nginx**：安装配置、静态资源、反向代理、负载均衡、SpringCloud 网关负载均衡实战
- **项目一：掌柜智库（RAG 知识库）**：LangGraph 可插拔 RAG 工作流 + MinerU/OCR 解析图文 PDF + Milvus/稀疏检索/Neo4j 多路召回 + 多策略切片 + HyDE + BGE-Rerank + RAGAS 评测；支撑电商售后设备故障语义问答
- **项目实战一：RAG 知识库实战（多行业五选一）**：好医智库（医疗）/ 伴学智库（教育）/ 倾听智库（在线音频）/ 金融智库（金融）/ 美途智库（文旅），独立完成可溯源 RAG 工作流与全链路评测

### 阶段六：大模型高阶算法 — 微调、强化学习与多模态开发实战（考试六）
- **大模型原理**：GPT-1→ChatGPT 演进；架构演进（RoPE、MHA/MQA/GQA、MoE、RMSNorm）；预训练/SFT/偏好机制；推理机制（prefill/decode、KV-Cache、贪心/束搜索/温度/TopK/TopP）
- **大模型微调**：微调流程（选型/数据工程/训练方法/训练/评估）；全参微调、LoRA/QLoRA；意图识别与槽位抽取案例对比；分布式训练（数据/流水线/张量/专家并行、ZeRO）
- **部署 & 量化 & GPU 调优**：硬件评估与显存；Continuous Batching、PagedAttention、FlashAttention；FP8/INT8/INT4、GPTQ、AWQ；vLLM/SGLang/TensorRT-LLM 与 OpenAI 兼容 API；Qwen 单卡/多卡/量化部署与 TTFT/TPOT/Tokens/s 调优
- **强化学习**：MDP、蒙特卡罗、策略梯度；GRPO、DPO；RLHF-DPO 训练智能客服；DeepSeek-R1 复刻、Text2SQL、思维链医疗助手、Agentic RL、tool call 强化学习微调
- **多模态核心原理**：多模态概论、ViT 从零实现图像分类、VLM 视觉大语言模型
- **前沿智能体工程**：Harness Engineering（管控框架、记忆分层、技能生命周期）、Loop Engineering（Think-Act-Observe 循环、容错回滚、自我修正）、多智能体设计模式（协作范式、消息总线、角色划分、冲突处理）、Redis
- **项目二：电商小二（Harness+单智能体）**：基于 Rasa 深度二次开发，Sparse+Dense 双路特征融合、DIET 多任务模型、Rule+TED 混合对话策略、长上下文注意力记忆、自定义 Action 与外部 API（订单/物流读写）——**即你第一轮视频对应的项目**
- **项目实战二：智能客服项目实战（五选一）**：尚医/知学/倾听/金融/美途助手
- **项目实战三：微调实战**（掌柜智库 or 电商小二）
- **项目三：智数归因平台（Harness+多智能体）**：DataAgent + AttributionAgent 架构、NL2SQL 自助取数 + 多模型归因、Qdrant/ES/MySQL/Redis、Cypher/CoT/MCP、React+TS+SSE+WebSocket 可视化

### 阶段七：多智能体高阶实战 — 企业复杂 AI 系统构建（考试七）
- **项目四（三选一）**：
  - 舆情分析（多智能体+Harness）：分布式爬虫采集、BERT/sentiment_agent 情感研判、GraphRAG、热度计算、多级预警、Vue3+ECharts
  - 零售促销（多智能体+Harness）：ReAct 角色 Agent + DeepAgent 主管-专家委派、BM25 词项 RAG、PostgreSQL 双库隔离、证据冻结、人工审批、复盘案例 RAG 复用
  - 市场罗盘：SOP 动态任务编排、双模态推理引擎、联网搜索/NL2SQL/代码解释器、SSE 思考可视化
- **项目五（二选一）**：
  - 工程调研助手（Loop Engineering）：LangGraph StateGraph + Checkpoint 断点持久化、后台 Worker 任务队列、Git 仓库读取与证据链分析、Next.js
  - 电商运营助手（多智能体+Harness）：商品诊断、图文视频素材生成、投放方案推荐与复盘、多模态大模型与异步任务调度

### 阶段八：Vibe Coding 综合项目实战 — 端到端项目攻坚
- **Vibe Coding**：自然语言驱动开发，Claude Code、Cursor、Codex；从模糊需求到落地
- **Skill 体系**：Skill 定义/生命周期/注册/检索/编排/复用/构建、与 AI 工具集成、迭代与版本管理、MCP
- **项目实战四（六选二）**：
  - 商城风控（RiskAgent、Deep-Risk 三阶段思维链、Qdrant+ES 混合召回、风险因子剪枝、HyDE）
  - 万应助手（3C 售后多智能体、Orchestrator 中控、Text-to-SQL、领域 RAG、MCP 地图 LBS、Vue3）
  - 自动化漏洞挖掘与验证系统（Docker 沙箱、WebSocket、JWT、状态图多安全 Agent、PoC 验证）
  - 智能体中台（RAG 知识库管理平台、RBAC/ACL、FAQ、会话审计、Qdrant、Vue3）
  - ETL-Agent（Harness）：Agent+Harness+Workflow、SeaTunnel Zeta、Tool Broker、PDP、Outbox、幂等、HITL
  - 企业合同审批 Agent（Hermes）：OCR/PDF/Word 解析、YAML 配置规则、幂等控制、审计埋点

### 阶段九：就业冲刺 — 大牛引路，冲击大厂
- 对标招聘需求全方位复习；简历撰写与投递指导；1V1 模拟面试；每日面试复盘与谈薪技巧；企业内推；入职后技术老师持续答疑

> 另有 **选修：大模型全套算法课程**（录播，按需答疑），覆盖模型训练/强化学习/多模态等算法拔高内容。

---

## 第三部分：5.5 个月官方时间线（按月）

| 月份 | 阶段 | 技术栈 | 实战项目 |
|---|---|---|---|
| 第 1 个月 | 阶段一 Python 基础 | Python 语法、PyCharm、面向对象、异常、网络编程 | 愤怒的小鸟、客户信息管理系统 |
| 第 1.5 个月 | 阶段二 系统架构与数据服务 | Linux、Shell、Docker、MySQL、FastAPI、SQLAlchemy | FastAPI+SQLAlchemy 高性能 Web 服务 |
| 第 2 个月 | 阶段三 大模型应用开发 | Prompt、RAG 基础、Coze/Dify、Python 调用、Ollama/Xinference | 商户运营管家、自媒体助手 |
| 第 3 个月 | 阶段四 LangChain & RAG 架构 | LangChain、LangGraph、RAGAS、GraphRAG、MinerU | 掌柜智库、行业垂直智库（五选一） |
| 第 3.5 个月 | 阶段五 智能体项目实战 | Rasa 深度定制、DIET、Rule+ML、NL2SQL、AsyncIO | 电商小二、行业垂直助手（五选一）、掌柜问数 |
| 第 4 个月 | 阶段六 大模型微调 | 全参/LoRA/QLoRA、HuggingFace、DeepSpeed、vLLM、EvalScope | HuggingFace/Unsloth 微调 + vLLM 服务化部署 |
| 第 4.5–5.5 个月 | 阶段七 Vibe Coding 项目实战 | Cursor、Vue3+Element Plus、Spring Cloud、RabbitMQ、Redis、ES、小程序、Docker、Jenkins | 硅谷商城、行业 Vibe Coding 实战（六选一） |
| 穿插/后期 | 前沿热点技术融合 | Hermes Agent、OpenClaw、Agent Runtime/Host | 自我改进型 Agent、常驻型 AI 助手 |
| 结课 | 就业冲刺 | 技术串讲、项目复盘、简历、模拟面试 | 高频面试题解析、1V1 指导 |

---

## 第四部分：逐日参考排期（Day 1–120，参考拆分）

> 按 5.5 个月 ≈ 120 个学习日折算，依据各阶段技术点顺序拆分；**非官方逐日课表**，仅供按天自学排期参考。

### 阶段一：Python 核心基础（Day 1–16）
| 天 | 学习内容 |
|---|---|
| Day 1 | Python 环境、IDE 高阶配置、基础语法、变量与运算符 |
| Day 2 | 流程控制（分支、循环、break/continue） |
| Day 3 | 字符串、列表、元组 |
| Day 4 | 字典、集合、容器公共操作与推导式 |
| Day 5 | 函数定义调用、参数、返回值、递归、匿名函数 |
| Day 6 | 文件 IO、异常处理、模块与包 |
| Day 7 | 面向对象：类与对象、封装、魔术方法 |
| Day 8 | 继承、多态、多继承、设计模式入门 |
| Day 9 | 高阶语法：深浅拷贝、property、装饰器、元类、垃圾回收 |
| Day 10 | 多线程、多进程、协程并发 |
| Day 11 | Socket 网络编程、Starlette 框架、正则表达式 |
| Day 12 | 综合项目一：愤怒的小鸟（逻辑实现） |
| Day 13 | 综合项目二：客户信息管理系统（CRUD） |
| Day 14 | 阶段一查漏补缺与代码规范 |
| Day 15 | 阶段一综合练习 |
| Day 16 | **考试一**（阶段测评） |

### 阶段二：工程底座与数据分析（Day 17–28）
| 天 | 学习内容 |
|---|---|
| Day 17 | Linux 环境部署与核心命令、Shell 脚本编程 |
| Day 18 | MySQL 安装、SQL 语句、库表操作、约束 |
| Day 19 | MySQL 多表操作、开窗函数、远程连接 |
| Day 20 | Docker 安装、镜像/容器管理与实操 |
| Day 21 | FastAPI + Uvicorn、接口开发 |
| Day 22 | SQLAlchemy ORM 整合、小型项目与部署 |
| Day 23 | Anaconda、Jupyter、Numpy 数组与矩阵运算 |
| Day 24 | Pandas Series/DataFrame、导入导出、数据清洗 |
| Day 25 | Pandas 合并、分组聚合、apply、时间序列 |
| Day 26 | Matplotlib / Seaborn 可视化 |
| Day 27 | FastAPI+SQLAlchemy 高性能 Web 服务实战 |
| Day 28 | **考试二**（阶段测评） |

### 阶段三：大模型算法基石（Day 29–44）
| 天 | 学习内容 |
|---|---|
| Day 29 | 数学基础：高数（导数/偏导/梯度）、线代（向量/矩阵） |
| Day 30 | 概率论（分布、贝叶斯、极大似然） |
| Day 31 | ML/DL 概念、PyTorch 环境、张量操作、自动微分、线性回归 |
| Day 32 | 激活函数、多层神经网络、损失函数、梯度下降（MSE/交叉熵） |
| Day 33 | 评估指标（精确率/准确率/召回率/F1）、反向传播、链式求导 |
| Day 34 | 网络优化：权重初始化、正则化、过/欠拟合、学习率衰减、梯度消失爆炸 |
| Day 35 | NLP 导论、中英文分词、词向量 |
| Day 36 | RNN、Seq2Seq、Attention 注意力机制 |
| Day 37 | Transformer 架构、训练推理、翻译案例 |
| Day 38 | 阶段三综合复盘与算法练习 |
| Day 39 | 深度学习/NLP 案例实战 |
| Day 40 | 算法基石查漏补缺 |
| Day 41 | 阶段三项目练习 |
| Day 42 | 阶段三综合训练 |
| Day 43 | 阶段三复习 |
| Day 44 | **考试三**（阶段测评） |

### 阶段四：智能体架构与工程落地（Day 45–60）
| 天 | 学习内容 |
|---|---|
| Day 45 | 提示词入门、LLM Agent 构成、工具配置、规划执行、记忆机制 |
| Day 46 | LangChain 基础、模型 IO、提示模板、输出解析、函数调用 |
| Day 47 | LangChain Chains、Memory、ReAct 范式 Agent、RAG 检索链路 |
| Day 48 | 电商商家对话助手项目实战 |
| Day 49 | LangGraph 图范式、State/Node/Edge、图构建编译 |
| Day 50 | LangGraph 持久化记忆、可控智能体、流式输出 |
| Day 51 | 内部文档查询助手案例 |
| Day 52 | Agent 提示词工程、自定义 Tool、会话状态管理、Trace 可观测性 |
| Day 53 | RAGA 评测体系、RAG 典型问题调优、故障案例分析 |
| Day 54 | Agent 服务器规划：向量/重排序/大模型推理服务部署、多模型拆分上线 |
| Day 55 | 智能体工程化综合实战 |
| Day 56 | 阶段四项目打磨 |
| Day 57 | 阶段四综合练习 |
| Day 58 | 阶段四复习 |
| Day 59 | 阶段四答疑 |
| Day 60 | **考试四**（阶段测评） |

### 阶段五：RAG 应用开发实战（Day 61–76）
| 天 | 学习内容 |
|---|---|
| Day 61 | Git / Github / Gitee / Gitlab 与工作流 |
| Day 62 | Nginx 安装、静态资源、反向代理、负载均衡实战 |
| Day 63 | 项目一「掌柜智库」需求与架构、MinerU+OCR 图文 PDF 解析 |
| Day 64 | 掌柜智库：Milvus+稀疏检索+Neo4j 多路召回、多策略智能切片 |
| Day 65 | 掌柜智库：HyDE、BGE-Rerank、LangGraph 可插拔 RAG 工作流 |
| Day 66 | 掌柜智库：RAGAS 全链路评测与效果调优 |
| Day 67 | 项目实战一：行业垂直智库五选一（好医/伴学/倾听/金融/美途）上 |
| Day 68 | 行业垂直智库实战：可溯源 RAG 工作流与多路召回 |
| Day 69 | 行业垂直智库实战：知识库处理、检索与生成调优 |
| Day 70 | 行业垂直智库实战：RAG 全链路评测与迭代 |
| Day 71 | 行业垂直智库实战：收尾与答辩准备 |
| Day 72 | RAG 高阶技术专题（多路召回/切片/HyDE/Rerank） |
| Day 73 | RAG 效果调优与 badcase 分析 |
| Day 74 | 多模态文档处理综合 |
| Day 75 | 阶段五项目复盘 |
| Day 76 | **考试五**（阶段测评） |

### 阶段六：大模型高阶算法与对话业务系统（Day 77–96）
| 天 | 学习内容 |
|---|---|
| Day 77 | 大模型原理：GPT 演进、RoPE、MHA/MQA/GQA、MoE、RMSNorm |
| Day 78 | 预训练/SFT/偏好机制；推理机制（prefill/decode、KV-Cache、采样策略） |
| Day 79 | 微调流程、全参微调、LoRA/QLoRA；意图识别与槽位抽取案例对比 |
| Day 80 | 分布式训练（数据/流水线/张量/专家并行、ZeRO）与调参实战 |
| Day 81 | 部署基础、Continuous Batching、PagedAttention、FlashAttention |
| Day 82 | 模型量化（FP8/INT8/INT4、GPTQ、AWQ）、vLLM/SGLang/TensorRT-LLM |
| Day 83 | Qwen 单卡/多卡/量化部署与 TTFT/TPOT/Tokens/s 性能调优 |
| Day 84 | 强化学习理论（MDP、蒙特卡罗、策略梯度）、GRPO、DPO |
| Day 85 | RLHF-DPO 训练智能客服、DeepSeek-R1 复刻、Agentic RL |
| Day 86 | 多模态：ViT 从零实现图像分类、VLM 视觉大语言模型 |
| Day 87 | Harness Engineering、Loop Engineering、多智能体设计模式、Redis |
| Day 88 | 项目二「电商小二」：Rasa 二次开发、Sparse+Dense 特征融合、DIET 多任务模型 |
| Day 89 | 电商小二：Stories 建模、Rule+TED 混合对话策略、长上下文记忆 |
| Day 90 | 电商小二：Action Selection、自定义 Action、外部 API（订单/物流） |
| Day 91 | 项目实战二：行业智能客服五选一（尚医/知学/倾听/金融/美途）上 |
| Day 92 | 行业智能客服实战下 + 对话模型特征调优 |
| Day 93 | 项目实战三：微调实战（掌柜智库 or 电商小二）数据工程与 LoRA/QLoRA |
| Day 94 | 微调实战：训练、部署与效果评估 |
| Day 95 | 项目三「智数归因平台」：DataAgent/AttributionAgent、NL2SQL、归因分析 |
| Day 96 | **考试六**（阶段测评） |

### 阶段七：多智能体高阶实战（Day 97–108）
| 天 | 学习内容 |
|---|---|
| Day 97 | 项目四（三选一）舆情分析：分布式采集、BERT 情感研判、GraphRAG、预警 |
| Day 98 | 项目四（三选一）零售促销：ReAct + DeepAgent、BM25 RAG、证据冻结、人工审批 |
| Day 99 | 项目四（三选一）市场罗盘：SOP 编排、双模态推理、SSE 思考可视化 |
| Day 100 | 所选项目四开发与联调（上） |
| Day 101 | 所选项目四开发与联调（下） |
| Day 102 | 项目五（二选一）工程调研助手：StateGraph、Checkpoint、Worker 队列 |
| Day 103 | 项目五（二选一）电商运营助手：多模态生成、异步任务调度 |
| Day 104 | 所选项目五开发与联调（上） |
| Day 105 | 所选项目五开发与联调（下） |
| Day 106 | 多智能体项目 review 与优化 |
| Day 107 | 阶段七项目答辩准备 |
| Day 108 | **考试七**（阶段测评） |

### 阶段八：Vibe Coding 综合项目实战（Day 109–116）
| 天 | 学习内容 |
|---|---|
| Day 109 | Vibe Coding：Claude Code、Cursor、Codex，从模糊需求到落地 |
| Day 110 | Skill 体系定义/生命周期/注册/检索/编排/复用/版本管理、MCP |
| Day 111 | 项目实战四（六选二）商城风控 / 万应助手 启动 |
| Day 112 | 项目实战四（六选二）自动化漏洞挖掘 / 智能体中台 启动 |
| Day 113 | 项目实战四（六选二）ETL-Agent / 合同审批 Agent 启动 |
| Day 114 | 所选两个 Vibe Coding 项目开发与集成（上） |
| Day 115 | 所选两个 Vibe Coding 项目开发与集成（下） |
| Day 116 | 端到端项目测试、运维部署上线 |

### 前沿热点融合 + 就业冲刺（Day 117–120）
| 天 | 学习内容 |
|---|---|
| Day 117 | 前沿热点：Hermes Agent（自我改进型）、OpenClaw（常驻型助手）、Agent Runtime/Host |
| Day 118 | 技术串讲、18 个项目复盘、面试高频考点梳理 |
| Day 119 | 简历优化、项目亮点包装、1V1 模拟面试 |
| Day 120 | 谈薪技巧、企业内推、结业 |

---

## 第五部分：18 个企业级项目总览

| # | 项目 | 类型/方向 |
|---|---|---|
| 1 | 掌柜智库 | RAG 知识库（LangGraph 可插拔工作流、MinerU/OCR、Milvus、Neo4j、RAGAS） |
| 2 | 智能体中台 | 企业级本地知识库管理平台（RBAC/ACL、Qdrant、Vue3） |
| 3 | 电商小二 | 任务型智能客服（Rasa 二次开发、DIET、Rule+TED，**对应你第一轮视频**） |
| 4 | 智数归因平台（掌柜问数） | NL2SQL + 多模型归因（DataAgent/AttributionAgent） |
| 5 | 舆情分析 | 多 Agent + Harness（情感研判、GraphRAG、预警） |
| 6 | 市场罗盘 | 多智能体深度研判（SOP 编排、SSE 可视化） |
| 7 | 工程调研助手 | Loop Engineering（StateGraph、Checkpoint、证据链） |
| 8 | 电商运营助手 | 多模态智能工作台（素材生成、投放复盘） |
| 9 | RAG 知识库实战 | 行业五选一（好医/伴学/倾听/金融/美途智库） |
| 10 | 智能客服实战 | 行业五选一（尚医/知学/倾听/金融/美途助手） |
| 11 | 模型微调实战 | 掌柜智库 or 电商小二模型微调 |
| 12 | 全栈项目实战 | 硅谷商城（前端/后端/小程序/AI 集成/运维） |
| 13 | 商城风控 | RiskAgent、Deep-Risk 三阶段思维链、Qdrant+ES |
| 14 | 万应助手 | 3C 售后多智能体（Orchestrator、Text-to-SQL、MCP LBS） |
| 15 | 自动漏洞挖掘与验证系统 | 多安全 Agent、Docker 沙箱、PoC 验证 |
| 16 | ETL-Agent | Agent+Harness+Workflow、SeaTunnel Zeta、HITL |
| 17 | 合同审批助手 | Hermes、OCR/PDF/Word、YAML 规则引擎、审计 |
| 18 | 零售促销 | 多智能体+Harness、DeepAgent 委派、证据冻结、复盘 RAG |

---

## 第六部分：核心知识点速查

- **编程与工程底座**：Python 全体系、Linux/Shell、MySQL、Docker、FastAPI/SQLAlchemy、Numpy/Pandas、Git、Nginx、Redis
- **算法基石**：高数/线代/概率、PyTorch、CNN/RNN/Seq2Seq/Attention/Transformer、分词与词向量
- **Agent 框架**：Prompt 工程、LangChain（Model IO/Chains/Memory/ReAct/Agents）、LangGraph（State/Node/Edge/Checkpoint/Command）、MCP、Skill、Harness Engineering、Loop Engineering、多智能体协作
- **RAG**：文档解析（MinerU/OCR）、切块、Embedding、Milvus/Qdrant/ES/Neo4j、多路召回、HyDE、BGE-Rerank、GraphRAG、RAGAS/RAGA 评测
- **对话系统**：Rasa 二次开发、Sparse+Dense 特征融合、DIET 多任务、Rule+TED 混合策略、对话状态/对话栈/Flow/命令系统（**第一轮视频核心**）
- **微调与部署**：全参/LoRA/QLoRA、DeepSpeed/ZeRO、SFT/DPO/GRPO/RLHF、量化（FP8/INT8/INT4/GPTQ/AWQ）、vLLM/SGLang/TensorRT-LLM、PagedAttention/FlashAttention
- **多模态**：ViT、VLM、图文音视频生成
- **Vibe Coding**：Claude Code、Cursor、Codex、Skill、全栈前后端（Vue3/SpringBoot/SpringCloud/小程序/CI-CD）

---

*资料来源：尚硅谷官网 atguigu.com/aicoding、atguigu.com/fsllm、atguigu.com:8080/ai 课程大纲页及官方《AI 全能开发课程全新上线！》《Vibe Coding + Agent 实战》等发布。官方未公开逐日课表，逐日排期为参考拆分；课程持续迭代，具体以官方最新课表为准。*
