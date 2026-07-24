from fastapi import FastAPI
from app.schemas import ScoreRequest, ScoreResponse
from app.model import prever_score

app = FastAPI(
    title="ScoreBank ML",
    description="Serviço de score de inadimplência para o ScoreBank",
    version="1.0.0",
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/score", response_model=ScoreResponse)
def calcular_score(request: ScoreRequest):
    resultado = prever_score(request)
    return resultado