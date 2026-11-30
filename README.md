# ECON 50803 — Environnement macroéconomique

Matériel du MBA de HEC Montréal. [Accéder aux documents du cours](https://jfbrou.github.io/ECON50803/).

| Séance | Diapositives | Exercices |
| --- | --- | --- |
| 1 | [Langage et concepts macroéconomiques](slides/s1/s1.pdf) | [Questions](exercices/exercices_s1.pdf) · [Solutions](exercices/exercices_s1_solutions.pdf) |
| 2 | [Croissance de long terme](slides/s2/s2.pdf) | [Questions](exercices/exercices_s2.pdf) · [Solutions](exercices/exercices_s2_solutions.pdf) |
| 3 | [Marchés du travail et du capital](slides/s3/s3.pdf) | [Questions](exercices/exercices_s3.pdf) · [Solutions](exercices/exercices_s3_solutions.pdf) |
| 4 | [Cycles économiques](slides/s4/s4.pdf) | [Questions](exercices/exercices_s4.pdf) · [Solutions](exercices/exercices_s4_solutions.pdf) |
| 5 | [Politique monétaire et budgétaire](slides/s5/s5.pdf) | [Questions](exercices/exercices_s5.pdf) · [Solutions](exercices/exercices_s5_solutions.pdf) |
| 6 | [Commerce international et économie ouverte](slides/s6/s6.pdf) | — |

Le bilan des cinq premiers thèmes abrège le titre de S1 en « Mesurer l’économie ». Les exercices sur l’épargne, l’investissement et le compte courant accompagnent S3. Le [projet de session](project/projet_session_A2026.pdf) et les lectures dans `articles/` complètent les diapositives. Les formations de l’École des dirigeants et de l’EMBA ont leurs propres supports dans `slides/ess_mba/` et `emba/`.

## Noms et notation

- Écrire **ECON 50803** sur les documents, **Séance 3** pour une rencontre et **Automne 2026** ou **Hiver 2026** pour une session universitaire. La couverture des exercices et le site reprennent le titre exact de la séance.
- Écrire les noms de dossiers en minuscules. Utiliser `a2026/` ou `h2026/` pour les dossiers de session et `A2026` ou `H2026` dans les noms de fichiers, comme dans `evaluations/a2026/final/final_A2026.pdf` et `evaluations/h2026/quiz/quiz_H2026_solutions.pdf`.
- La source et le PDF étudiant partagent le même nom de base. Le suffixe `_solutions` désigne le corrigé. Nommer les nouvelles figures en minuscules avec des traits de soulignement. Préciser la mesure, le territoire ou la période lorsque cela permet de les distinguer.
- Employer **DA** et **OA** pour la demande et l’offre agrégées, **NX** pour les exportations nettes et **CA** pour le compte courant. Employer une virgule décimale et une espace fine avant le symbole de pourcentage. Préciser les variations en points de pourcentage ou en points de base selon la mesure. Les citations, titres de publications et identifiants de séries conservent leur graphie originale.

## Compilation et publication

Depuis la racine, compiler les six séances avec les styles fournis dans `latex-common/`. La commande suivante place les fichiers de travail dans `build/`.

```sh
for n in 1 2 3 4 5 6; do
    (cd "slides/s$n" && latexmk -pdf -halt-on-error -outdir=../../build/slides "s$n.tex") || exit 1
done
```

Depuis `exercices/`, compiler le sujet et le corrigé dans deux fichiers distincts. Remplacer le numéro pour les autres séances.

```sh
latexmk -pdf -halt-on-error -outdir=../build/exercices exercices_s3.tex
latexmk -pdf -halt-on-error -outdir=../build/exercices -jobname=exercices_s3_solutions \
    '-usepretex=\def\showanswers{1}' exercices_s3.tex
```

Après vérification, reporter les PDF des séances et des exercices dans leurs dossiers respectifs. Dans une copie de travail propre, `python3 .github/pages/build.py` assemble le site dans `_site/`. La publication utilise les six jeux de diapositives fraîchement compilés dans `build/slides/`, les dix PDF d’exercices versionnés, les lectures et le projet. L’adresse historique `project/projet_session.pdf` reste disponible aux côtés du fichier de l’automne 2026.

Les scripts de figures utilisent le dépôt voisin `plot-common`. Les jeux de données partagés avec le cours de premier cycle sont lus dans `../ECON20852/Data/` ou au chemin indiqué par la variable `ECON20852_DATA`. Les cinq graphiques complémentaires de l’EMBA sont produits dans `build/emba/`. Un PDF vectoriel suffit pour un graphique produit par le cours. Conserver une image matricielle lorsqu’elle sert de source ou à un support identifié. Les évaluations, les documents de référence privés, les liens locaux vers Dropbox et les fiches en attente de diffusion restent hors du site.
