# ANISAS

ANISAS (Autonomous Network Intelligence & Security Assessment System) is a small web application that checks one public IPv4 address. It looks up basic network ownership information, checks a small set of common TCP ports, makes a rule-based device guess, and creates reports.

## Features

- Validates one public IPv4 address before scanning
- Looks up ISP, country, and organization data
- Concurrently checks ports 21, 22, 23, 80, 443, 8080, and 554
- Produces a device guess and simple risk score
- Saves JSON and PDF reports in `reports/`
- Provides a plain React dashboard

## Tech stack

- Backend: Python, FastAPI, asyncio, requests, socket networking
- Frontend: React functional components and Axios
- Reports: ReportLab PDF and JSON files

## Setup

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm start
```

Open http://localhost:3000. The API runs at http://localhost:8000.

## Usage

1. Enter a public IP address, such as `8.8.8.8`.
2. Click **Start Scan**.
3. View the results and use the JSON or PDF links for the generated report.

## Limitations

- Only performs a basic scan of seven selected TCP ports.
- Does not identify vulnerabilities or perform deep network scanning.
- Ownership lookup depends on the public ip-api service; a scan still completes if it is unavailable.
- Intended for safe demo use and authorized assessment only.

## Legal disclaimer

Use only on authorized networks.
