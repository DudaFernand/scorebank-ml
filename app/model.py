import joblib
from app.schemas import ScoreRequest

modelo = joblib.load("models/modelo_score.pkl")
scaler = joblib.load("models/scaler.pkl")
features = joblib.load("models/features.pkl")


def classificar_risco(probabilidade: float) -> str:
    if probabilidade < 0.15:
        return "BAIXO"
    elif probabilidade < 0.40:
        return "MEDIO"
    else:
        return "ALTO"


def prever_score(request: ScoreRequest) -> dict:
    comprometimento_renda = (request.valor_solicitado / request.numero_parcelas) / request.renda_mensal

    dados = [[
        request.idade,
        request.renda_mensal,
        request.valor_solicitado,
        request.numero_parcelas,
        request.score_externo,
        request.tempo_emprego_meses,
        int(request.possui_restricao),
        comprometimento_renda,
    ]]

    dados_escalados = scaler.transform(dados)
    probabilidade = modelo.predict_proba(dados_escalados)[0][1]

    return {
        "probabilidade_inadimplencia": round(float(probabilidade), 4),
        "classificacao_risco": classificar_risco(probabilidade),
    }