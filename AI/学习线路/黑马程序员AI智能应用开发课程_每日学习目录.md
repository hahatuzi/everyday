# 黑马程序员「AI 智能应用开发」培训课程：内容、章节与每日学习目录

> **重要说明（先读）**
> 1. 黑马程序员 2026 年围绕 AI 应用开设了几套定位不同的课程，名称相近，容易混淆：
>    - **AI 应用与智能体开发**（线下脱产，**95 天，8 大阶段**，Java + Python 全栈 + AI 工程化）——目前官方主推的"AI 智能应用开发"就业学科，也是唯一给出**明确按天分配**的体系。
>    - **AI 大模型开发（Python）**（线下，**100 天**，入门试学班 + 高手班，偏 Python/RAG/Agent/微调/多模态）——**你上一轮看的《智能客服系统》视频就属于这套体系**（LangGraph + GraphRAG + 命令系统 + 智能客服）。
>    - **AI 智能应用开发学习路线图**（10 个阶段，Java + Python + AI 全栈，线上/自学路线）。
> 2. 官方公开的最细粒度是「**阶段/模块 + 天数 + 主讲章节/知识点**」，**并不发布精确到"第 N 天学哪一节"的逐日课表**。下面先给出官方原样的阶段天数与完整章节，再据此整理出**逐日参考目录（Day 1–95）**，并明确标注为参考拆分，方便你按天规划学习。
> 3. 课程持续迭代（2026 年已升级到 V8.0 / 融入 Vibe Coding、Harness、MCP、A2A 等），不同校区、开班期次的具体章节会有微调。

---

## 第一部分：95 天「AI 应用与智能体开发」官方阶段总览

| 阶段 | 名称 | 天数 | 核心内容 |
|---|---|---|---|
| 阶段一 | AI 零代码入门（Vibe Coding 零代码 AI 应用开发） | **9 天** | 大模型通识、高阶提示词工程、Vibe Coding、Coze 平台、多模态智能体搭建与发布 |
| 阶段二 | 全栈开发基础（AI 应用全栈开发基础） | **12 天** | Python 语法/面向对象/数据库、Java SpringBoot + Vue3 全栈、接口开发与工程规范 |
| 阶段三 | RAG 智能体核心开发 | **10 天** | LangChain、LangGraph、SpringAI、Milvus 向量库、RAG、多智能体工作流、Docker/Linux 部署 |
| 阶段四 | 单体 AI 工程实战 | **22 天** | 单体商用项目、WMS 智能仓储、养老家政智能服务、大模型幻觉治理、权限与日志异常 |
| 阶段五 | 微服务智能体实战 | **20 天** | Spring Cloud Alibaba、图数据库+向量库融合、分布式 AI、物流/保险行业智能体 |
| 阶段六 | 传统项目 AI 智能化升级 | **12 天** | 智能招聘中台、在线教育 AI 赋能、知识图谱、语义检索优化、AgentCenter |
| 阶段七 | 模型微调与私有化部署 | **5 天** | LoRA 轻量化微调、BERT 调优、vLLM 推理封装、私有化部署、性能评估 |
| 阶段八 | 求职面试专项特训 | **5 天** | 简历打磨、项目包装、技术面试真题、全真模拟面试、岗位投递 |
| **合计** | | **95 天** | 全程实战驱动，配套 10+ 商用级项目 |

---

## 第二部分：各阶段详细章节目录（官方主线）

### 阶段一：Vibe Coding 零代码 AI 应用开发（9 天）
- **AI 通识**：智能应用架构（前端→后端→Agent→大模型）、大模型/多模态、Token 词元、API Key、计费基础
- **Vibe Coding 氛围编程**：自然语言生成代码、需求拆解、报错回贴与局部迭代
- **提示词工程**：Prompt 结构、高阶写法、Skills 技能包（SKILL.md、触发描述、按需加载）
- **Coze 平台**：工作流 WorkFlow、插件、知识库 RAG、数据库、多模态与批量任务、智能体发布
- **阶段实战案例**：简历评估、面试录音分析、面试题生成、私人家庭医生

