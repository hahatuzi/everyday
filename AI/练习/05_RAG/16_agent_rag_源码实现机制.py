# 定义四个核心工具
    @tool("query_knowledge_base")
    def query_knowledge_base(query: str) -> str:
      """Query a knowledge base with semantic search"""
      results = kb_controller.search(knowledge_base_id, query)
      return json.dumps(results, ensure_ascii=False, indent=2)

    @tool("get_files_meta")
    def get_files_meta(fileIds: List[int]) -> str:
      """Get metadata for files in the current knowledge base"""
      if not fileIds:
        return"请提供文件ID数组"
      results = kb_controller.getFilesMeta(knowledge_base_id, fileIds)
      return json.dumps(results, ensure_ascii=False, indent=2)
    
    @tool("read_file_chunks")
    def read_file_chunks(chunks: List[Dict[str, int]]) -> str:
      """read context chunks from specified files in the current knoeledge base"""
      if not chunks:
        return "请提供要读取的chunk信息数组"
      results = kb_controller.readFileChunks(knowledge_base_id, chunks)
      return json.dumps(results, ensure_ascii=False, indent=2)

    @tool("list_files")
    def list_files(page:int = 0, pageSize: int = 10) -> str:
      """list all files in the current knowledge base.Returns file ID, filenae, and chunk count."""
      results = kb_controller.listFilesPaginated(knowledge_base_id, page, pageSize)
      return json.dumps(results, ensure_asscii = False, indent = 2)

    def create_agentic_rag_system():
      """创建agentic rag 系统"""
      tools = [query_knowledge_base, get_files_meta, read_file_chunks, list_files]
      # 行为策略（系统提示）
      SYSTEM_PROMPT = """
      你是一个agentic rag煮熟，请遵循以下策略逐步收集证据后回答
      1.先用 query_knowledge_base 搜索相关内容，获得候选文件和片段线索
      2.根据搜索结果，选择最相关的文件，可选择性使用 get_files_meta查看详细文件信息
      3.使用 read_file_chunks 精读最相关的2-3个片段内容作为证据
      4.基于读取的具体片段内容组织答案
      5.回答末尾用"引用:"格式列出实际读取的fileId和chunkIndex
      6.调用 read_file_chunks时，参数必须是列表，每个元素为{"fileId":整数，"chunkIndex":整数}
      7.不要使用 file_id或 chunk_index，必须用驼峰命名 fileId和chunkIndex
      8.确保 JS0N完整，不要省略括号或引号

      重要原则:
      - 不要编造信息，只基于实际读取的片段内容回答
      - 若证据不足，请说明并建议进一步搜索的方向
      - 优先选择评分高的搜索结果进行深入阅读
      """
      llm = ChatOpenAI()
      agent = create_react_agent(llm, tools, prompt = SYSTEM_PROMPT)
      return agent
    def main():
      print("初始化Agentic rag系统")
      agent = create_agentic_rag_system()
      print("模拟知识库包含以下文件：")
      for file in kb_controller.files:
        print(f" - {file.filename} ({file.chunk_count} chunks)")
      question = "请给予知识库，概括RAG的优缺点"
      result =agent.invoke({"messages":[("user"), question]})
      print(result["messages"][-1].content)