# M2-B2 — Squelette repo (Athéna RH — audit éthique + anonymisation)

> **Repo template GitHub.** Une seule personne par équipe de deux clique sur
> **« Use this template »** → **Create a new repository** → nomme le repo
> `M2-B2-athena-<prenom1>-<prenom2>` sur son compte GitHub, puis invite l'autre
> (Settings → Collaborators). Ne faites pas de fork.
> Qui crée le repo : mettez-vous d'accord, à l'oral ou par écrit. À défaut,
> c'est la personne dont le prénom vient en premier dans l'ordre alphabétique.
> Les prénoms dans le nom du repo sont rangés par ordre alphabétique.
> `<user>` = le compte GitHub de la personne qui a créé le repo.
> Poste solo : `M2-B2-athena-<prenom>`, sans invitation.
> Repo public, ou privé avec la formatrice invitée en lecture (son
> identifiant GitHub est donné sur Simplonline).
>
> Dans ce README, `<prenom>` = ton prénom en minuscules, sans accent.

Brief **M2-B2 « Audit éthique et anonymisation d'un dataset RH à risque »**.
L'énoncé complet est publié sur **Simplonline** : c'est lui qui fait foi pour les
durées, les livrables et les critères. Ce README est ton tableau de bord.

**Seul `main` est corrigé.** Un travail resté sur une branche n'existe pas pour la correction.

---

## Démarrage

```sh
# 0. Clone le repo et crée ta branche
#    (la personne invitée accepte d'abord l'invitation reçue par mail ;
#     sans clé SSH, utilise l'adresse https://github.com/... du repo)
git clone git@github.com:<user>/M2-B2-athena-<prenom1>-<prenom2>.git
cd M2-B2-athena-<prenom1>-<prenom2>
git switch -c <prenom>

# 1. Environnement virtuel Python 3.11 (dans ce repo, jamais partagé)
python3.11 -m venv .venv && source .venv/bin/activate      # Linux/macOS
# .venv\Scripts\activate                                   # Windows
#   variante uv : uv venv --python 3.11 && source .venv/bin/activate

# 2. Dépendances (installe aussi le modèle spaCy en_core_web_md)
pip install -r requirements.txt                            # variante uv : uv pip install -r requirements.txt

# 3. Dépose les 2 CSV reçus par Discord (fil du brief) dans data/ (voir ci-dessous)
#    puis vérifie : ls data/*.csv   # attendu : les 2 fichiers

# 4. Vérification
python -m pytest                                           # attendu : 2 passed (n'a pas besoin des CSV)
jupyter notebook notebooks/M2-B2_audit.ipynb               # le notebook s'ouvre
```

Les deux CSV de départ sont reçus par Discord, dans le fil du brief : dépose-les dans `data/`, ils ne sont jamais commités (`.gitignore`). Dans une équipe de deux, chacun les dépose sur sa machine.

Fichiers attendus : `adult_income_with_comments.csv` (32 561 lignes) et `audit_sample.csv` (200 lignes). Tout le monde reçoit le **même** jeu (graine fixe), ce qui permet de comparer les résultats. Le `audit_sample_anonymized.csv` que tu produis dans `rendu/<prenom>/` se commite, lui.

> **Corpus bilingue volontaire** : environ 88 % des commentaires sont en anglais,
> 12 % en français. `en_core_web_md` attrape bien les noms anglais et **rate une
> partie des noms français** : c'est un piège réaliste. Tu le **documentes** comme
> une limite de ta détection (regex en complément, ou `fr_core_news_md` sur les
> commentaires français, ligne facultative dans `requirements.txt`).

---

## Travailler à deux (ou seul·e) — règles Git

