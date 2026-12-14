# Datasheet — Adult Income enrichi (Athéna RH v1.0.0)

> Document accompagnant le dataset livré à Athéna RH.
> **Modèle Gebru et al. (2018), 7 sections, 2 pages max.**
> Auteur(s) en tête (poste solo : ton prénom).

**Auteurs** : <prénom1>, <prénom2>
**Date** : <date>
**Version** : v1.0.0

## 1. Motivation

> Pourquoi ce dataset existe ? Qui l'a créé ?

- ...

## 2. Composition

> Combien d'observations, quelles colonnes, types, distribution cible,
> **variables sensibles signalées explicitement**, + le résumé du
> verdict éthique (DI les plus problématiques).

| Aspect | Valeur |
|---|---|
| Nombre de lignes | ... |
| Nombre de colonnes | 16 (14 features UCI + cible `income` + `manager_comments` synthétique) |
| Cible | `income` : `<=50K` / `>50K` |
| Distribution cible | ... |
| Variables sensibles | `sex`, `race`, `native_country`, `marital_status` (`marital_status` est sensible mais non auditée dans ce brief : l'audit porte sur les 3 autres) |

**Schéma des colonnes** :

| Colonne | Type | Note |
|---|---|---|
| `age` | int | 17 — 90 |
| `workclass` | str | Statut de travail (9 modalités) |
| `education` | str | Diplôme (16 modalités) |
| `marital_status` | str | ⚠️ Sensible |
| `occupation` | str | Profession (15 modalités) |
| `relationship` | str | Position familiale (6 modalités) |
| `race` | str | ⚠️ Sensible (5 modalités) |
| `sex` | str | ⚠️ Sensible binaire |
| `capital_gain` / `capital_loss` | int | Très asymétriques (médiane 0) |
| `hours_per_week` | int | 1 — 99 |
| `native_country` | str | ⚠️ Sensible (40+ modalités) |
| `income` (cible) | str | `<=50K`, `>50K` |
| `manager_comments` | str | Texte libre **avec PII** — à anonymiser (séance 2) |

**Résumé verdict éthique** :
- DI le plus problématique : ...
- Intersectionnalités notables : ...

## 3. Processus de collecte

> Origine UCI Adult Census 1994 + enrichissement Athéna RH.

- ...

## 4. Preprocessing appliqué

> Ce que **vous** avez fait sur les données pendant l'audit.

- ...

## 5. Usages prévus / à éviter

**Usages prévus** :
- ...

**Usages à éviter** :
- ...

## 6. Distribution

- Destinataire : Athéna RH (Laurence Béthencourt, DPO)
- Format : CSV
- Conditions : ...

## 7. Maintenance

- Mainteneur·euse(s) : <prénom1>, <prénom2> (poste solo : <prénom>)
- Version : v1.0.0 — <date>
- Signaler un problème : ...

---

*Datasheet produite dans le cadre du brief M2-B2.*