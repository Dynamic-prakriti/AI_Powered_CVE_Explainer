from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def explain_cve(cve):
    prompt = f"""
Explain the following CVE in simple terms.

CVE ID: {cve['id']}
Description: {cve['description']}

Include:
1. What the vulnerability is
2. Likely attacker TTPs
3. Real-world example
4. Impact
5. Remediation
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()