```sh
# Au quotidien, sur TA branche
git switch <prenom>
git add <fichiers> && git commit -m "feat(audit): compute DI on sex and race"
git push -u origin <prenom>

# Intégrer dans main : ouvre une Pull Request sur GitHub
#   base = main  <-  compare = <prenom>   puis « Merge pull request »
# (à deux, l'autre relit avant de merger ; poste solo : tu merges ta propre PR)

# Échange en séance 1 (avant la PR) : A pousse sa branche (`git push`).
#   B récupère : `git fetch` puis `git merge origin/<prenomA>`.
#   Poste solo : rien à faire.

# Récupérer ce que l'autre a mergé (poste solo : ces trois lignes servent
# seulement à mettre ta branche à jour avec `main`)
git switch main && git pull
git switch <prenom> && git merge main
git push
# Refais ces trois lignes avant d'ouvrir chaque Pull Request.
```

- Une PR vers `main` à la fin de la séance 1 et avant le rendu ; entre les deux, quand tu veux.
- Tes livrables individuels vont dans **`rendu/<prenom>/`** : chacun a son dossier, donc pas de conflit.
- Les fichiers communs (`notebooks/M2-B2_audit.ipynb`, `datasheet.md`) : **une seule personne modifie un fichier à la fois**. Qui tient quoi : mettez-vous d'accord, à l'oral ou par écrit. À deux, un fichier chacun. Poste solo : tu tiens les deux.
- Ne commite jamais directement sur `main`.
- Messages de commit : `type(scope): description`.
- Si `git merge main` annonce un conflit : ouvre le fichier, garde ce qu'il faut entre `<<<<<<<` et `>>>>>>>`, supprime ces marqueurs, puis `git add <fichier> && git commit && git push`. Si tu bloques (ou si tu as commité sur `main` par erreur) : ne force rien, demande dans le fil Discord du brief.

---

## Structure du repo

```
M2-B2-athena-<prenom1>-<prenom2>/
├── data/
│   ├── adult_income_with_comments.csv     # reçu par Discord, non commité (32 561 lignes, 16 colonnes)
│   └── audit_sample.csv                   # reçu par Discord, non commité (200 lignes)
├── notebooks/
│   ├── M2-B2_audit.ipynb                  # commun : audit éthique (tâche 2)
│   └── M2-B2_llm_judge_TEMPLATE.ipynb     # facultatif, non évalué
├── datasheet.md                           # commun : datasheet Gebru (tâche 3)
├── reflexion.md                           # gabarit : à copier dans rendu/<prenom>/
├── src/
│   ├── anonymize.py                       # gabarit : à copier dans rendu/<prenom>/
│   └── test_anonymize_starter.py          # test de départ (2 tests qui passent)
├── rendu/
│   └── <prenom>/                          # TES livrables individuels (à créer)
├── ressources/                            # mini-cours d'appui (lecture juste-à-temps)
├── pytest.ini
├── requirements.txt
└── README.md                              # ce fichier
```

Contenu de `rendu/<prenom>/` à la fin :

```
rendu/<prenom>/
├── anonymize.py                           # anonymize_comments(text: str) -> str
├── test_anonymize.py                      # au moins 1 test qui passe
├── audit_sample_anonymized.csv            # 200 lignes, mêmes colonnes que audit_sample.csv
├── M2-B2_anonymisation.ipynb              # démarche + 5 exemples avant / après
├── reflexion.md                           # 1 page max
└── README.md                              # les 3 preuves (voir plus bas)
```

---

## Mini-cours d'appui

Les mini-cours sont dans [`ressources/`](./ressources/) (lecture juste-à-temps).
L'ordre de mobilisation est dans [`ressources/README.md`](./ressources/README.md).

---

## Démarche attendue

