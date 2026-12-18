import asyncio
import tornado.websocket

async def main():
    while True:
        try:
            print("Reading...")
            connection = await tornado.websocket.websocket_connect(
                "ws://localhost:8888/websocket/",
                ping_interval=10,
                ping_timeout=10,
            )
            while True:
                message = await connection.read_message()
                if message is None:
                    print("Disconnected, reconnecting...")
                    break
                print(f"Received word from server: {message}")
        except Exception:
            print("Could not reconnect, retrying in 3 seconds...")
        await asyncio.sleep(3)

if __name__ == "__main__":
    asyncio.run(main())
