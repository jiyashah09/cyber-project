"""Small wrapper around the free ip-api lookup endpoint."""
import requests


def lookup_asn(ip: str) -> dict[str, str]:
    fallback = {"isp": "Unknown", "country": "Unknown", "org": "Unknown"}
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}", timeout=3)
        data = response.json()
        if response.ok and data.get("status") == "success":
            return {
                "isp": data.get("isp") or "Unknown",
                "country": data.get("countryCode") or data.get("country") or "Unknown",
                "org": data.get("org") or "Unknown",
            }
    except (requests.RequestException, ValueError):
        pass
    return fallback
