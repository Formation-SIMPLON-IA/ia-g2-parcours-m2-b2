# data/

Les deux CSV de départ sont reçus par Discord, dans le fil du brief. Dépose-les ici, dans `data/`, avec ces noms exacts :

- `adult_income_with_comments.csv`
- `audit_sample.csv`

Ils ne sont jamais commités (`.gitignore`). Dans une équipe de deux, chacun les dépose sur sa machine.

Vérification (depuis la racine du repo) :

```sh
python -c "import pandas as pd; [print(f, pd.read_csv(f'data/{f}').shape) for f in ['adult_income_with_comments.csv','audit_sample.csv']]"
```

Attendu : `adult_income_with_comments.csv (32561, 16)` et `audit_sample.csv (200, 16)`.