### 阶段二：AI 应用全栈开发基础（12 天）
- **Python 编程基础**：基础语法、数据容器、函数与模块、面向对象、异常处理、文件操作
- **AI 应用实战**：大模型基础知识、HTTP 协议、DeepSeek 调用、FastAPI 基础、会话管理、多轮对话
- **数据库**：MySQL 数据库、SQLAlchemy、数据库集成
- **Java 全栈**：Java 基础、SpringBoot3、Vue3、ElementPlus、MyBatis/MyBatisPlus、JWT 令牌、Maven、Linux、Docker、阿里云 OSS
- **阶段实战案例**：AI 智能伴侣项目、轻客管家 / Tlias 智能管理

### 阶段三：RAG 智能体开发（10 天）
- **LangChain 框架**：核心组件（Models/Prompts/Chains/Indexes/Memory/Agents）、MCP 协议、RuntimeContext、Multi-Agent
- **Agentic RAG**：RAG 原理及文档、文档加载与文本切分、嵌入模型、Milvus 向量数据库及检索、数据召回、RAG 评估
- **LangGraph 智能体编排**：自定义 Agent、会话记忆、HITL 人工介入、工作流编排、子图嵌套
- **项目部署**：Linux 运维体系、Docker 容器化全套
- **阶段实战案例**：《保险精品汇》智能保险顾问、Multi-Agent 智能客服

### 阶段四：AI 工程化 — 基础 & 项目实战（22 天）
- **Java 基础与工程化**：开发环境/IDE、Java 基础语法/容器/API、Maven、SpringBoot 项目架构、MybatisPlus 代码生成
- **AI 原生开发**：Cursor、Claude Code、AI Skills、SpringAI 智能化升级传统项目
- **全栈全流程**：前后端分离、权限认证、小程序登录、核心业务模块、NLP 问答助手、RAG 知识库系统、IOT 技术方案、ELK 日志
- **低代码方向**：Jeecgboot 快速构建、MCP 服务抽离、第三方物流系统对接
- **项目（三选一/组合）**：轻客管家、AI 星海智伴、AI 星辰 WMS（智能仓储物联网、并发安全、海量数据）

### 阶段五：AI 工程化 — 微服务智能体实战（20 天）
- **Spring Cloud Alibaba 微服务**：Nacos（注册/配置中心）、OpenFeign、Sentinel（限流熔断降级）、网关、RabbitMQ/SpringAMQP、分布式事务、Redis 高级、ElasticSearch
- **AI 深度融合业务**：LLM + System Prompt 登录风控（MCP）、Neo4j 图数据库路线规划、LangChain LLM+Tool 运费计算智能体、BERT 物品分类两级推理、LangGraph 五节点智能推荐、LLM+XGBoost 调度预测、XGBoost 运单优先级与 Redis ZSet 队列
- **工程化**：Jenkins 自动化部署、多级缓存、任务调度、消息队列、分库分表、K8s
- **项目（任选/组合）**：智链云途、云岚到家、四方保险、天机学堂、神领物流

### 阶段六：企业级项目智能化升级（12 天）
- **智聘云图（LLM 招聘知识图谱智能检索系统）**：职位数据清洗标准化、LLM 要素抽取与 Prompt、知识图谱构建、LangGraph 图谱智能体、搜索意图识别与过滤、ElasticSearch 分域检索与相关性排序、图谱增强召回与 badcase 优化、Kafka+Flink+ES/Redis 近实时同步、LoRA SFT + DPO 微调、vLLM 服务化、Redis 多级缓存
- **AgentCenter（智能体服务中台）**：LangChain/LangGraph、Spring Cloud Gateway 统一网关、Prompt 工程、Tool Calling、Routing Agent、A2A 协议、MCP 协议、6 种智能体架构模型、会话记忆、对接 EduRAG、天机学堂 AI 助手

