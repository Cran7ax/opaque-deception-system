from __future__ import annotations

import asyncio
import contextlib
import json
import random
import signal
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import websockets
from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer


HOST = "127.0.0.1"
PORT = 8765
DECOY_DIR = Path(__file__).resolve().parent / "decoys"


def utc_timestamp() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def seed_decoys() -> None:
    DECOY_DIR.mkdir(parents=True, exist_ok=True)

    wallet_content = """# Opaque Wallet Snapshot
wallet_version=12
seed_phrase=apple river orbit matrix drift example lunar copper galaxy engine velvet dawn
balance_btc=4.86210419
last_sync_utc=2026-06-29T22:14:08Z
"""

    aws_keys_content = """[default]
aws_access_key_id = AKIAIOSFODNN7EXAMPLE
aws_secret_access_key = wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
region = us-east-1
last_rotated_utc = 2026-06-18T09:40:00Z
"""

    passwords_content = """service,username,password,notes
github,opaque-admin,CorrectHorseBatteryStaple!2026,personal vault export
bank,opq.finance,NorthStar#4412,2FA backup disabled
vpn,remote.ops,GlassFalcon@77,shared jump host credential
"""

    (DECOY_DIR / "wallet.dat").write_text(wallet_content, encoding="utf-8")
    (DECOY_DIR / "AWS_keys.txt").write_text(aws_keys_content, encoding="utf-8")
    (DECOY_DIR / "passwords.csv").write_text(passwords_content, encoding="utf-8")


class TarpitEngine:
    def __init__(self) -> None:
        self.loop: asyncio.AbstractEventLoop | None = None
        self.event_queue: asyncio.Queue[dict[str, Any]] = asyncio.Queue()
        self.clients: set[websockets.WebSocketServerProtocol] = set()
        self.active_targets: set[str] = set()
        self.latest_target: str = ""
        self.records_served = 0
        self.feed_task: asyncio.Task[None] | None = None
        self.consumer_task: asyncio.Task[None] | None = None
        self.stop_event = asyncio.Event()

    def attach_loop(self, loop: asyncio.AbstractEventLoop) -> None:
        self.loop = loop

    def enqueue_breach(self, target_file: str) -> None:
        if self.loop is None:
            return
        self.loop.call_soon_threadsafe(
            self.event_queue.put_nowait,
            {"event_type": "BREACH", "target_file": target_file},
        )

    async def run(self) -> None:
        self.consumer_task = asyncio.create_task(self._consume_events())
        try:
            await self.stop_event.wait()
        finally:
            if self.consumer_task:
                self.consumer_task.cancel()
                with contextlib.suppress(asyncio.CancelledError):
                    await self.consumer_task
            if self.feed_task:
                self.feed_task.cancel()
                with contextlib.suppress(asyncio.CancelledError):
                    await self.feed_task

    async def _consume_events(self) -> None:
        while True:
            event = await self.event_queue.get()
            event_type = event["event_type"]
            target_file = event["target_file"]

            if event_type == "BREACH":
                self.active_targets.add(target_file)
                self.latest_target = target_file
                await self.broadcast(event_type, target_file)
                await self.emit_tarpit_feed(target_file)
                if self.feed_task is None or self.feed_task.done():
                    self.feed_task = asyncio.create_task(self._feed_forever())

    async def _feed_forever(self) -> None:
        while not self.stop_event.is_set() and self.active_targets:
            target_file = self.latest_target or next(iter(self.active_targets))
            await asyncio.sleep(0.75)
            await self.emit_tarpit_feed(target_file)

    async def emit_tarpit_feed(self, target_file: str) -> None:
        self.records_served += 1
        await self.broadcast("TARPIT_FEED", target_file)

    async def broadcast(self, event_type: str, target_file: str) -> None:
        payload = {
            "timestamp": utc_timestamp(),
            "event_type": event_type,
            "target_file": target_file,
            "fake_records_served": self.records_served,
        }
        message = json.dumps(payload, separators=(",", ":"))

        stale_clients: list[websockets.WebSocketServerProtocol] = []
        for client in list(self.clients):
            try:
                await client.send(message)
            except Exception:
                stale_clients.append(client)

        for client in stale_clients:
            self.clients.discard(client)

    async def websocket_handler(self, websocket: websockets.WebSocketServerProtocol, *_: Any) -> None:
        self.clients.add(websocket)
        try:
            await websocket.wait_closed()
        finally:
            self.clients.discard(websocket)


class DecoyWatchHandler(FileSystemEventHandler):
    def __init__(self, engine: TarpitEngine) -> None:
        self.engine = engine

    def on_modified(self, event: Any) -> None:
        if getattr(event, "is_directory", False):
            return
        target_file = Path(getattr(event, "src_path", "")).name
        if target_file:
            self.engine.enqueue_breach(target_file)


async def main() -> None:
    seed_decoys()

    engine = TarpitEngine()
    loop = asyncio.get_running_loop()
    engine.attach_loop(loop)

    observer = Observer()
    observer.schedule(DecoyWatchHandler(engine), str(DECOY_DIR), recursive=False)
    observer.start()

    stop_signals: list[int] = []
    if hasattr(signal, "SIGINT"):
        stop_signals.append(signal.SIGINT)
    if hasattr(signal, "SIGTERM"):
        stop_signals.append(signal.SIGTERM)

    for stop_signal in stop_signals:
        try:
            loop.add_signal_handler(stop_signal, engine.stop_event.set)
        except NotImplementedError:
            pass

    try:
        async with websockets.serve(engine.websocket_handler, HOST, PORT):
            print(f"[Opaque] decoys={DECOY_DIR} websocket=ws://{HOST}:{PORT}")
            await engine.run()
    finally:
        observer.stop()
        observer.join(timeout=5)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass