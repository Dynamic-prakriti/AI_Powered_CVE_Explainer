import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
NVD_API_URL = "https://services.nvd.nist.gov/rest/json/cves/2.0"
TTL_DAYS = 30
