#!/usr/bin/env python3
# Walkie-Talkie WebSocket Server
# Termux: pip install websockets
# Run: python server.py
# Then serve walkie.html: python -m http.server 8080

import asyncio
import websockets

clients = set()

async def handler(ws):
    clients.add(ws)
    print(f"[+] Connected. Total: {len(clients)}")
    try:
        async for message in ws:
            targets = clients - {ws}
            if targets:
                await asyncio.gather(*[c.send(message) for c in targets])
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        clients.discard(ws)
        print(f"[-] Disconnected. Total: {len(clients)}")

async def main():
    print("Walkie-Talkie server on ws://0.0.0.0:8765")
    async with websockets.serve(handler, "0.0.0.0", 8765):
        await asyncio.Future()

asyncio.run(main())
