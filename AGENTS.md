# AGENTS.md

Predictive-maintenance ML project (hackathon). Not a git repo; no README, requirements.txt, or CI. Nothing to build, lint, or test.

## Data

- `predictive_maintenance.csv` — raw source: the standard AI4I 2020 predictive-maintenance dataset, 10,000 rows. Columns: `UDI`, `Product ID`, `Type` (L/M/H), `Air temperature [K]`, `Process temperature [K]`, `Rotational speed [rpm]`, `Torque [Nm]`, `Tool wear [min]`, `Target` (binary), `Failure Type`.
- `cleaned_data.xlsx` — cleaned 1,000-row subset of the same schema. Distinct from the raw CSV; use it instead of re-cleaning from scratch.

## Notes

- `ML Code.ipynb` is an empty placeholder (one blank cell). All analysis/modeling work belongs here.
- `Target` is highly imbalanced (~3% failures); `Failure Type` is multiclass with rare classes (`Tool Wear Failure`, `Heat Dissipation Failure`, `Power Failure`, `Overstrain Failure`, `Random Failures`) — account for this in any modeling.
- Runs on Windows (PowerShell); Jupyter/Python environment is not configured in-repo.
