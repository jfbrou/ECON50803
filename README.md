# ECON 50803 — Next-semester revisions

This working copy is for the revised course, beginning with Session 2.
It was created from official commit `8134f9c` on branch `next-semester`.

| Version | Branch | Local folder |
| --- | --- | --- |
| Official, current semester | `main` | `../ECON50803` |
| Draft, next semester | `next-semester` | this folder |

## Course materials

| Séance | Diapositives | Exercices |
| --- | --- | --- |
| 1 | [Langage et concepts macroéconomiques](slides/s1/s1.pdf) | [Questions](exercices/exercices_s1.pdf) · [Solutions](exercices/exercices_s1_solutions.pdf) |
| 2 | [Croissance de long terme](slides/s2/s2.pdf) | [Questions](exercices/exercices_s2.pdf) · [Solutions](exercices/exercices_s2_solutions.pdf) |
| 3 | [Marchés du travail et du capital](slides/s3/s3.pdf) | [Questions](exercices/exercices_s3.pdf) · [Solutions](exercices/exercices_s3_solutions.pdf) |
| 4 | [Cycles économiques](slides/s4/s4.pdf) | [Questions](exercices/exercices_s4.pdf) · [Solutions](exercices/exercices_s4_solutions.pdf) |
| 5 | [Politique monétaire et budgétaire](slides/s5/s5.pdf) | [Questions](exercices/exercices_s5.pdf) · [Solutions](exercices/exercices_s5_solutions.pdf) |
| 6 | [Commerce international et économie ouverte](slides/s6/s6.pdf) | — |

The semester codes use four digits for the year. For example, H2026 means winter 2026 and A2026 means autumn 2026. The [autumn 2026 project](project/projet_session_A2026.pdf) uses its original assignment dates.

## Edit and build Session 2

Edit `slides/s2/s2.tex`. Its figures, source, and PDF are independent copies.
Build from the session directory:

```sh
cd slides/s2
latexmk -pdf -interaction=nonstopmode -halt-on-error s2.tex
```

Open `slides/s2/s2.pdf` in this working copy to review the draft. Session 2's
LaTeX configuration uses the versioned styles under this copy's `latex-common`.
The existing plotting script writes to this copy's `slides/figures`.

## Session 3 follow-up

The only remaining Session 3 revision is to revamp the current-account section.

## Publication

The student website remains https://jfbrou.github.io/ECON50803/ and its Session 2
link remains https://jfbrou.github.io/ECON50803/s2.pdf. Draft commits must stay on
`next-semester`. This branch's publishing workflow allows both building for
publication and deployment only from `main`, including manual runs. Workflow
concurrency is separated by branch, so a manual draft run cannot cancel a live
publication.

When committing this setup, include the workflow guards together with the other
setup changes. To back up draft commits on GitHub, explicitly push
`origin next-semester`; do not push them to `main`. Publication requires a later,
deliberate review and merge into `main`.

## Shared inputs

Existing ignored Dropbox data links are read-only inputs by convention. Store
new or refreshed datasets separately under Dropbox's `ECON50803-next-semester`
folder and expose them through ignored links. Do not regenerate shared source
snapshots in place. Keep edits out of the external `latex-common` and
`plot-common` repositories; draft-specific changes belong in this worktree.

The ignored `.env` is a local copy for figure-generation credentials and must
never be committed. See `AGENTS.md` for the working-copy rules.
