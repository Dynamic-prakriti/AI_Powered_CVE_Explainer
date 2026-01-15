AI-Powered CVE Explainer & Personal Vulnerability Knowledge Base

An AI-assisted cybersecurity tool that allows users to input a CVE ID and receive a simple, human-readable explanation of the vulnerability, including TTPs, impact, remediation, while automatically building a personal knowledge base of previously analyzed CVEs.

Features

Live CVE Fetching from NVD (authoritative source)
AI-generated explanations in simple terms
Personal knowledge base using SQLite
Smart caching with TTL (avoids repeated AI calls)
Automatic refresh when CVE data becomes stale


Prerequisites

Python 3.10+
OpenAI API key
Internet access (for first-time CVE fetch)

Installation & Setup

1️ Clone the repository
git clone https://github.com/yourusername/cve-ai-explainer.git
cd cve-ai-explainer

2️ Create and activate virtual environment
python -m venv venv


Windows
venv\Scripts\activate

Linux/macOS
source venv/bin/activate

3️ Install dependencies
pip install openai requests python-dotenv

4️ Create .env file

In the project root:
OPENAI_API_KEY=XX-xxxxxxxxxxxxxxxxxxxxxxxx

⚠️ Never commit this file to GitHub.

5️ Run the application
python app.py

