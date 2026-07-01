# Papers

Paper drafts, sources, and figures for publications planned in
`ObsidianVault/CashewRobotLab/10-Publications/Publication Plans.md`.

## Suggested Layout

```
Papers/
└── <paper-short-name>/
    ├── src/        # LaTeX/Markdown source
    ├── figures/    # Figures and plots
    └── submission/ # Camera-ready / submission packages
```

## Conventions

- One folder per paper, matching its `Publication Notes Template` note in the vault.
- Keep figures generated from experiment data reproducible — reference the source `Experiments/` folder and script used to generate each figure.
- Use `Scripts/create_paper.sh <name>` to scaffold a new paper folder + vault note together.
