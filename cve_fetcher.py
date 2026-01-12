import requests
from config import NVD_API_URL

def fetch_cve_details(cve_id):
    response = requests.get(
        NVD_API_URL,
        params={"cveId": cve_id},
        timeout=15
    )
    response.raise_for_status()

    vuln = response.json()["vulnerabilities"][0]["cve"]

    return {
        "id": cve_id,
        "description": vuln["descriptions"][0]["value"]
    }
