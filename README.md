# Vigie

« Moodle est en panne, ou c'est juste chez moi ? »

Vigie visite les sites utilisés par les étudiants de l'IUT de Montpellier et note s'ils répondent, et en combien de temps.

Sites surveillés :

- Moodle
- l'ENT
- le GitLab du département informatique

## Lancer le projet

Il faut Python 3.14 et Git.

```bash
git clone https://github.com/lucie-valette/vigie.git
cd vigie
python3.14 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python vigie.py
```

Le script écrit ses résultats dans `results.json` :

```json
{
    "site": "Moodle",
    "online": true,
    "code": 200,
    "time_ms": 821,
    "date": "2026-12-26T18:49:14+00:00"
}
```

Les dates sont en UTC. Si le site ne répond pas du tout, `code` et `time_ms` valent `null`.

## Lancer les tests

```bash
python -m pytest
```

À chaque push, GitHub Actions installe le projet, lance les tests, puis exécute le script.

## Mes choix

**Un site est « en ligne » si son code HTTP est inférieur à 500.** Vigie cherche à savoir si le serveur fonctionne.

| Situation | Résultat |
|---|---|
| Code inférieur à 500 (200, 302, 403...) | En ligne |
| Code 500 ou plus | En panne : le serveur signale lui-même un problème |
| Aucune réponse après 10 secondes, ou connexion impossible | En panne |

Le GitLab répond par exemple 302, car il redirige vers sa page de connexion. C'est son fonctionnement normal.

**Les redirections ne sont pas suivies.** Le script teste ainsi le site demandé, et pas celui vers lequel il renvoie.

**Les tests utilisent de fausses réponses.** Ils vérifient mon code, pas l'état des sites. Une panne de Moodle ne doit pas les faire échouer.

**Une panne ne rend pas le pipeline rouge.** Un site en panne est un résultat normal pour Vigie. Le pipeline échoue seulement si le code a un problème.

**Seules des pages publiques sont visitées**, sans identifiant.

## Limites

- **« En ligne » ne veut pas dire que tout marche.** Une page introuvable (404) compte aussi comme en ligne.
- **Vigie peut se tromper si sa propre connexion est coupée.** Tous les sites apparaissent alors en panne. J'ai observé ce cas en coupant le Wi-Fi.
- **Le temps de réponse dépend du lieu de la mesure.** Il est plus long depuis GitHub Actions que depuis mon ordinateur.
- **Il n'y a pas d'historique.** Chaque lancement remplace les résultats précédents.

- **La fréquence actuelle de visite des sites :** 4 fois par jour. Pour ne pas solliciter les sites sans avoir prévenu l'IUT. La conséquence : une panne courte peut être manquée, et nous passerons à 15 minutes après l'accord des administrateurs de l'IUT.

## La suite

- Lancer le script automatiquement à intervalles réguliers.
- Publier une page de statut avec GitHub Pages.
- Construire une deuxième version avec une API, PostgreSQL, Docker et Kubernetes. La première suffit au besoin : la deuxième me sert à apprendre.

Des outils comme [Upptime](https://upptime.js.org/) font déjà ce travail. J'ai choisi de construire le mien pour comprendre chaque étape.