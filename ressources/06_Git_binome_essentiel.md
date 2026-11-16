# Git à deux (ou seul·e) — Mini-cours

> Brief associé : M2-B2 (séance 1 et rendu)
> Pré-requis : git de base maîtrisé (clone, commit, push, branches).

## Pourquoi cette techno ?

Premier brief du parcours où deux personnes partagent **un seul repo**. L'enjeu est
simple : ne pas s'écraser, se relire, et que ce qui compte arrive dans `main`
(seul `main` est corrigé).

Le modèle retenu est le plus sobre : **un repo, une branche par personne,
une pull request (PR) vers `main`**. Les alternatives (fork par personne, travail
direct sur `main`, branches par fonctionnalité) ajoutent des étapes ou des conflits
pour un brief de 8 h.

Au poste solo, le fonctionnement est identique : tu es seul·e sur le repo et tu
merges ta propre PR.

## Concepts clés

- **Une branche par personne**, nommée par le prénom (`git switch -c <prenom>`).
- **Un dossier par personne** : `rendu/<prenom>/`. Deux personnes ne modifient jamais le même fichier, donc pas de conflit.
- **Fichiers communs** (notebook d'audit, datasheet) : un seul auteur par fichier à la fois. Convenez-vous de qui tient quoi.
- **Pull request** : demande d'intégration de ta branche dans `main`. À deux, l'autre relit avant de merger ; l'explication peut se faire en commentaire de la PR, à l'oral ou par écrit, au choix.
- **`Co-authored-by:`** (facultatif) : ligne en fin de message de commit qui signale un travail fait à deux.

## Exemple minimal qui tourne

Dans un dossier de test (le repo a un `main` poussé sur GitHub) :

```sh
git switch -c alice                     # ta branche
mkdir -p rendu/alice && echo "# alice" > rendu/alice/README.md
git add rendu/alice
git commit -m "docs(rendu): add alice folder"
git push -u origin alice
# GitHub : Compare & pull request, base = main, puis « Merge pull request »

git switch main && git pull             # récupérer ce qui est dans main
git switch alice && git merge main      # remettre ta branche à jour
```

Commit à deux, avec une ligne vide avant `Co-authored-by:` :

```sh
git commit -m "feat(audit): compute DI on sex and race

Co-authored-by: Bob Martin <bob@example.org>"
```

## Exercice guidé

1. Une personne crée le repo depuis le template (« Use this template »), invite l'autre (Settings, Collaborators). Poste solo : tu crées le repo, sans invitation.
2. Chacun clone, crée sa branche (`git switch -c <prenom>`) et pousse un fichier `rendu/<prenom>/README.md`.
3. Chacun ouvre une PR vers `main` ; l'autre la merge (poste solo : tu merges la tienne). C'est un essai : ce README sera remplacé par tes vrais livrables.
4. Chacun fait `git switch main && git pull`, puis `git switch <prenom> && git merge main`.

Si tu bloques plus de 10 minutes ici, demande dans le fil Discord du brief : c'est plus simple que de rester bloqué·e.

## Pièges fréquents

| Piège | Conséquence |
| --- | --- |
| Commit directement sur `main` | Écrase ou bloque le travail de l'autre ; demande de l'aide, ne force rien |
| Travail resté sur une branche | N'existe pas pour la correction : seul `main` est corrigé |
| Deux personnes éditent le même fichier commun | Conflit de merge, surtout sur un notebook |
| Livrable individuel hors de `rendu/<prenom>/` | Conflit avec l'autre personne |
| Oublier `git merge main` avant d'ouvrir la PR | Conflits évitables, branche en retard |

**Symptôme → cause probable** :

| Symptôme | Cause probable |
| --- | --- |
| `git push` refusé : permission denied | L'autre n'a pas invité, ou n'a pas encore accepté l'invitation reçue par mail |
| `git push` échoue sans clé SSH | Utilise l'adresse `https://github.com/...` du repo à la place de `git@github.com:...` |
| Ma branche est invisible sur GitHub | Oubli de `git push -u origin <prenom>` |
| GitHub n'affiche pas le co-auteur | Ligne vide manquante avant `Co-authored-by:`, ou e-mail différent de celui du profil GitHub |
| Marqueurs `<<<<<<<` dans un fichier | Conflit : garde ce qu'il faut, supprime les marqueurs, puis `git add <fichier> && git commit && git push` |

## Pour aller plus loin

- **GitHub Docs — Co-authored commits** : <https://docs.github.com/fr/pull-requests/committing-changes-to-your-project/creating-and-editing-commits/creating-a-commit-with-multiple-authors>
- **GitHub Docs — Pull requests** : <https://docs.github.com/fr/pull-requests>

## Vérification (checklist)

- [ ] Le repo est créé avec le bon nom (`M2-B2-athena-<prenom1>-<prenom2>` ; poste solo : `M2-B2-athena-<prenom>`)
- [ ] J'ai ma branche `<prenom>` et mon dossier `rendu/<prenom>/`
- [ ] J'ai mergé au moins une PR dans `main` (l'essai de l'exercice guidé suffit)
- [ ] Je sais que seul `main` est corrigé
