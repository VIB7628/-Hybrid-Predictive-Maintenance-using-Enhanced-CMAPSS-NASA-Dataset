# Hybrid Predictive Maintenance with NASA C-MAPSS

Can a classifier recognize patterns of engine wear from sensor readings? This team project groups simulated turbofan operating cycles into five stages, compares classifiers against those stage labels and explores how a maintenance alert might work.

**Project status** — The [original notebook](Proj_Final%20%281%29.ipynb) contains saved experiment outputs. The labels come from clustering. Classification scores measure agreement with those labels, and do not establish how accurately the model predicts remaining useful life (RUL).

## Workflow

```mermaid
flowchart TD
    A[FD001 + FD003] --> C[Rolling sensor features]
    B[FD002 + FD004] --> C
    C --> D[Split by engine and scale]
    D --> E[PCA and MiniBatch K-Means]
    E --> F[Five inferred stages]
    F --> G[Stage classification]
    F --> H[Exploratory regression]
```

| Notebook section | What to look for |
| --- | --- |
| Feature engineering | Five-cycle rolling means, standard deviations and changes between cycles |
| Phase 1 | Cluster assignments and two-dimensional projections using t-SNE or UMAP |
| Phase 2 | Random forest, logistic regression, SVM and XGBoost comparisons on the first subset group, with class-level metrics and confusion matrices |
| Phase 3 | Random forest regression, ridge regression and SVR on a stage-transition proxy |
| Phase 4 | Example alert calculations and a simulated risk plot |

## Prepare the data

Obtain the NASA C-MAPSS turbofan degradation dataset and extract the eight files into `data/` at the repository root. Use `train_FD001.txt` through `train_FD004.txt` and the corresponding `test_FD001.txt` through `test_FD004.txt`. The dataset is external.

Use Python 3.11 in a fresh environment. Run these commands from the repository root.

```bash
python -m pip install -r requirements.txt
python validate_dataset.py data --prepare prepared
python -m jupyterlab
```

The [input checker](validate_dataset.py) checks numeric values, positive engine IDs and consecutive cycles beginning at one. It accepts 26 columns (engine, cycle, three operating settings and 21 sensors) or the notebook's 23-column layout. The optional preparation step writes a **new directory** with the settings removed and engine IDs offset across subsets so rolling windows do not mix different engines. Original files remain unchanged.

Open the notebook in JupyterLab. Run `%cd prepared` in a new first cell, skip the two inline package installation commands and execute the imports and remaining cells in order. To validate only, use `python validate_dataset.py data`.

## Interpreting the results

- The original regression target records a row position when the next stage increases and zero otherwise. For a true RUL experiment, derive training targets from each engine's final cycle and evaluate against the official held-out RUL labels.
- The final alert uses example inputs and the plotted scores are random. Neither provides a calibrated probability of failure.
- The input checker was exercised on synthetic files. Training has not been repeated with the prepared data, so the original notebook outputs may differ on rerun.

## Team contributions

The team shared preprocessing, feature engineering, model training, visualization, interpretation and reporting. The [original project notes](README%281%29%5B1%5D.md) are retained for background.
