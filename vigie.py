import requests


SITES = [{
    "name": "Moodle",
    "url": "https://moodle.umontpellier.fr"
}, {
    "name": "ENT",
    "url": "https://ent.umontpellier.fr"
}, {
    "name": "GitLab Info",
    "url": "https://gitlabinfo.iutmontp.univ-montp2.fr"
}, {
    "name": "Existe pas",
    "url": "https://ce-site-nexiste-pas.invalid"
}]

def is_online(code):
    return code < 500


def check_accessibility(link):
    try:
        response = requests.get(link['url'], allow_redirects=False, timeout=10)
        is_online_status = is_online(response.status_code)
        return {
            "site": link["name"],
            "online": is_online_status,
            "code": response.status_code,
            "time_reponse": response.elapsed.total_seconds()
        }
    except requests.exceptions.RequestException as e:
        return {
                "site": link["name"], 
                "online": False,
                "code": None,
                "time_reponse": None
                }


def main():
    for link in SITES:
        print(check_accessibility(link))

if __name__ == "__main__":
    main()