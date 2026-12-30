# Can variability distinguish composition from within-lineage change?

## Scope

This is a downstream reproduction of the held-out gene comparison in two assay settings. The source studies are the [whole marrow](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE136324) and [sorted-cell](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE136337) series and the [Sound Life blood cohort](https://doi.org/10.1038/s41586-025-09686-5). The secondary analysis used 89 development and 88 validation donors for marrow, 29 and 29 for blood. These donors had appeared in earlier analyses on different genes. This study evaluates new genes with reused donors.

## Starting inputs

The two input files include the eligible gene symbols, a development interquartile range (IQR) per selected gene, two stored reconstruction correlations and driver categories, an indicator of background availability and frozen literature-assisted and plain model predictions. They contain aggregate gene summaries. The original eligibility screen excluded previously classified or control genes. It required adequate detection in both marrow assays or in whole blood and at least one measured blood group. The verifier starts after the eligibility and donor-level reconstruction stages. It does not reconstruct the underlying assays, recompute the correlations from donor observations, query literature or run a model.

## Analysis

1. Sort eligible genes lexicographically by the SHA-256 digest of the UTF-8 string `Study27|select|<tissue>|<gene>` with tissue marrow or blood. Take 48 without replacement. Confirm exact agreement with the input panel.
2. Order the selected genes by the development bulk RNA IQR rounded to three decimals, breaking ties by case ID. Assign the lower 24 to composition (C) and the upper 24 to within-lineage change (W). Score this rule, two frozen forecasts and the constant W forecast.
3. The reference is a model of variation in reconstructed bulk RNA. The original reconstructions decomposed differences into composition and within-lineage contributions using two weighting or background assumptions. Under each assumption, the dominant contribution’s root mean square across donor pairs had to exceed 10⁻¹² and be at least 1.5 times the other contribution’s root mean square. Marrow compared an atlas-derived background with zero. Blood compared monocyte weights of 1 and 0.5. A missing atlas background takes precedence over weak agreement. Require both measured-versus-reconstructed Spearman correlations to reach 0.35, agreement of the two calls and a resolved class. Keep U for unresolved genes. Count all correlations below the threshold separately from first failure.
4. In each panel require five or more resolved genes in **each** class and median primary correlation of at least 0.40 before comparing methods. Keep the denominator at 48. Conditional hits are descriptive when the gate fails. Balanced accuracy is undefined in a one-class panel.

The marrow assay and sorted aspirate can sample different compartments. The blood reconstruction omitted granulocyte RNA. These are plausible sources of poor correspondence. They do not establish why any particular label failed. A larger eligible donor sample with direct validation of the inferred labels is needed before treating the comparison as a test of model quality.

The decisions were fixed internally. Public preregistration is not claimed. See the [input manifest](inputs.json) and [field-level estimates](docs/estimates.csv).

The public computation is limited to selection from the eligible pool, reference coverage, classification gates and conditional hits. It omits the original 2,000-draw donor bootstrap, expression-stratum analyses and balanced-accuracy inference. See [marrow study methods](https://doi.org/10.1371/journal.pmed.1003323) and the [Sound Life dataset](https://doi.org/10.57785/bn17-3h16).
