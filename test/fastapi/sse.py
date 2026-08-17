import uvicorn
from fastapi.responses import StreamingResponse
import asyncio
from fastapi import FastAPI, Request

app = FastAPI(title="SSE 测试")

async def generate_stream():
    # 模拟流式输出（逐字返回）
    words = ["你", "好", "，", "这", "是", "流", "式", "响", "应"]
    for word in words:
        await asyncio.sleep(0.5)
        yield word.encode("utf-8")  # 流式输出需返回字节流

@app.get("/stream")
async def stream_response():
    return StreamingResponse(generate_stream(), media_type="text/event-stream")

if __name__ == '__main__':
    uvicorn.run("sse:app", host="127.0.0.1", port=8000, reload=True)
