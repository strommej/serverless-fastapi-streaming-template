import asyncio
import json

from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

app = FastAPI(
    title="Serverless Streaming API",
    description="A serverless FastAPI template with streaming responses, deployed on AWS Lambda behind API Gateway.",
    version="0.1.0",
)


class PromptRequest(BaseModel):
    prompt: str


class MessageChunk(BaseModel):
    message: str


@app.get("/health")
async def health():
    return {"status": "ok"}


async def _generate_chunks(prompt: str):
    """Simulate a streaming LLM response.

    Replace this generator with real LLM / RAG logic
    (e.g. LangChain, Bedrock, OpenAI) to stream actual tokens.
    """
    words = [
        "Hi ",
        "there! ",
        "You ",
        "asked: ",
        f'"{prompt}" ',
        "— ",
        "this ",
        "is ",
        "a ",
        "streamed ",
        "serverless ",
        "response. ",
        "Swap ",
        "this ",
        "stub ",
        "for ",
        "your ",
        "RAG ",
        "pipeline!",
    ]
    for word in words:
        chunk = json.dumps({"message": word}) + "\n"
        yield chunk
        await asyncio.sleep(0.08)


@app.post(
    "/prompt",
    response_class=StreamingResponse,
    responses={200: {"description": "Newline-delimited JSON stream of message chunks"}},
)
async def prompt_endpoint(body: PromptRequest):
    """Stream a response to the given prompt as newline-delimited JSON.

    Each line is a JSON object: `{"message": "token "}`.
    """
    return StreamingResponse(
        _generate_chunks(body.prompt),
        media_type="application/x-ndjson",
    )
