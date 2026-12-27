# Project guide: efron.inference

`efron.inference` is a learnr2 tutorial package with one tutorial per
chapter of *Computer Age Statistical Inference: Algorithms, Evidence,
and Data Science* (1st edition, 2016; Student Edition, 2021) by Bradley
Efron and Trevor Hastie, covering frequentist, Bayesian, and Fisherian
foundations and exponential families (Part I), empirical Bayes,
James-Stein shrinkage and ridge regression, generalized linear models
and trees, survival analysis and the EM algorithm, the jackknife and
bootstrap, bootstrap confidence intervals, cross-validation and
covariance penalties, objective Bayes and MCMC, and postwar inferential
synthesis (Part II), and false-discovery rates, the lasso and
least-angle regression, random forests and gradient boosting, neural
networks and autoencoders, support-vector machines and kernels,
post-selection inference, empirical Bayes deconvolution strategies, and
the statistics-and-data-science epilogue (Part III).

## Read first: making-tutorials

The rules for every tutorial live in
**[learnr2-tutorials/making-tutorials](https://github.com/learnr2-tutorials/making-tutorials)**
(locally:
[`../making-tutorials/`](https://learnr2-tutorials.github.io/making-tutorials/)):
its
[guide](https://github.com/learnr2-tutorials/making-tutorials/blob/main/guide.md)
and [style
rules](https://github.com/learnr2-tutorials/making-tutorials/blob/main/style.md).
Read them first. They are the default wherever this file is silent.

## The source

**[*Computer Age Statistical Inference: Algorithms, Evidence, and Data
Science*](https://hastie.su.domains/CASI/)** (1st edition, 2016; Student
Edition with exercises, 2021; Cambridge University Press) by Bradley
Efron and Trevor Hastie, with companion datasets at
`https://hastie.su.domains/CASI_files/data.html` and in CRAN
**[CASIdata](https://friendly.github.io/CASIdata/)**.

**License: Personal use only (“This copy is made available for personal
use only and must not be adapted, sold or re-distributed.” Copyright
2016 Bradley Efron and Trevor Hastie; Cambridge University Press).**

**The guide’s *restate* rules apply** (§7, *The source’s license*).
Restate every chapter’s points in our own words and write original R
code and graphics rather than copying prose, code, or figures from the
book. There is no license acknowledgment sentence in Summary: the
Introduction’s first sentence names the chapter and links
`<https://hastie.su.domains/CASI/>`, and the Summary repeats that link
in the past tense. Every tutorial is checked against the chapter’s
extracted PDF text with
`python3 tools/overlap.py <tutorial.qmd> <chapter.txt>`, which must
report `0 copied run(s) of 8+ words`.

Each chapter’s tutorial:

| \# | Directory | Chapter | Book pages | PDF pages |
|----|----|----|----|----|
| 1 | `algorithms-and-inference` | Chapter 1: Algorithms and Inference | 3-11 | 21-29 |
| 2 | `frequentist-inference` | Chapter 2: Frequentist Inference | 12-21 | 30-39 |
| 3 | `bayesian-inference` | Chapter 3: Bayesian Inference | 22-37 | 40-55 |
| 4 | `fisherian-inference` | Chapter 4: Fisherian Inference and Maximum Likelihood Estimation | 38-52 | 56-70 |
| 5 | `parametric-models` | Chapter 5: Parametric Models and Exponential Families | 53-72 | 71-90 |
| 6 | `empirical-bayes` | Chapter 6: Empirical Bayes | 75-90 | 93-108 |
| 7 | `james-stein-and-ridge` | Chapter 7: James-Stein Estimation and Ridge Regression | 91-107 | 109-125 |
| 8 | `glms-and-trees` | Chapter 8: Generalized Linear Models and Regression Trees | 108-130 | 126-148 |
| 9 | `survival-analysis-and-em` | Chapter 9: Survival Analysis and the EM Algorithm | 131-154 | 149-172 |
| 10 | `jackknife-and-bootstrap` | Chapter 10: The Jackknife and the Bootstrap | 155-180 | 173-198 |
| 11 | `bootstrap-intervals` | Chapter 11: Bootstrap Confidence Intervals | 181-207 | 199-225 |
| 12 | `cross-validation-and-cp` | Chapter 12: Cross-Validation and Cp Estimates of Prediction Error | 208-232 | 226-250 |
| 13 | `objective-bayes-and-mcmc` | Chapter 13: Objective Bayes Inference and Markov Chain Monte Carlo | 233-263 | 251-281 |
| 14 | `postwar-inference` | Chapter 14: Statistical Inference and Methodology in the Postwar Era | 264-268 | 282-286 |
| 15 | `large-scale-testing` | Chapter 15: Large-Scale Hypothesis Testing and False-Discovery Rates | 271-297 | 289-315 |
| 16 | `sparse-modeling-and-lasso` | Chapter 16: Sparse Modeling and the Lasso | 298-323 | 316-341 |
| 17 | `random-forests-and-boosting` | Chapter 17: Random Forests and Boosting | 324-350 | 342-368 |
| 18 | `neural-networks` | Chapter 18: Neural Networks and Deep Learning | 351-374 | 369-392 |
| 19 | `svms-and-kernels` | Chapter 19: Support-Vector Machines and Kernel Methods | 375-393 | 393-411 |
| 20 | `post-selection-inference` | Chapter 20: Inference After Model Selection | 394-420 | 412-438 |
| 21 | `empirical-bayes-strategies` | Chapter 21: Empirical Bayes Estimation Strategies | 421-452 | 439-470 |

Chapter 21 (`empirical-bayes-strategies`) also incorporates the book’s
unnumbered Epilogue (pp. 446-452), pairing *g*-modeling and *f*-modeling
empirical Bayes deconvolution with Fisher and Eddington’s efficiency
debate and the modern synthesis of algorithmic data science and
statistical inference.

## What this package sets

- **Package name:** `efron.inference` takes lead author Bradley Efron’s
  surname and `inference` from *Computer Age Statistical Inference*.
- **Reference tutorial:**
  `inst/tutorials/algorithms-and-inference/algorithms-and-inference.qmd`.
- **Data and computation:** Use CRAN **CASIdata** (`als`, `baseball`,
  `bivnorm`, `butterfly`, `cellinfusion`, `cholesterol`, `diabetes`,
  `doseresponse`, `DTI`, `galaxy`, `haplotype`, `insurance`,
  `leukemia_small`, `ncog`, `nodes`, `pediatric`, `police`,
  `student_score`, `supernova`, `vasoconstriction`, loaded with
  `data(..., package = "CASIdata")` since **CASIdata** does not set
  `LazyData: true`), Efron’s CRAN packages (**bcaboot**,
  **deconvolveR**, **locfdr**, **lars**), and **dslabs** (`mnist_27`,
  `mnist_127` for MNIST digit classification in Chapter 18), alongside
  nine compact CSVs built from the official CASI data archive and
  chapter tables (`kidney.csv`, `leukemia_gene136.csv`, and
  `leukemia_tstats.csv` in `algorithms-and-inference`; `gfr.csv` in
  `frequentist-inference`; `prostz.csv` with all `6,033` prostate genes
  in `bayesian-inference`, restoring row 1 omitted in
  [`CASIdata::prostz`](https://friendly.github.io/CASIdata/reference/prostz.html);
  `ulcer.csv` in `fisherian-inference`; `auto_claims.csv` in
  `empirical-bayes`; `spam.csv` in `glms-and-trees`; and
  `postwar_methods.csv` in `postwar-inference`). Each CSV ships once in
  the first tutorial that uses it, documented in `data/README.txt`, and
  later tutorials copy it at render via
  `system.file(..., package = "efron.inference")`. Keep bootstrap and
  permutation resamples around `200` to `500` and ensemble fits compact
  so every tutorial renders in under 15 seconds with no `cache: true`.
- **Voice questions:** Every tutorial instructs students in the
  Introduction to open the tutorial in Chrome or Edge and includes 4 to
  5 spoken reflection questions
  (`allow_audio = TRUE, allow_text = FALSE, max_seconds = 45`)
  describing newly created graphics, summary tables, and recent
  knowledge drops.
- **Help-page exercises:** Each of the first two tutorials (Chapters 1
  and 2) has exactly one help-page exercise (`?<function>`); Chapters 3
  to 21 have none.

## Departures from the guide

None.
