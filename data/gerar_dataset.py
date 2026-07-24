import numpy as np
import pandas as pd

np.random.seed(42)

N = 5000

idade = np.random.randint(18, 70, N)
renda_mensal = np.random.gamma(shape=2, scale=2500, size=N)
valor_solicitado = np.random.gamma(shape=2, scale=5000, size=N)
numero_parcelas = np.random.choice([6, 12, 18, 24, 36], N)
score_externo = np.random.randint(300, 900, N)  # simula um score tipo Serasa
tempo_emprego_meses = np.random.randint(0, 240, N)
possui_restricao = np.random.binomial(1, 0.15, N)

comprometimento_renda = (valor_solicitado / numero_parcelas) / renda_mensal

# probabilidade de inadimplência com relações realistas embutidas
prob_inadimplencia = (
    0.35 * possui_restricao +
    0.25 * (comprometimento_renda > 0.3).astype(int) +
    0.20 * (score_externo < 500).astype(int) +
    0.10 * (tempo_emprego_meses < 12).astype(int) +
    0.05 * (idade < 25).astype(int) +
    np.random.normal(0, 0.05, N)  # ruído
)
prob_inadimplencia = np.clip(prob_inadimplencia, 0, 1)

inadimplente = np.random.binomial(1, prob_inadimplencia)

df = pd.DataFrame({
    "idade": idade,
    "renda_mensal": renda_mensal.round(2),
    "valor_solicitado": valor_solicitado.round(2),
    "numero_parcelas": numero_parcelas,
    "score_externo": score_externo,
    "tempo_emprego_meses": tempo_emprego_meses,
    "possui_restricao": possui_restricao,
    "comprometimento_renda": comprometimento_renda.round(4),
    "inadimplente": inadimplente,
})

df.to_csv("data/dataset_credito.csv", index=False)
print(f"Dataset gerado: {N} registros, {df['inadimplente'].mean():.2%} taxa de inadimplência")