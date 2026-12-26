import requests
import json
from datetime import datetime, timezone

SITES = [{
    "name": "Moodle",
    "url": "https://moodle.umontpellier.fr"
}, {
    "name": "ENT",
    "url": "https://ent.umontpellier.fr"
}, {
    "name": "GitLab Info",
    "url": "https://gitlabinfo.iutmontp.univ-montp2.fr"
}]

def is_online(code):
    return code <= 500


def check_accessibility(link):
    try:
        response = requests.get(link['url'], allow_redirects=False, timeout=10)
        is_online_status = is_online(response.status_code)
        return {
            "site": link["name"],
            "online": is_online_status,
            "code": response.status_code,
            "time_ms": round(response.elapsed.total_seconds() * 1000),
            "date": datetime.now(timezone.utc).isoformat(timespec="seconds")
        }
    except requests.exceptions.RequestException as e:
        return {
                "site": link["name"], 
                "online": False,
                "code": None,
                "time_ms": None,
                "date": datetime.now(timezone.utc).isoformat(timespec="seconds")
                }


def main():
    results = []
    for link in SITES:
        results.append(check_accessibility(link))
    with open("results.json", "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    main()