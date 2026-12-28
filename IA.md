# Usage de l'IA dans Vigie

J'ai utilisé Claude comme tuteur : il explique les concepts que j'ai pas compris et relit mon code. Ce fichier dit qui a fait quoi. Il a été rédigé par l'IA à partir de nos échanges.

## Version 1

| Partie | Ce que j'ai fait | Ce que l'IA a fait |
|---|---|---|
| `vigie.py` | J'ai écrit le code et ajouté la gestion des sites qui ne répondent pas | Elle a relu, montré la structure sur un autre exemple (la structure pour un code en Python propre car je n'ai pas fait de "gros" projet en Python avant) |
| `test_vigie.py` | J'ai écrit les tests de `is_online`, de l'erreur serveur, du site injoignable et du site trop lent | Elle a m'a conseillé un test pour simuler un site qui n'existe pas / non accessible |
| `test.yml` | J'ai écrit un premier essai |  |
| `check.yml` | J'ai écrit le premier essai et adapté la publication à mon projet | Elle a corrigé l'horaire |
| Fréquence des visites | J'ai décidé de limiter les visites tant que l'IUT n'est pas prévenu |  |
| `site/` | J'ai testé la page sur mon ordinateur | Elle a écrit le HTML, le CSS et le JavaScript |
| `README.md` et ce fichier | J'ai fourni une partie des explications | Elle les a rédigés |

## Des erreurs de l'IA

- **La redirection de l'ENT.** L'IA affirmait que l'ENT renvoyait une redirection HTTP vers la page de connexion. Mon script a reçu un code 200 : la redirection ne vient donc pas de la réponse HTTP.
- **Le dossier `.idea/`.** L'IA l'avait oublié dans le `.gitignore`. Je l'ai vu apparaître avec `git status`, avant mon premier commit.

## Ma règle

J'écris moi-même la première version du script, des pipelines, et plus tard de Docker et de Kubernetes. L'IA peut écrire la page web et la documentation.