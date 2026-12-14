# Tumor-educated platelet RNA sequencing for cancer detection

ECBM E4060 final project, Columbia University.
Daniel Nahum and Maniell Workman.

## What this project does

1. Reproduces the support vector machine (SVM) classifier of Best et al. (2015) on GSE68086.
2. Tests how few genes are needed (a 20-gene panel).
3. Checks that the signal is not a processing-batch effect.
4. Tests the panel on three independent cohorts (GSE207586, GSE89843, GSE183635).
5. Tests which parts of the signal generalize across all four cohorts (leave-one-cohort-out, with samples shared between cohorts removed from training).

## Files

- `dan2152_mw3938_ECBM_E4060_Project_Submission.ipynb` is the full analysis notebook, with all outputs.
- `make_figures.py` draws report Figures 1 and 3 to 6 from the numbers the notebook prints. Figure 2 is drawn in the notebook.

## How to run

1. Open the notebook in Google Colab.
2. Download the data listed below into a Google Drive folder called `Project E4060`.
3. Run the cells in order. The notebook downloads the independent cohorts itself.

## Data

All data are public in GEO. They are not stored in this repository.

- GSE68086: `GSE68086_TEP_data_matrix.txt.gz` and `GSE68086_series_matrix.txt.gz`
- GSE207586, GSE89843 and GSE183635: NCBI raw count matrices (GRCh38.p13) and series matrix files
- `Human.GRCh38.p13.annot.tsv.gz`: NCBI gene annotation

## Main results

- Pan-cancer vs healthy, leave-one-out AUC 0.964 on GSE68086.
- A 20-gene panel keeps AUC 0.924.
- The panel trained on GSE68086 is at chance on the three new cohorts (AUC 0.52 to 0.54).
- Twenty genes chosen on three cohorts reach AUC 0.822 to 0.886 on the fourth, after removing samples shared between cohorts.

## Requirements

Python 3 with numpy, pandas, scipy, scikit-learn, matplotlib, seaborn and scanpy.
