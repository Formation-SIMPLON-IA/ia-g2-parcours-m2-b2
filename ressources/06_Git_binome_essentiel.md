# Git : branche et pull request — Mini-cours

> Brief associé : M2-B2 (séance 1 et rendu)
> Pré-requis : git de base maîtrisé (clone, commit, push, branches).

## Pourquoi cette techno ?

En M2-B2, chacun travaille dans **son propre repo**. L'enjeu : que ce qui compte
arrive dans `main` (seul `main` est corrigé), avec un historique propre et une
habitude de travail qui ressemble à un vrai projet.

Le modèle retenu est le plus sobre : **un repo créé depuis le template, une
branche à ton prénom, une pull request (PR) vers `main` que tu merges toi-même**.
Les alternatives (fork, travail direct sur `main`, branches par fonctionnalité)
ajoutent des étapes pour un brief de 8 h. Travailler sur `main` directement est
possible techniquement, mais tu perds la trace de ce qui a été fusionné et quand.

## Concepts clés

- **Un repo par personne** : « Use this template » (pas de fork, pas d'invitation), nommé `M2-B2-athena-<prenom>`. Public, ou privé avec la formatrice invitée en lecture.
- **Une branche à ton prénom** (`git switch -c <prenom>`) : tu y travailles et tu y commites.
- **Pull request** : demande d'intégration de ta branche dans `main`. Tu la merges toi-même, en fin de séance 1 et avant le rendu.
- **Dossier de rendu** : `rendu/<prenom>/` pour les livrables individuels.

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

## Exercice guidé

1. Crée ton repo depuis le template (« Use this template »), nommé `M2-B2-athena-<prenom>`.
2. Clone-le, crée ta branche (`git switch -c <prenom>`) et pousse un fichier `rendu/<prenom>/README.md`.
3. Ouvre une PR vers `main` et merge-la. C'est un essai : ce README sera remplacé par tes vrais livrables.
4. Fais `git switch main && git pull`, puis `git switch <prenom> && git merge main`.

Si tu bloques plus de 10 minutes ici, demande dans le fil Discord du brief : c'est plus simple que de rester bloqué·e.

## Pièges fréquents

| Piège | Conséquence |
| --- | --- |
| Commit directement sur `main` | Historique sans PR ; demande de l'aide si tu l'as fait par erreur, ne force rien |
| Travail resté sur une branche | N'existe pas pour la correction : seul `main` est corrigé |
| Livrable individuel hors de `rendu/<prenom>/` | Introuvable à la correction |
| Oublier `git merge main` avant d'ouvrir la PR | Conflits évitables, branche en retard |
| Repo privé sans la formatrice invitée en lecture | Rendu inaccessible à la correction |

**Symptôme → cause probable** :

| Symptôme | Cause probable |
| --- | --- |
| `git push` échoue sans clé SSH | Utilise l'adresse `https://github.com/...` du repo à la place de `git@github.com:...` |
| `git push` refusé : permission denied | Tu as cloné le repo d'un autre compte que le tien |
| Ma branche est invisible sur GitHub | Oubli de `git push -u origin <prenom>` |
| « Nothing to compare » à l'ouverture de la PR | Rien n'a été poussé sur ta branche depuis `main` |
| Marqueurs `<<<<<<<` dans un fichier | Conflit : garde ce qu'il faut, supprime les marqueurs, puis `git add <fichier> && git commit && git push` |

## Pour M3-B2 (travail à deux)

Hors M2-B2 : quand deux personnes partagent **un seul repo**, quelques règles s'ajoutent.

- **Invitation** : une personne crée le repo depuis le template, invite l'autre (Settings, Collaborators) ; l'autre accepte l'invitation reçue par mail avant de cloner.
- **Fichiers communs** : une seule personne modifie un fichier à la fois (un notebook édité à deux produit des conflits de merge). Convenez-vous de qui tient quoi.
- **Relecture** : l'autre relit la PR avant de la merger.
- **`Co-authored-by:`** (facultatif) : ligne en fin de message de commit, après une ligne vide, qui signale un travail fait à deux.

```sh
git commit -m "feat(audit): compute DI on sex and race

Co-authored-by: Bob Martin <bob@example.org>"
```

Pièges propres au travail à deux : `permission denied` (invitation non acceptée), co-auteur non affiché (ligne vide manquante ou e-mail différent de celui du profil GitHub).

## Pour aller plus loin

- **GitHub Docs — Pull requests** : <https://docs.github.com/fr/pull-requests>
- **GitHub Docs — Co-authored commits** (pour le travail à deux) : <https://docs.github.com/fr/pull-requests/committing-changes-to-your-project/creating-and-editing-commits/creating-a-commit-with-multiple-authors>

## Vérification (checklist)

- [ ] Mon repo est créé depuis le template avec le bon nom (`M2-B2-athena-<prenom>`)
- [ ] J'ai ma branche `<prenom>` et mon dossier `rendu/<prenom>/`
- [ ] J'ai mergé au moins une PR dans `main` (l'essai de l'exercice guidé suffit)
- [ ] Je sais que seul `main` est corrigé
