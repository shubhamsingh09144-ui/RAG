import time
from rank_bm25 import BM25Okapi
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.vectorstores import FAISS
from langchain.schema import Document
import tiktoken

class IngestionPipeline:
    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(chunk_size=512, chunk_overlap=100)
        self.embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
        self.vectorstore = None
        self.corpus = []

    def ingest(self, name, raw):
        text = raw.decode("utf-8", errors="ignore")
        docs = self.splitter.split_documents([Document(page_content=text, metadata={"source": name})])
        self.corpus.extend(d.page_content for d in docs)
        self.vectorstore = FAISS.from_documents(docs, self.embeddings)
        self.bm25 = BM25Okapi([c.split() for c in self.corpus])

class QueryPipeline:
    def __init__(self, ingestor):
        self.ingestor = ingestor
        self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
        self.tokenizer = tiktoken.get_encoding("cl100k_base")

    def answer(self, question):
        start = time.time()
        if not self.ingestor.vectorstore:
            return {"answer": "No data indexed."}

        vector_docs = self.ingestor.vectorstore.similarity_search(question, k=4)
        bm25_scores = self.ingestor.bm25.get_scores(question.split())
        bm25_docs = sorted(zip(self.ingestor.corpus, bm25_scores), key=lambda x: x[1], reverse=True)[:4]

        context_docs = [d.page_content for d in vector_docs] + [d for d,_ in bm25_docs]
        context = "\n".join(context_docs[:6])

        prompt = f"""Answer ONLY from the context below.
If not present, say you don't know.

Context:
{context}

Question: {question}
"""

        answer = self.llm.predict(prompt)
        latency = round(time.time() - start, 3)

        return {
            "answer": answer,
            "latency_sec": latency,
            "context_chunks": len(context_docs)
        }