from pydantic import BaseModel, Field


class ScoreRequest(BaseModel):
    idade: int = Field(..., ge=18, le=120)
    renda_mensal: float = Field(..., gt=0)
    valor_solicitado: float = Field(..., gt=0)
    numero_parcelas: int = Field(..., gt=0)
    score_externo: int = Field(..., ge=0, le=1000)
    tempo_emprego_meses: int = Field(..., ge=0)
    possui_restricao: bool


class ScoreResponse(BaseModel):
    probabilidade_inadimplencia: float
    classificacao_risco: str