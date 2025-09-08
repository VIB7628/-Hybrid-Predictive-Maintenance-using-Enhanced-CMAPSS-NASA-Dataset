[README(1)[1].md](https://github.com/user-attachments/files/22213757/README.1.1.md)
# CMAPSS Degradation Stage Prediction

This project addresses the problem of predictive maintenance by identifying degradation stages in jet engines using the CMAPSS dataset. The work is divided into four distinct phases including clustering, feature extraction, survival modeling, and classification.

## 📁 Dataset
We use the CMAPSS dataset, which consists of multivariate time-series sensor data from simulated jet engines. It includes four subsets (FD001, FD002, FD003, FD004), each with different operating conditions and failure modes.

## 🧰 Tools & Libraries
- Python (NumPy, pandas)
- scikit-learn
- XGBoost
- scikit-survival
- UMAP, t-SNE
- Matplotlib, Seaborn

## 🔄 Project Phases

### Phase 1: Clustering for Degradation Stages
- Feature extraction from sensor data (e.g., rolling means, standard deviations).
- PCA for dimensionality reduction.
- MiniBatchKMeans for unsupervised clustering.
- Visualized clusters using UMAP and t-SNE to validate degradation stage separation.

### Phase 2: Cycle Life Grouping
- RUL-based cycle binning using thresholds.
- Histograms and visualizations to understand engine life distribution across clusters.
- Helped define risk levels by cycle progression.

### Phase 3: Survival Modeling
- Applied survival analysis using `scikit-survival`.
- Trained survival models (e.g., CoxPH) for each degradation stage cluster.
- Calculated survival curves to estimate failure risk over time.

### Phase 4: Classification of Degradation Stages
- Framed degradation stage prediction as a supervised classification task.
- Used XGBoost classifier on the clustered labels.
- Achieved high accuracy in classifying the current stage of engine degradation.

## Team Contributions

This project was a collaborative effort. All team members contributed equally across all phases of the work, including:

- Data preprocessing and feature engineering
- Algorithm implementation and model training
- Visualization and interpretation of results
- Documentation and report writing
