# HIV-Prevalence-Modeling-for-Mbita-Subcounty

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25817629.svg)](https://doi.org/10.5281/zenodo.25817629)

**Scope and limitation:** This is an illustrative machine-learning study using synthetic data. Its model results and feature associations are not validated epidemiological estimates for Mbita Sub-County and should not be used to direct actual interventions without independent validation against suitable real-world data.

**Project Background**

Mbita Sub-County, Homa Bay County, Kenya, has one of the highest HIV prevalence rates in the country. Public health authorities face challenges due to sparse sub-county data. This project applied machine learning to predict HIV prevalence (%) using socio-demographic, behavioral, health-service, and environmental features, supporting data-driven planning for HIV prevention.

**Research Problem**

Develop a predictive model for HIV prevalence using features such as population density, education levels, poverty rate, male circumcision rate, condom use, HIV testing coverage, and health facility density. The aim was to identify key determinants of HIV prevalence and provide actionable insights for targeted interventions.


**Tools & Technologies**

Python: pandas, NumPy, scikit-learn, Matplotlib, Seaborn, joblib


Machine Learning Models: Random Forest regression with hyperparameter tuning


Data Visualization: Scatter plots, correlation matrices, bar charts for feature importance


**Methodology**

Data Preparation: Generated a synthetic dataset reflecting plausible sub-county feature distributions; handled missing values, normalized features, and split into training/testing sets.


Exploratory Data Analysis: Examined distributions and correlations; identified relationships between features and HIV prevalence.


Model Training & Evaluation: Built and tuned Random Forest model; evaluated using MAE, RMSE, and R² metrics.


Feature Importance Analysis: Identified key predictors of HIV prevalence, including male circumcision, poverty rate, and female education levels.


**Key Findings and Limitations**

The synthetic experiment illustrates how a Random Forest can learn relationships between simulated inputs and outputs. These relationships depend on synthetic data assumptions and are not observed associations, causal effects or estimates for Mbita. Real-world epidemiological validation is needed before making recommendations or allocating resources.

**Conclusion**

This synthetic-data experiment demonstrates a machine-learning workflow for exploring sub-county HIV prevalence modeling. Real-world epidemiological data, independent validation, and appropriate public-health oversight are required before applying the results to prevention or resource-allocation decisions.

## LinkedIn portfolio

**Project title:** HIV Prevalence Modeling — Mbita Sub-County, Kenya

Listed in the Projects section of [John Onyango Agumba’s LinkedIn profile](https://www.linkedin.com/in/john-agumba-jakobura/).


## Research collaboration and reuse

- [Research profile and related projects](https://github.com/Jakobura) · [ORCID](https://orcid.org/0000-0003-1990-9137)
- [Contributing and research collaboration](CONTRIBUTING.md)
- [Data access, provenance and limitations](DATA.md)
- [Machine-readable citation](CITATION.cff)


## Reproducibility and examples

See [reproducible examples and verification guidance](examples/README.md). These demonstrate the documented workflow and do not establish independent scientific validation.


## Research pre-release and collaboration

- Versioned source archive: [v0.1.0-alpha.1](https://github.com/Jakobura/HIV-Prevalence-Modeling-for-Mbita-Subcounty/releases/tag/v0.1.0-alpha.1).
- Independent reproducibility and collaboration: [open research issue](https://github.com/Jakobura/HIV-Prevalence-Modeling-for-Mbita-Subcounty/issues/1).

This is a research pre-release, not a production-ready or independently validated release. Existing licensing terms remain unchanged.

## Archived software citation

The exact GitHub release [v0.1.0-alpha.1](https://github.com/Jakobura/HIV-Prevalence-Modeling-for-Mbita-Subcounty/releases/tag/v0.1.0-alpha.1) is archived on Zenodo: **[10.5281/zenodo.25817629](https://doi.org/10.5281/zenodo.25817629)**. Cite this DOI when using that specific software archive.
