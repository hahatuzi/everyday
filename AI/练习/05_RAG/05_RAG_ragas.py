from langchain_chroma import Chroma
from langchain_community.document_loaders import Docx2txtLoader
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.runnables import RunnableLambda, RunnablePassthrough

from app_qa import message

loader = Docx2txtLoader("./doc/上海市居住证.docx")
docs = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 300,
    chunk_overlap = 30,
    separators=["\n\n\n\n",""]
)

documents = text_splitter.split_documents(docs)
# print(documents)
print("-"*100)

# embeddings = DashScopeEmbeddings( dashscope_api_key = 'sk-ws-H.XYHRLPL.nWOh.MEUC3krh0TPEbTk0', model="text-embedding-v4")
db = Chroma(
    collection_name="demo",
    embedding_function= DashScopeEmbeddings(dashscope_api_key = 'sk-ws-H.XYHRLPL.nWOh.MEh0TPEbTk0', model="text-embedding-v4"),
    persist_directory="./chroma_db",
)
db.add_documents(documents)

"""检索：查询"""
print(db.similarity_search("子女需要哪些材料",k =3))
print("-"*100)

docs_find = RunnableLambda(db.similarity_search).bind(k = 2)

print(docs_find.invoke("子女需要哪些材料"))

message = """
仅适用提供的上下文回答下面的问题：
{question}
上下文：
{context}
"""
prompt_template = ChatPromptTemplate([("human", message)])

chain = {"question":RunnablePassthrough(),"context":docs_find} | prompt_template
res = chain.invoke("配偶需要哪些材料")
print(res.content)

answers = []
contexts = []
for query in questions:
    response, context_list = run_rag_pipeline_without_stream(query, k = 3)
    answers.append(response)
    contexts.append(context_list)

from datasets import Dataset

data = {
    "questions":questions,
    "answer":answers,
    "contexts":contexts,
    "ground_truth": ground_truths,
}
dataset = Dataset.from_dict(data)
from ragas.metrics import (
  faithfulness,
    answer_relevancy,
    context_recall,
    context_precision
)

from ragas import evaluate,Runconfig
eval_llm = QwenLLM()
embedding_model = RagEmbedding()
eval_embedding_fn = embedding_model.get_embedding_fun()
result = evalute(
    dataset = dataset,
    LLM = eval_llm,
    embeddings = eval_embedding_fn,
    metrics = [
        context_precision,
        context_recall,
        faithfulness,
        answer_relevancy
    ],
    raise_exceptions = True,
    run_config = config
)
df = result.to_pandas()
print(df)