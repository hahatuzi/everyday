## 目录

1. [RAG模型](#一、RAG模型)
2. [Embedding向量化](#二、Embedding向量化)
3. [RAG项目搭建](#三、RAG项目搭建)
4. [阶段三：LLM API 调用入门（2-3 周）](#四阶段三llm-api-调用入门)
5. [阶段四：Prompt 工程基础（2 周）](#五阶段四prompt-工程基础)
6. [阶段五：第一个 AI Agent（3-4 周）](#六阶段五第一个-ai-agent)
7. [阶段六：RAG 入门与项目实战（3-4 周）](#七阶段六rag-入门与项目实战)
8. [B站与学习资源推荐](#八b站与学习资源推荐)
9. [书单推荐](#九书单推荐)

---
## 一、RAG
  > RAG 核心流程：数据源source → 文档加载load  → 文档转换transform → 嵌入Embed → 向量存储store → 检索retrieve →  生成
  ### 1.1 核心原理
  - **第一步：离线阶段，知识库构建**，搭建一个知识库，支撑后面的检索
    - 知识库构建：收集文档，网页搜索资源等外部数据，一般转换解析成MD文档组成自己的数据库
    - **文档分块**：固定大小chunk或者**语义切割**
    - **向量化处理**：使用合适的Embedding Model模型将文本块转化为向量，并存储在向量数据库中
    - **向量存储**：索引
  - **第二步：在线阶段，检索+生成**，找到合适的参考文档，检索方式的选择，整合提问和参考文档，提示词构建，大模型的选择
    - 查询处理
    - 重排序
    - 上下文组装：将搜索到的文本片段与用户的问题相结合，形成增强的上下文输入
    - 生成答案
----
  ### 1.2 实例步骤
  【文档入库】文档切片-->建立索引-->建立Embedding模型-->生成向量-->向量数据库
    ↓
  【用户问题】
    ↓
  【Query优化】（查询重写或者改写、扩展、多query）
    ↓
  【召回】向量检索 + BM25混合召回 → Top20候选chunk，向量数据库**召回**几个相关度最高的片段
    ↓
  【重排Rerank】reranker模型打分，重排、过滤 → Top5高质量上下文，生成相关度最高的片段
    ↓
  【把这5段文档拼入System Prompt】
    ↓
  【LLM基于参考文档回答，引用来源】

----
  ### 1.3 文档转换器分类
  - (1)文本拆分器
  - (2)冗余过滤器：识别并过滤重复的文档
  - (3)元数据提取器：从文档中提取标题，语调等结构化元数据
  - (4)多语言转换器
  - (5)对话转换器：将非结构化对话转换为问答格式的文档
----
  ### 1.4 分阶段优化处理步骤：
  #### (1)非结构化文档的加载和处理
  > 用不同的文档加载器对文档进行处理
  #### (2)TextSplitter文档切片
  - 固定长度分块
  - 语义分块
  - 层级分块
  #### (3)检索优化
  - RAG-Fusion:基于RRF算法对多个查询结果进行打分重排
  - 上下文增强检索：检索相关文档及上一个和下一个
  - CCH标题、摘要：为每一个chunk加上标题、摘要
  - small to big:摘要检索\子问题检索\句子窗口检索
  - 多路召回
    - 改进检索算法：知识图谱：利用知识图谱中的语义信息和实体信息,增强对查询和文档的理解，提升召回的相关性
    - 引入重排序
    - 混合检索：结合向量检索和关键词检索的优势，通过重排序模型对结果进行归一化处理，提升召回质量
  - Rerank: 初步检索→文档评分→重新排序→内容选择（对初步检索结果进行第二轮筛选，得到更精准的结果）
    - bge-reranker
    - Cohere Rerank
  - 查询转换技术
    - (1)查询重写
    - (2)回退提问
    - (3)子查询拆解
  #### (4)生成阶段
  - RAFT：结合了RAG+SFT（监督微调），训练模型识别并忽略那些不能帮助回答问题的干扰文档，只关注和引用相关的文档。基于微调的方法通过学习来实现记忆输入文档或者回答联系题不参考文档对LLM进行RAG微调
  - 基于问题生成的RAG:为每一个chunk生成相关性的问题
  - refine模式
  - 
----
  ### 1.6 向量
  ### 1.7 纯向量搜索的局限性：
  - 混合搜索：结合了BM25稀疏检索和向量检索稠密检索，通过langchain实现了代码展示了如何整合这两种检索方式。
  ### 1.8 余弦相似度
  > 在文本向量语义匹配中，余弦相似度是衡量两个向量方向相似程度的核心算法，即判断两段文本语义是否相似
  > 余弦相似度=两个向量的点积 ÷ 两个向量模长的乘积
---
## 二、文档加载器
  ### 2.1 TextLoader和RecursiveCharacterTextSplitter
  > 读取文本文件，比如.txt，将全部
  - RecursiveCharacterTextSplitter,递归字符文本分割器，主要用于**按照自然段落分割大文档**。是LangChain推荐的默认字符分割器。
  ```py
  from langchain_community.document_loaders import TextLoader
  from langchain_text_splitters import RecursiveCharacterTextSplitter
  loader = TextLoader("./data/test.txt",encoding="utf-8")
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(
      chunk_size=500,#分段的最大字符数
      chunk_overlap=50,#分段之间允许重叠字符数
      separators=["\n\n","\n","。","!"]
    )
    split_docs = splitter.split_documents(docs)
    for doc in split_docs:
      print("="*20)
      print(doc)
      print("="*20)
  ```
  ### 2.2 CVSLoader
  - load():一次性加载全部文档
  - lazy_load():延迟流式传输文档
  ```py
    loader = CSVLoader()
    documents = loader.load()
    for document in loader.lazy_load():
      print(document)
  ```
  ### 2.3 JSONLoader加载json文件
  > 需要先pip install jq, 
  - file_path:文件路径
  - jq_schema:jq解析语法，必填,.[]表示从根结构下获取数组，.name表示从根结构下获取name字段，.[].name表示取数组内每个字典json对象的name字段
  - text_content：抽取到的是否是自读穿，默认True
  - json_lines:是否是JsonLines文件，默认False
  ```py
    from langchain_community.document_loaders import JSONLoader
    loader = JSONLoader(
        file_path = './data.json',
        jq_schema = ".data.items[].name.age",
        text_content=False
    )
    document = loader.load()
    print(document)
    loader = Docx2txtLoader("")
    docs = loader.load()
    print(docs)
  ```
  ### 2.4 PyPDFLoader和minerU
  > 先下载PyPDFLoader的依赖Pypdf,pip install pypdf
  > MinerU提供了PDF,word,ppt图片等文件的解析，支持图像提取，公式，表格解析等功能
  - file_path
  - mode:模式：single模式：不管有多少页都只返回一个document对象，page模式：每个页面都形成一个Document文档对象
  ```py
    loader = PyPDFLoader(
      file_path="./data/pdf1.pdf",
      extraction_mode = "plain"
    )
    # loader = PyMuPDFLoader("")
    doc = loader.looad()
    print(doc)
    i = 0
    for doc in loader.lazy_load():
      i++
  ```
  ### 2.5 docx文件：文档加载器
  ```py
    from langchain_community.document_loaders import UnstructuredWordDocumentLoader
    loader = UnstructuredWordDocumentLoader(
      file_path = "../assets/load/text.docx",
      mode = "single",
      strategy = "fast"
    )
    docs = loader.load()
  ```
  ### 2.6 网页加载器
  ```py
    web_path = "xxx.html"
    loader = WebBaseLoader( web_path = [web_path], bs_kwargs = dict(parse_only = bs4.SoupStrainer(class_="main_left", "title")))
    docs = loader.load()
  ```
---
## 三、文档分块
> 拒绝静态切分，转向动态，语义化，多粒度的分块策略
  ### 3.1 常见的分块策略
  - **固定长度分块**(根据句子分割（句子段落，一个句子，一个chunk），固定长度，递归字符)
  - **语义分块**(MarkDown,html),统一转换为MD文档，然后使用small 2 big转化。对话轮次语义/主题(向量相似度，LDA主题模型)
  - **层级分块**
---
  ### 3.2 TextSplitter的源码剖析
  ```py
    # 方法一：
    # @params: 字符串str,文本内容
    # @return: 字符串列表list[str]
    split_text(self, text:str) -> list[str]:
    # 方法二：
    # @params: 字符串列表list[str]
    # @return: Document对象列表，底层调用了split_text()
    create_documents(self, texts:list[str]) -> list[Document]
    # 方法三：
    # @params: Document对象列表
    # @return: Document对象列表，底层调用了create_documents()
    split_documents(self, documents:Iterable[Document]) -> list[Document]
  ```
---
  ### 3.3 CharacterTextSplitter的使用：
  - **chunk_size**:块大小，指单个Node允许的最大token数。块过大容易导致语义复杂，检索召回准确率下降。块过小会导致语义碎片化，单块信息不足
  - **chunk_overlap**:块重叠度，相邻两个分块头尾重复token数量，是解决上下文割裂的核心参数。
  - **separator**
    ```py
      text = "XXXXXX"
      splitter = CharacterTextSplitter(
        chunk_size=500,#分段的最大字符数
        chunk_overlap=50,#分段之间允许重叠字符数
        separators=["\n\n","\n","。","!"]
      )
      texts = splitter.split_text(text)
      for i,chunk in enumarate(texts):
        print("="*20)
        print(chunk)
        print("="*20)
  ```
  ### 3.4 RecursiveCharacterTextSplitter⭐⭐⭐⭐⭐
  > 按照separators和chunk_size递归下探 → 小块进入good_splits → 回溯时顺序合并为chunk  → 保留overlap,继续生成后续chunk
  ```py
    from langchain_community.document_loaders import TextLoader
    from langchain_text_splitters import RecursiveCharacterTextSplitter
      loader = TextLoader("./data/test.txt",encoding="utf-8")
      docs = loader.load()
      splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,#分段的最大字符数
        chunk_overlap=50,#分段之间允许重叠字符数
        separators=["\n\n","\n","。","!",""]#最后一个""是兜底切
      )
      split_docs = splitter.split_documents(docs)
      for doc in split_docs:
        print("="*20)
        print(doc)
        print("="*20)
  ```
  ### 3.5 TokenTextSplitter
  ### 3.6 SemanticChunker:语义分块
  ```py
    
  ```
  ### 3.7 按照句子分块⭐⭐⭐⭐⭐
  ```py
    def sentence_splitter(text_input):
    sentences = re.split(r"[。，？！.?!]", text_input)
    chunks = [sentence + (punctuation if punctuation else "") for sentence , punctuation in zip(sentences[::2], sentences[1::2])]
    for i, chunk in enumerate(chunks):
      print(f"块 {i+1}： {len(chunk)}: {chunk}")
  ```
  ### 3.8 markdown切分⭐⭐⭐⭐⭐
  ### 3.9 对话切分
  ```py
    
  ```
---
## 四、Embedding向量化
  > Embedding向量就是一长串数字。比如[0.23,0.56,0.78]有多少个数字就是多少维。
  > 常见的embedding模型：openAIembeddings,ollamaEmbeddings,googleEmbedding
  > 常见的纬度包括768维，1024维，2048维。纬度越高特征越多，占用内存计算速度越慢
  ### 4.1 向量化三件套
  - (1)**模型Embedding Model**
  > 嵌入模型是一种机器学习模型，有高维度模型和低维度模型。实现在连续的低纬向量空间中表示数据的文本，图像颜色等信息，比如text-embeding-5
  - (2)**向量化数据库Embedding Store**
  > 向量存储Vector Stores是一种用于存储和检索高维数据的数据库或者存储解决方案。当给定一个向量作为查询时，VectorStore返回与查询向量相似的向量。比如Qdrant
  - (3)**Embedding Search Request相似度查询***
---
  ### 4.2 第一件：Embedding Model
  #### (1)Embedding Model的核心API:embed_documents(文档向量化) 与 embed_query(字符串向量化)
  > LangChain 所有 Embedding 类都实现了两个核心方法，分别对应离线和在线场景：
  ```py
    class BaseEmbeddings:
      def embed_documents(self, texts:List[str]):
        """将多个文档文本转为向量，离线阶段批量使用，text--> List[List[float]]"""
      def embed_query(self, text:str):
        """将单个查询文本转为向量，在线阶段使用，text--> List[float]"""
  ```
  ```py
    from langchain_openai import OpenAIEmbeddings
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small",dimensions=512)
    
    #可选降维，省存储、提速度
    #离线:批量嵌入文档
    doc_vectors = embeddings.embed_documents([
      "员工每年享有5天带薪年假"，
      "加班需提前申请，经主管审批后方可执行"
    ])
    print(f"编码了{len(doc_vectors)}个文档，每个向量维度:{len(doc_vectors[o])}")
    #输出:编码了2个文档，每个向量维度:512
    #在线:嵌入用户查询
    query_vector=embeddings.embed_query("年假有多少天?")
    print(f"查询向量维度:{len(query_vector)}")
    #输出:查询向量维度:512
  ```
---
  #### (2) Embedding Model嵌入的步骤
    - 搜索(查询出与某字符串相关的所有结果并排名)
    - 聚类(文本字符串按照分相似性进行分组)
    - 推荐(推荐具有相关文本字符串的项目)
    - 异常检测(识别出相似性很小的异常值)
    - 多样性测量(分析相似性分布)
    - 分类(文本字符串按照最相似的标签进行分类)
---
  #### (3) Embedding Model的向量计算方法
    - 欧式距离计算法
    - 余弦距离计算法
  ### 4.3 第二件：向量数据库VectorStore
  > 📚暴力检索=在图书馆里一本一本翻找，直到找到你要的书
  > VectorStore= 图书馆的分类索引系统:先锁定哪个书架哪一排哪一本
  > 常见的向量数据库FAISS,Chroma,Milvus,Pinecone
  > langchain VectorStore的内置轻量方案包括：FAISS,Annoy,InMemoryVectorStore,适合开发测试，小规模原型验证
  > langchain VectorStore的外置专业向量数据库包括:Chroma,Pinecone(云),Milvus(分布式),Qdrant,Weaviate(云、本地),适合生产环境，大规模，持久性需求
  #### (1)VectorStore的接口API
    ```py
      class VectorStore:
        #写操作
        def add_documents(self, documents: List[Document]) -> List[str]:
        """把 Document列表嵌入并存入向量库，返回ID列表"""
        def add texts(self, texts: List[str], metadatas: List[dict] = None) -> List[str]:
        """把纯文本列表嵌入并存入向量库"""
        #检索操作
        def similarity_search(self, query: str, k: int = 4) -> List[Document]:
        """相似度检索，返回最相似的k个Document"""
        def similarity_search_with_score(self, query: str, k: int = 4) -> List[Tuple[Document, float]]
        """检索并返回相似度分数(分数越低越相似)"""
        def max_marginal_relevance_search(self, query: str, k: int = 4, fetch k: int = 20) -> List[Document]
        """MMR 检索:在相似度和多样性之间平衡，避免重复内容"""
        def as_retriever(self, **kwargs) -> VectorStoreRetriever:
        """将 VectorStore 包装为 Retriever 对象，用于融入LCEL 链"""
    ```
  #### (2)add_documents VS add_texts
  > add_texts需要传入metadatas列表，且metadatas列表的长度必须一致且对应
    ```py
      from langchain_core.documents import Document
      docs = [
        Document(page__content=”员工每年享有5天带薪年假，由部门主管审批后即可休假。
        metadata={"source":"员工手册.pdf","page":15}),
        Document(page_content="加班需提前在 OA 系统提交申请，经主管审批后方可执行。"
        metadata={"source":"员工手册.pdf","page":28})
      ]
      ids = vectorstore.add_documents(docs)print(ids) # ['doc_0', 'doc_1']

      ids = vectorstore.add_texts(
        texts=["工作满 10年的员工，年假天数增加至10天。","公司每年组织一次全员健康体检，时间为每年6月。"],
        metadatas=[{"source":"员工手册.pdf","page":15},{"source":"员工手册.pdf","page":42}]
      )
      print(ids)  #['doc_2','doc_3']
    ```
  #### (3)Qdrant向量数据库安装
  - docker pull qdrant/qdrant
  - docker run -p 6333:6333 -p 6334:6334 qdrant/qdrant,6333用于http浏览器界面，6334用于gRPC API
  - http://localhost:6333
  - http://localhost:6333/dashboard#/collections
  #### (4)阿里云百炼向量模型选择，比如text-embedding-v3
  #### (5)chroma向量数据库的使用
  ```py
    # pip install chromadb langchain-chroma
    from langchain_chroma import Chroma
    from langchain_openai import OpenAIEmbeddings
    from langchain_community.document_loaders import TextLoader
    from langchain_text_splitters import RecursivecharacterTextsplitter
    #=====Step1:准备数据(复用前面的知识)=====
    loader = TextLoader("./员工手册.txt",encoding="utf-8")
    docs = loader.load()
    splitter = RecursivecharacterTextsplitter (chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)print(f"切成了 {len(chunks)} 个小块")
    # ===== Step 2: 初始 Embedding 和 Chroma =embeddings = OpenAIEmbeddings (model="text-embedding-3-small")
    #模式A:内存模式(临时测试，程序结束数据消失)
    vectorstore = Chroma(
      collection_name="company_policies",
      embedding_function=embeddings,
      #集合名，类似表名
      #指定Embedding模型
      #不传 persist_directory > 内存模式
    )

      #模式B:持久化模式(数据存磁盘，程序重启后依然存在)
    vectorstore = Chroma(
      collection_name="company_policies",
      embedding_function=embeddings,
      persist_directory="./chroma_db",
    )
    #指定持久化目录
    #===== Step 3:存入文档 =====
    ids = vectorstore.add_documents(chunks)
    print(f"存入了{len(ids)}条向量")
    #===== Step 4:检索 =====
    results = vectorstore.similarity_search("年假有多少天?",k=3)
    # 相似度查询带得分，按相似度的分数进行排序
    results_with_score = vectorstore.similarity_search_with_score("年假有多少天? ", k=3)
    mmr_results = vectorstore.max_marginal_relevance_search("公司]政策", k=3, fetch_k=15)

    docs_find = RunnableLambda(vectorstore.similarity_search).bind(k = 2)
    #Chroma默认分数是L2距离，越低越相似for doc, score in results_with_score:
    print(f"L2距离: {score:.4f} | {doc.page_content[:60]}...")
  ```
  #### (6)Milvus使用
  > 在powershell的D:\download\Milvus文件夹下运行Invoke-WebRequest https://raw.githubusercontent.com/milvus-io/milvus/refs/heads/master/scripts/standalone_embed.bat -OutFile standalone.bat
  > 然后运行.\standalone.bat start
  > 关闭服务.\standalone.bat stop
  #### (7)Milvus结构
  - **Database**:Milvus的数据库，用来隔离不同的业务数据
  - **Collection**：最核心的逻辑容器，类似于关系型数据库中的**table**
  - **Partition**:分区，是collection的子集，不是必须手动创建，一个collection至少有一个默认partition
  - **Entity**：可以理解为collection中的一条记录，类似于关系型数据库中的**一行数据**
  #### (8)Milvus的DDL操作
  ```py
    from pymilvus import MilvusClient
    client = MilvusClient()
    # 列举所有数据库
    existed_databases = client.list_databases()
    for db in existed_databases:
      print(db)
    # 创建数据库
    db_name = 'rag_demo'
    if db_name not in existe_databases:
        client.create_database(db_name = db_name)
    # 删除数据库
    client.drop_database(db_name = db_name)
    # 切换数据库
    client.use_database(db_name = db_name)
    # 查看数据库下的collections
    collections = client.list_collections()
    for col in collections:
      print(col)
    # 创建collection
    collection_name = 'docs'
    client.create_collection(collection_name = collection_name,dimension = 1024, metric_type = 'COSINE')
    # 删除collection
    client.drop_collection(collection_name = collection_name)
  ```
   #### (9) Milvus的DML操作和DQL操作
   ```py
     # 查看collection元数据
     metadata = client.describe_collection(collection_name = collection_name)
     rprint(metadata)
     # 生成嵌入向量
     texts = [''， '']
     embed_model.embed_documents(texts)
     # 查看生成的向量
     print(len(vectors))
     print(vectors[0][:5])
     # 封装成可以插入的数据格式
     data = [
      {"id":i, "vector": vectors[i], "text": texts[i], "source":""} for i inrange(len(texts))
     ]
     #写入数据
     insert_res = client.upsert(collection_name = collection_name, data = data)
     print(insert_res)
     # 手动flush,Milvus不会第一时间将数据罗盘，要看到写入效果，需要手动flush，将数据刷写到磁盘
     client.flush(collection_name = collection_name)
     # 查看collection统计信息
     stats = client.get_collection_stats(collection_name = collection_name)
     # 扫描数据
     iterator = client.query_iterator(collection_name = collection_name, filter = "", output_fields = [*])
     # 通过主键查询数据
     client.get(collection_name = collection_name, ids = [0,1,2])
     # ==========================相似度检索==============================
     # 准备查询嵌入
     query = "什么叫向量数据库？"
     query_vector = embed_model.embed_query(query)
     # 检索
     results = client.search(collection_name = collection_name, data = [query_vector], limit = 3, output_fields = ['text', 'source', 'id'])
     for res in results[0]:
       print(res)
   ```
---
## 五、召回与重排
  ### 5.1 召回的局限性
  > 召回数量庞大时信息混杂，夹杂广告和推广内容，包含大量无关片段。比如用户提问方向盘坏了怎么办？召回结果：方向盘是指汽车的关键部分，它用来控制方向。
  ### 5.2 重排
  - Cross Encoder模型：对召回结果进行逐字对比
---

## 六、RAG的评估调优
  ### 6.1 RAG评估的三大标准
  > RAG 评估指标：Recall@k、答案忠实度、Context Precision / Recall
  - (1)问题 → 检索上下文之间：**Context Relevance上下文联系性**:系统检索到的上下文是否紧密围绕用户的问题展开？是否包含了解答问题需要的关键信息？
  - (2)检索上下文 →  LLM生成答案：**Faithfulness忠实性**:生成的答案与给定上下文context之间的事实一致性
  - (3)LLM生成答案 →  问题:**Answer Relevance答案相关性**:关注答案是否直接回答了问题，答案是否完整，是否包含冗余信息
  ### 6.2 RAG评估三大步骤
  构建评估数据集 → 评估指标 → 执行评估
  ### 6.3 Ragas评估框架Ragas
  - Faithfulness：忠实性：question/answer/contexts → 生成的**答案**拆分成单独的**陈述** → 对每一个陈述验证是否可以从给定的上下文中推断出它 → 统计能够推断的陈述的比例
  - answer relevance：答案相关性:question/answer → 生成的**答案**生成多个潜在的**问题** → 计算每个潜在问题和原始问题的embedding语义相似度  → 所有相似度取平均
  - context precision：上下文精度：question/groud_truth/contexts → 对于topK的每个上下文：给定问题，判断是否可以从上下文中得到标准答案：1为是，0为否 → 考虑上下文排序权重：前面K个相关的比率 → 加权平均
  - context recall:上下文召回：groud_truth/contexts → **人工标准答案**ground_truth拆分成单独的**陈述** → 对每一个陈述验证是否可以从给定的上下文中推断出它 → 统计能够推断的陈述的比例
  ### 6.4 Ragas评估数据集格式
  - 问题：question
  - 答案:answer
  - 上下文:contexts
  - 人工标准答案:groud_truth
  ```py

  ```
  ### 6.5 Ragas评估后行动项
  - 提出解决方案：改进检索方式，替换embedding模型，改进生成答案的提示词
  - 重新评估验证解决发难
  ### 6.6 Ragas评估实战

---

## 七、检索增强技术
  > 增强包括**系统性增强**，**检索前增强**，**检索后增强**
  > 检索的两大形态：**T稀疏检索** vs **T稠密检索**
  > **T稀疏检索**:关键词匹配的拓展，根据词频等信息来评估文档和查询之间的相关性，常用算法：**TF-IDF**和**BM25**,BM25是 TF-IDF的变种，TF-IDF = TF(词频) * IDF(逆文档频率)
  > 稀疏检索的缺点：只考虑词频，不关注顺序和上下文
  > **T稠密检索**：语义检索：将文本转换为embedding向量，基于**TBERT架构**T（GTE/BGE）,将语义信息压缩到固定长度数组中，存在信息丢失的风险
  ### 7.1 查询增强
  > 属于**检索前增强**，对用户查询进行改造和扩展
  - (1)**Query2Doc**：通过尾文档生成的辅助信息去增强查询
  - (2)**HyDE**(假设性文档向量)：通过问题生成假设性文档，然后将文档向量进行平均
  - (3)**子问题查询**:针对问题太复杂的情况
  - (4)**查询改写**：针对问题缺失，缺少关键信息的情况
  - (5)**Take a Step Bask**:针对用户提出的问题太详细，降低检索性能的问题
  ### 7.2 多索引检索
  > 属于**检索前增强**。用户的查询可能涉及不同的方面和层次，比如具体事实，抽象概念等。所以通过对同一个文档提供不同的类型的embedding索引，能从不同的角度去匹配检索，提高检索匹配的性能.
  > 知识库构建：对原始数据进行整理，summary:分成level1(摘要内容)+Level2(完整的全本)，level1进行摘要召回，详细的回答用level2数据
  - (1)**父子文档(small2big)**:(父页面检索parent Retrieval)将文档块分成更小的块small_chunk → 在small_chunk上做embedding → 相似度查询用small chunk,返回的文档是samll chunk对应的big chunk
  - (2)**文档假设问题**:文档块中生成假设问题，答案在文档中，在假设问题上做embedding,相似度查询用假设问题，返回的文档是假设问题对应的Bigchunk
  ### 7.3 融合检索（混合检索）⭐⭐（vDB+BM25）
  > 属于(检索后增强)
  > 基于文本匹配的**稀疏检索**BM25(关注关键词匹配) + 基于语义的**稠密检索**embedding(关注语义理解) + **Post-Retrieval**
  ### 7.4 重排序rerank
  > 对检索到的文档进行筛选，因为生成的文档都是基于相似度查询到的相似文档。所以重排序就是精简文档，**获取到更相关，更精确的文档分块排名**
    - (1)**Cross-encoder-rerank**(交叉编码器重排序),它是基于深度学习模型的rerank,它直接对输入的两个文档进行相关性打分
    - (2)**Cohere Rerank模型**
    - (3)**bge-rerank-large模型**
    - (4)Jina Reranker
  ### 7.5 系统性查询增强(迭代检索增强生成)
  > 它属于**系统性增强**，不是**检索前增强**也不是**检索后增强**
    - 问题1 → retrieval → 上下文1 → LLM → 回答1 → 问题2 → retrieval → 上下文2 → LLM → 回答2
  ### 7.6 RAG新范式：self-RAG
  > questions → 查询增强+检索增强 → answer → ragas结果评估
  ### 7.7 Agentic RAG（简称为AgentRAG）
  转8.5
  ### 7.8 整合后的检索器
  - 对查询进行向量化
  - 根据查询向量找到Top30个相关块
  - 通过块的元数据提取对应的页面，记得去重。
  - 通过LLM重排序器处理这些页面
  - 调整页面的相关性 得分
  - 返回得分最大的Top10，在每一页前面加上页码，并将它们合并成一个字符串
---

## 八、RAG演进
  ### 8.1 **Naive RAG（基础 / 朴素 RAG）**
  流程：文档切块 → Embedding → 向量库 → TopK 召回 → 拼入 Prompt 生成。
  优点：简单好实现；缺点：容易召回不准、噪声大，复杂问题效果差。
  ### 8.2 **Advanced RAG（进阶 RAG）**
  在朴素版本上加了检索前、检索后优化：Query 改写、HyDE、混合检索、重排、上下文压缩等。链路还是串行，但是召回质量明显提升。
  ### 8.3 **Modular RAG（模块化 RAG）**
  > Global Query:全局查询,Local Query:本地查询
  组件可插拔、可路由、支持循环多轮检索；可以根据问题选择不同检索策略，Self-RAG、CRAG、Agentic RAG（简称为AgentRAG） 都属于这个大类下的思路。适合复杂生产系统。

  ### 8.4 补充另外两种常被拿来凑 “三种” 的说法，看面试官习惯：
  - 按检索结构：**普通向量 RAG**、**GraphRAG（知识图谱）**、**多模态 RAG**；
  - 按 RAG 本身三步流程：Retrieve（检索）、Augment（增强）、Generate（生成）。
  ### 8.5 Graph RAG
    > 使用知识图谱来处理复杂信息。目前大多数RAG使用矢量相似性作为搜索技术，称为基线RAG。基线RAG都是找“词”，找“意”，而Graph RAG是找“关系”
    -  构建知识图谱
      - 实体节Entity:信息
      - 关系：节点之间的连线关系
      - 属性
      - LPG：标签属性图

  ### 8.6 Agentic RAG（简称为AgentRAG）
  > Agentic RAG = 工具化 + 循环决策 + 多步推理。这是一个思考→行动→观察→再思考的过程。
  > 将RAG中的每个环节(如检索，改写，读取文件)封装成可掉用工具Tools,由LLM自主决定是否调用工具？调用哪个工具？是否需要多轮调用？
  - query_knowledge_base：在知识库中进行语义搜索，快速找到后端文件或者片段的线索。通常作为最基础的检索工具
  - get_files_meta：查看候选文件的元信息，帮助模型决定读哪几个文件的哪 几个部分
  - read_file_chunks：按文件ID+chunkIndex精读文件具体片段，用于取证。建议一次只读少量最相关的chunk,以降低噪声
  - list_files:列出知识库中的文件清单，作为兜底浏览或者当做搜索线索不充分时的探索的手段
  ### 8.7 Agent RAG的源代码实现机制

--- 
## 九、RAG项目搭建
  ### 9.1 步骤
  - 创建项目及虚拟环境
  - 创建requirements.txt
  ```js
    flash>=3.0 // web框架，路由+静态文件托管+SSE
    openai>=1.50 // 第哦啊用deepseek 等API
    scikit-learn>=1.3 // TF-IDF文本向量化，零模型下载，纯CPU
    python-dotenv>=1.0 // 从。env文件读取API key等配置
  ```
  ### 9.2 SSE解析流程
  HTTP ResponseBody(字节流) →reader.read()→TextDecoder.decode({stream:true})→拼接到buffer,按\n分割
  ### 9.3 文档分块与入库
  ### 9.4 TF-IDF向量化与检索
  ### 9.5 对话接入rag
---


## 十、RAG学习复习线路
> RAG（检索增强生成）的学习内容可以按“基础 → 核心链路 → 评估调优 → 进阶 → 工程化”来组织：
  ### 10.1 基础能力
    - 大模型基础：Token、上下文窗口、幻觉、Transformer、Embedding 的基本概念
    - Prompt 工程：指令设计、Few-shot、输出格式约束
    - 至少会调用一种 LLM API（OpenAI / 通义 / 本地模型如 Llama）
  ### 10.2 检索侧（最核心）
    - Query 处理：查询改写、查询扩展、多轮上下文理解、路由（按问题分到不同知识库）
    - 文档处理：PDF/Word/HTML 解析、清洗、增量更新,脏数据清洗、去重、权限元数据打标
    - 切块（Chunking）：按长度、段落、语义切分，重叠窗口，父子块
    - 向量化：Embedding 模型选择与调用（如 BGE、OpenAI embeddings）
    - 向量存储：FAISS、Chroma、Milvus、Qdrant、pgvector；相似度度量（余弦、内积）
    - 召回策略：向量召回、BM25 关键词召回、**混合检索 + RRF 融合**、元数据过滤
    - 检索策略：Top-k、元数据过滤、混合检索（BM25 + 向量）
    - 重排序（Rerank）：bge-reranker、Cohere Rerank，提升精度
  ### 10.3 生成侧
  - 1. **上下文组装**：把召回片段 + 用户问题 + 系统提示词拼接，控制总 token
  - 2. **Prompt设计**：把检索结果拼进 Prompt 的模板设计，要求引用原文、禁止编造、输出溯源引用、拒绝不在知识库的问题
  - 3. **控制幻觉**：要求基于上下文回答、给出处、无法回答时拒答
  - 4. **多轮对话**：Query 改写、指代消解、对话历史管理
  ### 10.4 评估与调优
    - 检索指标：Recall@k、MRR、NDCG
    - 生成指标：忠实度、答案相关性（可用 RAGAS 等框架）
    - 构建评测集、Bad case 分析、参数调优（chunk 大小、top-k、阈值）
  ### 10.5 进阶方向
    - 结构化数据 / 表格 / 多模态 RAG
    - GraphRAG、Agentic RAG、Self-RAG
    - 长上下文模型与 RAG 的取舍
  ### 10.6 工程化
    - 用 LangChain / LlamaIndex 快速搭建，再逐步理解底层自己实现
    - 缓存、权限控制、监控、延迟与成本优化


## LlamaIndex和LangChain的区别
## 一、基础
## 二、进阶
## 三、实战：提示词案例
  ### 3.1 向量数据库实战chroma
  ### 3.2 搭建完整RAG应用
  ### 3.3 RAG调优
  ### 3.4 尝试dify
## 四、工程化：关键的采样参数与提示次迭代优化方法
## 五、前沿
## MCP(模型上下文协议 Model context protocol)

## lainChain中的问答链
  - stuff：
  - map_reduce
  > 将每个document
## LLM和RAG的区别 
|      维度  |           LLM           |                       RAG                        |
|:---------:|:-----------------------:|:-------------------------------------------------:|
| 效率与成本  | 处理上下文时计算资源消耗大   |               RAG通过检索片段减少输入长度            |
| 知识更新    | 依赖上下文数据，无法更新数据 |                  连接知识库，增强时效性              |
|  可解释性   |       生成过程比较难追溯   |                检索来源透明，用户可查看来源           |
|    定制化  |        无法满足特定需求    |                可以对特定领域进行定制化检索系统        |
|  数据隐私  |           从云端检索      |   允许在本地私有化数据源上检索，避免了敏感数据上传到云端  |
[!参考文章]https://blog.51cto.com/u_16213704/14714679