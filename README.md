# Noël à table

Deux cartes Hugo indépendantes. Les textes et coordonnées se modifient dans `content/` et le montant commun dans `hugo.toml`. Conserver les noms de fichiers, le compte et le dépôt pour que les QR imprimés restent valides.

## Développement

Hugo 0.145.0 et Python 3.11 ou supérieur.

```sh
hugo server
# Pour reproduire la validation de GitHub Actions
hugo --minify --panicOnWarning --cleanDestinationDir
python3 scripts/verifier.py
```

Chaque pull request est vérifiée. Après validation de chaque mise à jour de `main`, GitHub Actions publie uniquement `public/` sur GitHub Pages.

## Personnalisation

Ajouter au chemin de la carte un fragment formé de deux prénoms encodés séparément avec `encodeURIComponent` et séparés par un caractère `&`. Le navigateur affiche les prénoms localement. Sans fragment, le message reste générique. Garder les liens personnalisés, PDF et QR hors du dépôt.

Les pages sont publiques. La directive noindex et l’absence de liste de cartes limitent leur découverte sans fournir de contrôle d’accès.

Les scènes d’hiver sont des illustrations originales imaginées pour les cartes. Les polices Cormorant Garamond, Great Vibes et DM Sans sont hébergées localement avec leurs licences dans `static/fonts/`.
