# Contributing to the Data Analytics Project

The repository contains an exploratory restaurant-data notebook. Contributions should improve the clarity and reproducibility of the analysis without turning descriptive patterns into unsupported claims.

## Reproduce before editing

1. Use a supported Python environment and install the notebook dependencies.
2. Review the notebook's data-loading cell and confirm the dataset source, license, snapshot, and expected path.
3. Restart the kernel and run every cell in order.
4. Regenerate plots and numerical summaries after changing cleaning or filtering logic.
5. Record any missing columns, parse assumptions, and rows excluded from the analysis.

The source dataset is not assumed to be bundled with the notebook. Do not commit an unlicensed or private copy merely to make a local path work.

## Analysis standards

- Explain missing-value, duplicate, and outlier handling.
- Label chart axes, units, sample sizes, and denominators.
- Separate observed associations from causal interpretations.
- Avoid broad claims about restaurant quality or customer behavior from a limited sample.
- Keep analysis code readable and prefer named intermediate data frames over opaque one-liners.

## Pull requests

Use a focused branch and descriptive commit message, for example `docs(analysis): clarify rating sample size` or `fix(notebook): make category cleanup deterministic`. Use the repository PR template and report the exact Python environment, dataset snapshot, notebook execution result, and known limitations. Do not claim a complete reproduction when the source data was unavailable.