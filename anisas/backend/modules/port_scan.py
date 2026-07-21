"""Fast, intentionally limited TCP connect scanner."""
import asyncio
import socket

PORTS = [21, 22, 23, 80, 443, 8080, 554]


async def _check_port(ip: str, port: int) -> int | None:
    """Run one blocking socket connection in a worker thread."""
    def connect() -> int:
        with socket.create_connection((ip, port), timeout=1):
            return port

    try:
        return await asyncio.to_thread(connect)
    except OSError:
        return None


async def scan_ports(ip: str) -> list[int]:
    results = await asyncio.gather(*(_check_port(ip, port) for port in PORTS))
    return [port for port in results if port is not None]
