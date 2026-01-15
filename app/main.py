from fastapi import FastAPI, Depends, UploadFile
from app.security import verify_api_key, rate_limiter
from app.pipeline import IngestionPipeline, QueryPipeline

app = FastAPI(title="Enterprise RAG")

ingestor = IngestionPipeline()
query_engine = QueryPipeline(ingestor)

@app.post("/upload", dependencies=[Depends(verify_api_key)])
async def upload(file: UploadFile):
    data = await file.read()
    ingestor.ingest(file.filename, data)
    return {"status": "indexed"}

@app.post("/chat", dependencies=[Depends(rate_limiter)])
def chat(question: str, api_key=Depends(verify_api_key)):
    return query_engine.answer(question)