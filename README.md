# How often could bulk RNA variability be evaluated?

Only 8 of 96 gene comparisons had a usable reference label. Agreement on those eight leaves general accuracy unknown.

[Interactive article](https://synthoryai.github.io/bulk-rna-variability/) · [Methods and decisions](METHODS.md) · [Full verification runs](https://github.com/synthoryai/bulk-rna-variability/actions/workflows/verify.yml) · [CSV](docs/estimates.csv) · [JSON](docs/evidence.json)

## Study

New panels reused the donor cohorts. We nominated 48 genes from 6,844 eligible in marrow and 48 from 8,233 in blood. We compared predictions with labels inferred from cell fractions and cell-specific RNA.

The new panels reused donor cohorts. Only one of 48 marrow and seven of 48 Sound Life blood genes resolved. Both the variability rule and Synthory matched all eight. Marrow lacked a resolved composition example. Blood had just two. Both missed the five-per-class and median correlation requirements.

The labels are based on modeled reconstructions. Error on the other 88 is unknown. Marrow balanced accuracy is undefined. Reporting 100% accuracy across the panels would erase almost all the attempted tests.

## Reproduce

**Intermediate benchmark reproduction** · 96 gene comparisons · two donor panels

The public check redraws the same panels, assigns labels from stored measurements and rescores predictions. It does not rebuild donor-level reconstruction models, access raw cells or regenerate model responses.

Inputs include eligible gene lists, reconstruction statistics and frozen predictions. [Manifest](inputs.json) · [Reference answers](expected.json) · [Study implementation](study.py)

Use 64-bit CPython 3.13.5. The example below uses Windows PowerShell.

```powershell
git clone https://github.com/synthoryai/bulk-rna-variability.git
cd bulk-rna-variability
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe reproduce.py
```

On Linux or macOS, use the same clone and directory, followed by

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt
.venv/bin/python reproduce.py
```

In an activated 3.13 environment the full command is `python reproduce.py`. The analysis uses only the versioned inputs in this repository. It can run offline after cloning. Allow up to 2 GB of working disk space and 4 GB of available RAM as planning estimates. The local scoring step typically takes seconds. No token or model API is required.

The command checks the inputs and calculates new results before reading out agreement. It compares keys, order, counts, categories and decisions exactly and uses absolute tolerance 1e-12 and relative tolerance 0 for floating-point estimates. It exits with a failure on drift. Field counts include metadata. They do not measure confidence in a biological conclusion.

Open `work/report/index.html` for your calculation and its CSV, JSON and verification receipt. Prior successful outputs are moved out of the current report on rerun. The bundled inputs are checked on each run. To run from empty storage use a new clone. The [published figure](https://synthoryai.github.io/bulk-rna-variability/) reads only the reviewed reference data at build time.

## Test and inspect

Run `python -m unittest -v` for offline regression tests and `python build_page.py` to rebuild the published page. Check `git diff --exit-code -- docs`. GitHub Actions performs the full calculation on a fresh runner and stores only aggregate outputs. Open a successful run to download its reproduction artifact and see the exact source revision.

## Interpretation

The scorer assigned weak agreement as the first recorded reason in 41 marrow and 31 blood cases. Another three had missing atlas background and also fell below the correlation threshold in the fallback. Median correlations were 0.240 and 0.233 against a 0.40 requirement.

Assess reconstruction quality and class coverage before ranking methods. Use fresh donors, both classes and adequate precision.

Synthory conducted a secondary analysis with internal AI review. The numerical check does not validate the upstream research process or establish a clinical decision rule. Original investigators and data providers retain credit for the studies linked below. Follow each provider’s terms for access and reuse.

- [GSE136324 · Marrow biopsies · gene expression](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE136324)
- [GSE136337 · Matched marrow study · sorted cells and expression data](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE136337)
- [Sound Life · circulating immune-cell populations and RNA measurements](https://doi.org/10.1038/s41586-025-09686-5)
- [Primary marrow methods](https://doi.org/10.1371/journal.pmed.1003323)
- [Sound Life dataset](https://doi.org/10.57785/bn17-3h16)