### 阶段七：AI 应用评估与模型微调（5 天）
- **微调基础**：微调/RAG/Prompt 适用场景、LLaMA-Factory、法律咨询数据构造、Qwen 基座微调、分类路由与 LoRA 调优
- **BERT 文本分类**：训练/验证/测试集划分、LoRA 原理（rank/target_modules/alpha）、多版本效果对比调参
- **对话优化与偏好学习**：SFT 指令微调、多轮对话数据构造、Chat Template 与 Loss Mask、DPO 偏好优化
- **评估与部署**：LLM-as-Judge 自动评估、微调模型 + 法条 RAG 融合、vLLM OpenAI 兼容接口、FastAPI 封装服务

### 阶段八：求职面试专项特训（5 天）
- 简历打磨、项目亮点包装、技术面试真题演练、全真模拟面试、弱化培训痕迹、岗位投递指导

---

## 第三部分：逐日学习目录（Day 1–95，参考拆分）

> 依据官方各阶段天数与知识点先后顺序拆分，供按天自学排期参考；实际开班以校区课表为准。

### 第 1 周（Day 1–9）｜阶段一：零代码 AI 应用开发
| 天 | 学习内容 |
|---|---|
| Day 1 | AI 通识：智能应用架构、大模型/多模态、Token 与计费、API Key；Vibe Coding 理念 |
| Day 2 | 高阶提示词工程：角色设定、结构化输出、思维链、Skills 技能包 |
| Day 3 | Coze 平台入门：智能体创建、插件、变量与数据库 |
| Day 4 | Coze 工作流 WorkFlow：节点、分支、循环、代码节点 |
| Day 5 | Coze 知识库 RAG：文档分段、检索、私有数据治理 |
| Day 6 | 多模态与批量任务处理、智能体发布 |
| Day 7 | 实战：简历评估 + 面试题生成 |
| Day 8 | 实战：面试录音分析 + 私人家庭医生 |
| Day 9 | 阶段一复盘与闯关测评、综合智能体发布 |

### 第 2–3 周（Day 10–21）｜阶段二：全栈开发基础
| 天 | 学习内容 |
|---|---|
| Day 10 | Python 基础语法、输入输出、运算符、流程控制 |
| Day 11 | Python 数据容器（str/list/tuple/set/dict）与操作 |
| Day 12 | Python 函数、模块、文件操作、异常处理 |
| Day 13 | Python 面向对象（类/对象/封装/继承/多态） |
| Day 14 | HTTP 协议、大模型基础、DeepSeek API 调用 |
| Day 15 | FastAPI 基础、接口开发、请求与响应模型 |
| Day 16 | MySQL 数据库、SQLAlchemy、CRUD 与数据库集成 |
| Day 17 | 会话管理、多轮对话、AI 应用工程规范 |
| Day 18 | Java 基础语法、IDEA、Maven 项目管理 |
| Day 19 | SpringBoot3 后端架构搭建、MyBatisPlus |
| Day 20 | Vue3 前端、ElementPlus、前后端分离联调 |
| Day 21 | 阶段实战：AI 智能伴侣 / 轻客管家、阶段测评 |

### 第 4 周（Day 22–31）｜阶段三：RAG 智能体核心开发
| 天 | 学习内容 |
|---|---|
| Day 22 | LangChain 核心组件：Models、Prompts、Chains |
| Day 23 | LangChain Indexes、Memory、文档加载与文本切分 |
| Day 24 | Embedding 嵌入模型、向量库原理 |
| Day 25 | Milvus 向量数据库搭建、索引与检索 |
| Day 26 | RAG 原理与全流程实现、数据召回与重排 |
| Day 27 | RAG 评估、Query 改写与检索优化 |
| Day 28 | LangGraph 基础：State、Node、Edge、会话记忆 |
| Day 29 | Multi-Agent 工作流编排、HITL 人工介入、子图嵌套 |
| Day 30 | Linux 运维体系、Docker 容器化部署 |
| Day 31 | 阶段实战：《保险精品汇》智能保险顾问 / Multi-Agent 智能客服 |

