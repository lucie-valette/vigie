import requests

r = requests.get('https://moodle.umontpellier.fr', timeout=10)

if(r.status_code == 200):
    print("Le site est accessible.")
    print("Temps de réponse :", r.elapsed.total_seconds(), "secondes")
else:
    print("Le site n'est pas accessible. Code d'erreur :", r.status_code)

