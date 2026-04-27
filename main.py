import asyncio
import os
from aiohttp import web, WSMsgType
from bilibili_api import live
from openai import OpenAI
from tts_module import TTS, play_audio

# =========================
# 配置
# =========================
ROOM_ID = 1926784536             # B站直播间ID
API_KEY = "sk-6250a094e6f14df39dd23a2fac225d9a"      # AI Key
UID = None                        # 如果需要登录填UID
SESSDATA = None                   # 如果需要登录填SESSDATA

# =========================
# 加载人设
# =========================
PERSONA_FILE = "persona.txt"

def load_persona():
    if not os.path.exists(PERSONA_FILE):
        raise FileNotFoundError(f"缺少 {PERSONA_FILE} 文件，请先新建并写入人设内容。")
    with open(PERSONA_FILE, "r", encoding="utf-8") as f:
        return f.read().strip()

persona_text = load_persona()

# =========================
# AI 客户端初始化
# =========================
client = OpenAI(api_key=API_KEY, base_url="https://api.deepseek.com")

def chat_with_ai(user_input: str) -> str:
    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": persona_text},
                {"role": "user", "content": user_input}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"[AI 调用失败: {e}]"

# =========================
# TTS 模块初始化
# =========================
tts = TTS()

# =========================
# WebSocket 服务
# =========================
clients = set()

async def websocket_handler(request):
    ws = web.WebSocketResponse()
    await ws.prepare(request)
    clients.add(ws)
    try:
        async for msg in ws:
            if msg.type == WSMsgType.TEXT:
                pass
    finally:
        clients.remove(ws)
    return ws

async def broadcast(message: str):
    for ws in clients:
        await ws.send_str(message)

# =========================
# B站弹幕监听
# =========================
async def listen_danmaku():
    if UID and SESSDATA:
        room = live.LiveDanmaku(ROOM_ID, uid=UID, csrf=SESSDATA)
    else:
        room = live.LiveDanmaku(ROOM_ID)

    @room.on("DANMU_MSG")
    async def on_danmaku(event):
        data = event.get("data", {})
        info = data.get("info")
        if not info:
            return
        msg = info[1]
        print(f"[弹幕] 收到: {msg}")
        reply = chat_with_ai(msg)
        print(f"[AI 回复] {reply}")
        await broadcast(reply)
        # TTS播放
        audio_file = tts.synthesize(reply)
        play_audio(audio_file)

    print(f"开始监听 B站直播间 {ROOM_ID} 弹幕...")
    await room.connect()

# =========================
# 启动 aiohttp 服务
# =========================
async def start_server():
    app = web.Application()
    app.router.add_get("/ws", websocket_handler)
    app.router.add_static("/", "./")  # 当前目录放 HTML 文件
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "localhost", 8081)
    await site.start()
    print("WebSocket 服务启动: ws://localhost:8081/ws")
    while True:
        await asyncio.sleep(3600)

# =========================
# 主入口
# =========================
async def main():
    await asyncio.gather(start_server(), listen_danmaku())

if __name__ == "__main__":
    asyncio.run(main())