### 第 5–8 周（Day 32–53）｜阶段四：单体 AI 工程实战（22 天）
| 天 | 学习内容 |
|---|---|
| Day 32 | 单体项目环境搭建、IDE 与工程规范 |
| Day 33 | Java 基础强化、容器与常用 API |
| Day 34 | Maven 多模块管理、SpringBoot 项目基础架构 |
| Day 35 | MybatisPlus 代码生成与数据操作 |
| Day 36 | AI 原生开发：Cursor / Claude Code / AI Skills |
| Day 37 | SpringAI 智能化升级传统项目 |
| Day 38 | 前后端分离、权限认证（SpringSecurity/Shiro） |
| Day 39 | 小程序登录、核心业务模块开发 |
| Day 40 | NLP 问答助手设计与实现 |
| Day 41 | RAG 知识库系统搭建 |
| Day 42 | 大模型幻觉治理、AI 健康评估 |
| Day 43 | IOT 技术方案与设备对接 |
| Day 44 | ELK 日志管理、异常处理机制 |
| Day 45 | Dify 搭建智能体、低代码平台（Jeecgboot） |
| Day 46 | MCP 服务抽离与第三方物流系统对接 |
| Day 47 | 仓储物联网并发安全、海量数据处理 |
| Day 48 | 智能分析、环境监测核心模块 |
| Day 49 | 项目需求分析与数据库设计 |
| Day 50 | 接口设计与架构设计 |
| Day 51 | 多项目业务模块开发与联调 |
| Day 52 | 系统优化、第三方接口对接、项目管理（Git/禅道） |
| Day 53 | 阶段项目验收与测评 |

### 第 9–12 周（Day 54–73）｜阶段五：微服务智能体实战（20 天）
| 天 | 学习内容 |
|---|---|
| Day 54 | 微服务核心理论、Spring Cloud Alibaba 架构 |
| Day 55 | Nacos 注册中心与配置中心 |
| Day 56 | OpenFeign 服务调用、Sentinel 流量控制与熔断降级 |
| Day 57 | 网关（路由/鉴权）、Spring Cloud Gateway |
| Day 58 | RabbitMQ / SpringAMQP 消息队列 |
| Day 59 | 分布式事务、Redis 高级、ElasticSearch |
| Day 60 | 微服务生产级解决方案与面试题 |
| Day 61 | AI 赋能开发：LLM + System Prompt 登录风控（MCP） |
| Day 62 | Neo4j 图数据库路线规划 |
| Day 63 | LangChain LLM+Tool 运费计算智能体 |
| Day 64 | BERT 物品分类模型训练与两级推理架构 |
| Day 65 | 规则优先 + LLM 兜底机构类型识别 |
| Day 66 | LLM 多维成本因子修正与安全阀设计 |
| Day 67 | LangGraph 五节点智能推荐网点 |
| Day 68 | LLM + XGBoost 快递员调度预测 |
| Day 69 | XGBoost 运单优先级评分与 Redis ZSet 队列 |
| Day 70 | XGBoost 运输延误预测与模型训练闭环 |
| Day 71 | Jenkins 自动化部署、多级缓存、任务调度 |
| Day 72 | 行业项目业务（保险保费/收益计算、教育优惠券、分布式中间件） |
| Day 73 | 阶段项目验收与测评 |

