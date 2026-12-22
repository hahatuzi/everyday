## 企业制度问答助手项目
  ### 1.技术选型
  - embedding:BGE M3 embedding
  - 向量数据库：chroma
  - 大语言模型：QWEN2
  - 文档解析和分割:ragflow
  - 应用开发框架
  ### 2.项目架构设计
  - (1)知识库构建模块:文档 → 解析 → 分块chunk → embedding → 向量数据库
  - (2)问答pipeline模块