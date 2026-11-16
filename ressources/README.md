# Ressources M2-B2 — Audit éthique + anonymisation Athéna RH

> Brief associé : **M2-B2**. L'énoncé complet est publié sur **Simplonline** :
> c'est lui qui fait foi pour les durées, les livrables et les critères.

## Organisation du brief

- **Séance 1** : tâches 1 à 3, à deux (ou poste solo)
- **Entre les deux séances** : tâches 4 et 5, individuelles
- **Séance 2** : tâches 6 à 8, individuelles

## Ordre de mobilisation

| Tâche | Mini-cours associé |
|---|---|
| 1. Mise en route | [`06_Git_binome_essentiel.md`](./06_Git_binome_essentiel.md) |
| 2. Audit éthique complet | [`01_Audit_ethique_complet_essentiel.md`](./01_Audit_ethique_complet_essentiel.md) |
| 3. Datasheet | [`02_Datasheet_Gebru_complet_essentiel.md`](./02_Datasheet_Gebru_complet_essentiel.md) |
| 4. Exploration des PII | (manuel : lire des exemples) |
| 5. Détection par spaCy NER | [`03_spaCy_NER_PII_essentiel.md`](./03_spaCy_NER_PII_essentiel.md) |
| 6. Stratégie d'anonymisation | [`04_Strategies_anonymisation_essentiel.md`](./04_Strategies_anonymisation_essentiel.md) |
| 7 et 8. Livrables et preuves | (README racine) |
| Facultatif, non évalué | [`05_Presidio_alternative_essentiel.md`](./05_Presidio_alternative_essentiel.md) |

Tu n'es pas obligé·e de lire les mini-cours en amont : chacun est conçu pour être
consulté **au moment où tu en as besoin**, pendant la tâche correspondante
(lecture et exercice guidé).

## Ce qu'on cherche à atteindre

- Un notebook d'audit éthique chiffré, une datasheet Gebru (7 sections, 2 pages max)
- Dans `rendu/<prenom>/` : `anonymize.py`, un test, le sample anonymisé, un notebook, `reflexion.md` et un `README.md` avec 3 preuves

Compétences visées : **C2 niveau 1 (imiter)** et **C3 niveau 2 (adapter)**.

## Liens externes

Toutes les URLs externes des mini-cours sont dans [`liens_officiels.md`](./liens_officiels.md).

## Bloqué·e ?

1. Relis le mini-cours de ta tâche : « Exercice guidé » et « Pièges fréquents ».
2. spaCy ne charge pas le modèle : relance `pip install -r requirements.txt` dans l'environnement activé.
3. À deux, si vous bloquez tous les deux : posez la question dans le fil Discord du brief.
4. Aide à l'oral ou par écrit dans le fil Discord du brief, au choix.