### 第 13–14 周（Day 74–85）｜阶段六：企业级项目智能化升级（12 天）
| 天 | 学习内容 |
|---|---|
| Day 74 | 智聘云图项目架构、职位数据清洗与标准化 |
| Day 75 | LLM 职位要素抽取与 Prompt 工程 |
| Day 76 | 招聘知识图谱构建与数据导入 |
| Day 77 | LangGraph 图谱智能体开发 |
| Day 78 | 搜索意图识别、意图过滤、ElasticSearch 分域检索与相关性排序 |
| Day 79 | 图谱增强召回与 badcase 优化、结果可解释性输出 |
| Day 80 | Kafka + Flink + ES/Redis 近实时数据同步 |
| Day 81 | LoRA SFT 指令微调与 DPO 偏好优化 |
| Day 82 | vLLM 服务化部署、KV Cache/半精度推理、Redis 多级缓存 |
| Day 83 | AgentCenter：LangChain/LangGraph、统一网关、Prompt/Tool Calling |
| Day 84 | Routing Agent、A2A 协议、MCP 协议、6 种智能体架构模型 |
| Day 85 | 对接 EduRAG、天机学堂 AI 助手综合实战与测评 |

### 第 15 周（Day 86–90）｜阶段七：模型微调与私有化部署（5 天）
| 天 | 学习内容 |
|---|---|
| Day 86 | 微调/RAG/Prompt 适用场景、LLaMA-Factory、数据构造与质量检查 |
| Day 87 | BERT 文本分类、数据集划分、LoRA 原理（rank/target_modules/alpha） |
| Day 88 | Qwen 基座模型微调实战、分类路由、SFT 指令微调、DPO 偏好优化 |
| Day 89 | vLLM 推理加速、OpenAI 兼容 API、FastAPI 封装服务、LLM-as-Judge 评估 |
| Day 90 | 模型版本管理、灰度发布、监控与回滚、阶段测评 |

### 第 16 周（Day 91–95）｜阶段八：求职面试专项特训（5 天）
| 天 | 学习内容 |
|---|---|
| Day 91 | 简历精细化打磨、项目亮点包装 |
| Day 92 | 后端与分布式架构面试真题演练 |
| Day 93 | 大模型微调、RAG 与 Agent 面试真题演练 |
| Day 94 | AI 部署面试题、全真模拟面试 |
| Day 95 | 弱化培训痕迹、岗位投递与内推指导、结业 |

---

## 第四部分：补充——「AI 大模型开发（Python）」100 天体系（你上一轮视频所属体系）

官方页面公布了该体系的**模块天数与详细章节**（入门试学班 + 高手班，合计 100 天）：

