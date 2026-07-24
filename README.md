# ScoreBank ML

Serviço de **score de inadimplência** para o ScoreBank: API em FastAPI com modelo de regressão logística treinado em dados sintéticos de crédito.

## Requisitos

- Python 3.10+ (testado com 3.14)
- Dependências listadas em `requirements.txt`

## Instalação

Na raiz do projeto:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

A pasta `venv/` não deve ser versionada (já está no `.gitignore`).

## Treinar o modelo

Gera ou usa o dataset em `data/dataset_credito.csv` e grava os artefatos em `models/`:

```powershell
# Opcional: regenerar dataset sintético
python data/gerar_dataset.py

# Treinar e salvar modelo, scaler e lista de features
python app/train.py
```

Arquivos gerados:

- `models/modelo_score.pkl`
- `models/scaler.pkl`
- `models/features.pkl`

## Subir a API

Execute a partir da raiz do repositório (para os caminhos `models/` funcionarem):

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Documentação interativa: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Docker

Treine o modelo localmente antes do build (a imagem copia `models/`):

```powershell
python app/train.py
docker compose up --build
```

API em [http://127.0.0.1:8000](http://127.0.0.1:8000). Para rodar em segundo plano: `docker compose up -d --build`. Parar: `docker compose down`.

### Endpoints

| Método | Caminho   | Descrição                          |
|--------|-----------|------------------------------------|
| GET    | `/health` | Health check                       |
| POST   | `/score`  | Probabilidade e classificação de risco |

### Exemplo de requisição

```powershell
curl -X POST "http://127.0.0.1:8000/score" `
  -H "Content-Type: application/json" `
  -d "{\"idade\":35,\"renda_mensal\":4500,\"valor_solicitado\":12000,\"numero_parcelas\":24,\"score_externo\":720,\"tempo_emprego_meses\":48,\"possui_restricao\":false}"
```

Resposta (exemplo):

```json
{
  "probabilidade_inadimplencia": 0.0823,
  "classificacao_risco": "BAIXO"
}
```

**Classificação de risco:** `BAIXO` (abaixo de 15%), `MEDIO` (15–40%), `ALTO` (40% ou mais).

## Estrutura do projeto

```
scorebank-ml/
├── app/
│   ├── main.py      # FastAPI
│   ├── model.py     # Carrega PKLs e predição
│   ├── schemas.py   # Contratos da API
│   └── train.py     # Treinamento
├── data/
│   ├── dataset_credito.csv
│   └── gerar_dataset.py
├── models/          # Artefatos do modelo (após treinar)
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Notas

- O dataset é **sintético**, para desenvolvimento e demonstração.
- Em produção, substitua o treino por dados reais e valide métricas e compliance antes de usar o score em decisões de crédito.
