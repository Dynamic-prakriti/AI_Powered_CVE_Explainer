from cve_fetcher import fetch_cve_details
from ai_explainer import explain_cve
from knowledge_base import (
    init_db,
    save_cve,
    load_cve_if_valid
)

SEPARATOR = "\n" + "=" * 80 + "\n\n\n"

def main():
    init_db()

    cve_id = input("\nEnter CVE ID (e.g. CVE-2021-44228): ").strip()

    # 1️⃣ Try local cache first (fast)
    cached = load_cve_if_valid(cve_id)
    if cached:
        print("\n⚡ Explanation loaded from local knowledge base")
        print(SEPARATOR)
        print(cached)
        print(SEPARATOR)
        return

    # 2️⃣ Fetch fresh CVE data
    print("\n🌐 Fetching latest CVE information...")
    cve_data = fetch_cve_details(cve_id)

    # 3️⃣ Generate AI explanation
    print(" Generating explanation...\n")
    explanation = explain_cve(cve_data)

    # 4️⃣ Display result
    print(SEPARATOR)
    print(explanation)
    print(SEPARATOR)

    # 5️⃣ Save for future use
    save_cve(cve_id, explanation)
    print("\n✔ Saved for faster lookup next time")

if __name__ == "__main__":
    main()
