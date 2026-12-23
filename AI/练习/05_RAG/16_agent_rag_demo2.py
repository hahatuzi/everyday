loader = TextLoader("")

embeddings = OpenAIEmbeddings(
  base_url="",
  model="",
  api_key=""
)

vectordb = Chroma(persist_directory="", embeding_f = "")

query = ""
docs = vectordb.similarity_search()

context = 

final_prompt = prompt.format(context = context, question = query)

response = llm.predict(final_prompt)