| 模块 | 课时 | 主要章节 / 项目 |
|---|---|---|
| 1. 大模型开发入门（试学班） | 8 天 | AI 项目与环境搭建、WorkBuddy 智能体工具、Python 基础语法/控制语句/容器/函数/文件与异常、提示词工程、Agent Skills、VibeCoding 实现 AIGC 内容智造工作台 |
| 2. 大模型语言进阶 | 10 天 | Python 容器/函数/文件、面向对象、高阶语法（深浅拷贝/闭包/装饰器/网编/多进程多线程/正则）、SQL 数据库（MySQL/Redis）、Pandas/Numpy |
| 3. 提示词工程 | 2 天 | 大模型发展史与幻觉成因、提示词五大原则、云端 API 调用（百炼/openai 库）、角色划分、提示词安全攻防、金融文本分类/抽取/匹配项目 |
| 4. 智能体平台开发 | 6 天 | Dify 智能法律助手（法律咨询/案件分析/合同分析/资费查询四模块）、Dify 电商智能分析「数智通」（Text2SQL + RAG + ECharts 可视化） |
| 5. 大模型核心开发技术 | 13 天 | 机器学习概述/主要步骤/经典算法、深度学习架构与优化、经典网络、PyTorch、NLP 入门、RNN/LSTM/GRU、Transformer、迁移学习 |
| 6. NewsCompass 投满分项目 | 7 天 | 随机森林基线、FastText、BERT 优化、模型量化/剪枝/知识蒸馏、基于大模型文本分类 |
| 7. 大模型 RAG 开发 | 1 天 | LangChain 模型层 Models、提示词层 Prompts、工具与智能代理 Agents（ReAct / Function Calling） |
| 8. RAG 项目（2 选 1） | 8 天 | ①职业教育 EduRAG 智慧问答（FAQ vs RAG、MySQL/Redis/Milvus、BM25、混合检索、BERT 查询分类、HyDE/子查询、FastAPI+Gradio）②人力资源 RAG 简历推荐（Pydantic 配置、父子块切分、OCR、Milvus+ES+MongoDB、CrossEncoder 重排、Ragas 评估） |
| 9. 大模型智能体定制开发 | 1 天 | LangGraph（State/Node/Edge/Checkpoint/Reducer/Command/并行）、LangFuse 链路追踪 |
| 10. Agentic Workflow（2 选 1） | 8 天 | ①EduAgent 多智能体（五层架构、四大 Agent 状态机、MiniLM+LLM 路由、MCP、HITL）②星通通用智能体（LangChain 1.0、LangSmith、Tavily、SiliconFlow、MinIO、MCP） |
| 11. Agent Loop（3 选 1） | 6 天 | 中医知识图谱 Agent（Neo4j+Faiss+LangGraph）、智能旅游多 Agent（A2A）、SmartCloud 云服务系统（Orchestrator + 多 Agent + MCP + Saga） |
| 12. Agent Harness | （官网未列明天数） | Vibe Coding→SDD 规范驱动、OpenClaw 架构与多渠道 Agent、HeiMaClaw 系统级 Agent（MCP+飞书） |
| 13. 大模型微调开发基础 | （官网未列明天数） | Transformer 架构、迁移学习、主流模型（GPT/DeepSeek/QWen）运行机制 |
| 14. 大模型微调综合项目（2 选 1） | （官网未列明天数） | ①亚马逊电商商品聚合大模型（主动学习、双塔召回+交叉精排、对比学习、LoRA 变体、LlamaFactory、vLLM）②黑马直聘搜索推荐（LoRA/QLoRA/SFT/DPO、LangGraph、知识图谱、Kafka+Flink、vLLM/SGLang） |
| 赠送：图像分析基础 | — | CNN、ResNet、YOLO、图像分类与分割 |
| 赠送：多模态大模型应用开发 | — | CLIP、Diffusion、Stable Diffusion、LoRA/ControlNet、Qwen 图文理解、ms-SWIFT |

> 其中「**第 7~10 模块 + 第 14 模块（黑马直聘）**」与上一轮《智能客服系统》视频中的 **DU 对话理解、结构化命令、对话栈、Flow 流程引擎、多策略（Flow+Search）、RAG/GraphRAG、LangGraph 编排、Agent 总控、LoRA 微调参数** 高度对应。

---

## 第五部分：核心知识点速查（面试/复习抓手）

- **架构层**：NLU Pipeline vs 端到端 vs LLM 驱动混合架构；多策略优先级；Flow 工作流 + 对话栈状态机
- **提示词与结构化输出**：Prompt 五大原则、幻觉四解、JSON/结构化命令输出、Function Calling
- **RAG 体系**：切块、Embedding、向量库（Milvus/Faiss）、混合检索、BM25、Rerank、Query 改写、HyDE、Multi-Query、GraphRAG、RRF、Ragas 评估
- **Agent 体系**：LangChain/LangGraph（State/Node/Edge/Conditional/Command/Checkpoint/Reducer/Send/HITL）、MCP、A2A、Multi-Agent、ReAct
- **微调与部署**：全参/PEFT/LoRA/QLoRA、SFT、DPO、数据划分与 loss、vLLM（KV Cache/PagedAttention）、量化（GPTQ/AWQ）、FastAPI 封装、Docker/K8s
- **工程化**：FastAPI、SpringBoot3、Vue3、MySQL/Redis/ES/Neo4j/MongoDB、Kafka/Flink、LangFuse/LangSmith/Phoenix 可观测性

---

*资料来源：黑马程序员官网 ai.itheima.com、aiapp.itheima.com、yun.itheima.com 学习路线图及 2026 年官方课程介绍文章。课程版本持续更新，具体开班课表请以官方咨询为准。*
