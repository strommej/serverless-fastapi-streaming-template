FROM public.ecr.aws/docker/library/python:3.12-slim

# Install Lambda Web Adapter — this tiny extension lets us run any HTTP
# framework (FastAPI, Flask, …) inside Lambda with zero code changes.
COPY --from=public.ecr.aws/awsguru/aws-lambda-adapter:0.9.0 /lambda-adapter /opt/extensions/lambda-adapter

WORKDIR /app

COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .

# Lambda Web Adapter forwards Lambda invoke payloads to this local server.
# Setting RESPONSE_STREAM tells LWA to use the streaming invoke mode so
# chunks flow back to the caller in real time.
ENV AWS_LWA_INVOKE_MODE=response_stream
ENV PORT=8080

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