| # | Étape | Mini-cours | Durée |
| --- | --- | --- | --- |
| 1 | Mise en route (repo, branche, environnement) | [`06_Git_binome`](./ressources/06_Git_binome_essentiel.md) | 15 min |
| 2 | Audit éthique : DI sur `sex`, `race`, `native_country` + intersection `sex × race` | [`01_Audit_ethique`](./ressources/01_Audit_ethique_complet_essentiel.md) | 1 h 30 |
| 3 | Datasheet Gebru, 7 sections, 2 pages max | [`02_Datasheet_Gebru`](./ressources/02_Datasheet_Gebru_complet_essentiel.md) | 30 min |
| ✔ | PR vers `main` (fin de la séance 1) | | |
| 4 | Exploration des PII dans `manager_comments` | | 1 h 15 |
| 5 | Détection spaCy NER + regex, vérifiée sur ~10 exemples | [`03_spaCy_NER_PII`](./ressources/03_spaCy_NER_PII_essentiel.md) | 1 h |
| 6 | Stratégie d'anonymisation (`anonymize_comments`) | [`04_Strategies_anonymisation`](./ressources/04_Strategies_anonymisation_essentiel.md) | 2 h |
| 7 | Livrables individuels (test, CSV, notebook, `reflexion.md`) | | 1 h 15 |
| 8 | Les 3 preuves dans `rendu/<prenom>/README.md`, PR, lien sur Simplonline | | 30 min |

Séance 1 : étapes 1 à 3. Entre les deux séances : étapes 4 et 5. Séance 2 : étapes 6 à 8.

Premiers gestes de l'étape 4 :

```sh
mkdir -p rendu/<prenom>
cp src/anonymize.py src/test_anonymize_starter.py rendu/<prenom>/
mv rendu/<prenom>/test_anonymize_starter.py rendu/<prenom>/test_anonymize.py
cp reflexion.md rendu/<prenom>/reflexion.md
```

Crée aussi `rendu/<prenom>/M2-B2_anonymisation.ipynb` : c'est le notebook des étapes 4 et 5.

Avant l'étape 4, mets ta branche à jour : `git switch main && git pull`, puis `git switch <prenom> && git merge main`.
Ouvre le notebook avec `jupyter notebook` lancé depuis la racine du repo, comme au démarrage (les chemins `../../data/` en dépendent).

Dans `rendu/<prenom>/M2-B2_anonymisation.ipynb`, les données se chargent avec `Path("../../data/audit_sample.csv")`
et tu importes ta fonction avec `from anonymize import anonymize_comments`.

Facultatif, non évalué : Presidio ([`05_Presidio`](./ressources/05_Presidio_alternative_essentiel.md)) ;
relecteur LLM local avec Ollama (`notebooks/M2-B2_llm_judge_TEMPLATE.ipynb`).

Compétences visées : **C2 — imiter** (renforcement) + **C3 — adapter** (renforcement).

---

## Ce qui compte vraiment — les 3 preuves

À la place d'une démo, tu colles dans `rendu/<prenom>/README.md` :

1. **Le chiffre clé** : le DI le plus problématique de ton audit (valeur, groupes comparés, verdict).
2. **La sortie de** `python -m pytest rendu/<prenom> -v`. Lance toujours `python -m pytest rendu/<prenom>` (jamais `pytest rendu` : deux `test_anonymize.py` entrent en conflit).
3. **Un commentaire avant / après**, ta stratégie en une ligne, et une limite que tu as identifiée.

Checklist de rendu :

- [ ] Tout est sur `main` (PR mergées), lien du repo déposé sur Simplonline
- [ ] `notebooks/M2-B2_audit.ipynb` et `datasheet.md` complétés
- [ ] `rendu/<prenom>/` contient les 6 fichiers listés plus haut
- [ ] Les 3 preuves sont dans `rendu/<prenom>/README.md`

---

## Conventions de code

- Python 3.11, type hints sur toutes les signatures publiques
- Pas de `print` dans le code livré (dans un notebook : `display()` ou la valeur de la dernière cellule)
- `pathlib.Path` pour les chemins, pas d'argument par défaut mutable

---

## Bloqué·e ?

1. Relis le mini-cours concerné (« Exercice guidé » et « Pièges fréquents »).
2. spaCy ne trouve pas le modèle : `python -c "import spacy; spacy.load('en_core_web_md')"` doit passer. Sinon relance `pip install -r requirements.txt` dans l'environnement activé.
3. Des noms français ne sont pas détectés : c'est attendu, documente-le dans `reflexion.md`.
4. Demande dans le fil Discord du brief, à l'oral ou par écrit, au choix. Par écrit, colle la commande lancée et le message d'erreur complet.
