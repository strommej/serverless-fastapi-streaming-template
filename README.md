# serverless-fastapi-streaming-template

A minimal template for deploying FastAPI on AWS Lambda with true response streaming, using Lambda Web Adapter and CDK.

## Architecture

- **FastAPI** + **Uvicorn** running in a Docker container on Lambda
- **Lambda Web Adapter** enables streaming via `response_stream` invoke mode
- **API Gateway REST API** with response streaming enabled

## Prerequisites

- Python 3.12+
- Docker
- AWS CLI configured
- Node.js (for CDK CLI via `npx`)

## Deploy

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
npx aws-cdk bootstrap   # first time only
npx aws-cdk deploy
```

CDK outputs the API Gateway URL.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| POST | `/prompt` | Streaming response (NDJSON) |
| GET | `/docs` | Swagger UI |

## Usage

```bash
curl -N -X POST <RestApiUrl>/prompt \
  -H "Content-Type: application/json" \
  -d '{"prompt": "hello"}'
```

## Security

This template deploys with **no authentication**. Tear down the stack when not in use (`cdk destroy`) or add an authorizer before exposing to real traffic.

## Customization

Replace the stub generator in `app/main.py` (`_generate_chunks`) with your LLM/RAG pipeline (Bedrock, OpenAI, LangChain, etc.).
