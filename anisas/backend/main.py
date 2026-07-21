"""ANISAS API: a small, authorized-use network assessment demo."""
from __future__ import annotations

import asyncio
import ipaddress
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from modules.asn_lookup import lookup_asn
from modules.device_guess import guess_device
from modules.port_scan import scan_ports
from modules.report_generator import generate_reports
from modules.risk_analysis import analyze_risk

app = FastAPI(title="ANISAS", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

REPORTS_DIR = Path(__file__).resolve().parents[1] / "reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
app.mount("/reports", StaticFiles(directory=str(REPORTS_DIR)), name="reports")


class ScanRequest(BaseModel):
    ip: str


def valid_public_ip(value: str) -> str:
    """Return a normalized public IPv4 address or raise a clear API error."""
    try:
        address = ipaddress.ip_address(value.strip())
    except ValueError as exc:
        raise HTTPException(status_code=422, detail="Enter a valid IPv4 address.") from exc
    if address.version != 4 or not address.is_global:
        raise HTTPException(status_code=422, detail="Enter one public IPv4 address.")
    return str(address)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/scan")
async def scan(request: ScanRequest) -> dict[str, Any]:
    """Run all independent scan steps and retain partial results on failures."""
    ip = valid_public_ip(request.ip)
    errors: list[str] = []

    # ASN HTTP lookup and socket checks are independent, so run both together.
    asn_task = asyncio.create_task(asyncio.to_thread(lookup_asn, ip))
    ports_task = asyncio.create_task(scan_ports(ip))
    asn_result, ports_result = await asyncio.gather(asn_task, ports_task, return_exceptions=True)

    if isinstance(asn_result, Exception):
        errors.append(f"ASN lookup unavailable: {asn_result}")
        asn_result = {"isp": "Unknown", "country": "Unknown", "org": "Unknown"}
    if isinstance(ports_result, Exception):
        errors.append(f"Port scan unavailable: {ports_result}")
        ports_result = []

    try:
        device = guess_device(ports_result)
    except Exception as exc:  # Defensive: scanning still returns useful data.
        errors.append(f"Device guess unavailable: {exc}")
        device = "Unknown"
    try:
        risk = analyze_risk(ports_result)
    except Exception as exc:
        errors.append(f"Risk analysis unavailable: {exc}")
        risk = {"risk_score": 0, "severity": "Low"}

    result: dict[str, Any] = {
        "ip": ip,
        **asn_result,
        "open_ports": ports_result,
        "device_guess": device,
        **risk,
        "errors": errors,
    }
    try:
        result["report_files"] = generate_reports(result, REPORTS_DIR)
    except Exception as exc:
        errors.append(f"Report generation unavailable: {exc}")
        result["report_files"] = {}
    return result
