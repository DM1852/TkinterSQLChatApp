"""The chat server: accepts connections from chat windows and passes messages between them."""

import asyncio

HOST = "127.0.0.1"
PORT = 5500


class ChatServer:
    """Listens for chat clients and handles each connection."""

    def __init__(self, host: str, port: int) -> None:
        self.host = host
        self.port = port

    async def run(self) -> None:
        """Start listening, then keep the server running until it's stopped."""
        server = await asyncio.start_server(self.handle_client, self.host, self.port)
        print(f"[STARTED] Listening on {self.host}:{self.port}")
        async with server:
            await server.serve_forever()

    async def handle_client(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
        """Read messages from one client until it disconnects."""
        address = writer.get_extra_info("peername")
        print(f"[CONNECTED] {address}")

        while True:
            line = await reader.readline()
            if not line:
                break
            text = line.decode("utf-8").strip()
            print(f"[MESSAGE] {address}: {text}")

        print(f"[DISCONNECTED] {address}")
        writer.close()
        await writer.wait_closed()


def main() -> None:
    """Start the chat server."""
    server = ChatServer(HOST, PORT)
    try:
        asyncio.run(server.run())
    except KeyboardInterrupt:
        print("[STOPPED] Server stopped")


if __name__ == "__main__":
    main()