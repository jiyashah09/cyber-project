"""Persist each scan as JSON and a short PDF report."""
import json
from datetime import datetime, timezone
from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


def generate_reports(result: dict, reports_dir: Path) -> dict[str, str]:
    reports_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    safe_ip = result["ip"].replace(".", "_")
    json_path = reports_dir / f"scan_{safe_ip}_{stamp}.json"
    pdf_path = reports_dir / f"scan_{safe_ip}_{stamp}.pdf"
    json_path.write_text(json.dumps(result, indent=2), encoding="utf-8")

    styles = getSampleStyleSheet()
    story = [Paragraph("ANISAS Security Assessment Report", styles["Title"]), Spacer(1, 12)]
    summary = f"IP: {result['ip']}<br/>ISP: {result['isp']}<br/>Country: {result['country']}<br/>Organization: {result['org']}"
    sections = [("Summary", summary), ("Open Ports", ", ".join(map(str, result["open_ports"])) or "No selected ports were open"),
                ("Device Guess", result["device_guess"]), ("Risk Score", f"{result['risk_score']} ({result['severity']})")]
    for heading, body in sections:
        story += [Paragraph(heading, styles["Heading2"]), Paragraph(body, styles["BodyText"]), Spacer(1, 8)]
    SimpleDocTemplate(str(pdf_path), pagesize=letter).build(story)
    return {"json": f"/reports/{json_path.name}", "pdf": f"/reports/{pdf_path.name}"}
