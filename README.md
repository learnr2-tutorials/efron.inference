
<!-- README.md is generated from README.Rmd. Edit ONLY this file if you need to make a change in README.md. But, after you edit it, you run `rmarkdown::render("README.Rmd")` in order to create the new README.md, which is the thing which is actually used. -->

# Computer Age Statistical Inference Tutorials

<!-- badges: start -->

[![R build
status](https://github.com/learnr2-tutorials/efron.inference/workflows/R-CMD-check/badge.svg)](https://github.com/learnr2-tutorials/efron.inference/actions)
<!-- badges: end -->

Package website: <https://learnr2-tutorials.github.io/efron.inference/>

## About this package

**efron.inference** is a collection of tutorials, one per chapter,
accompanying [*Computer Age Statistical Inference: Algorithms, Evidence,
and Data Science*](https://hastie.su.domains/CASI/) (1st edition, 2016;
Student Edition, 2021) by Bradley Efron and Trevor Hastie. Students work
through frequentist, Bayesian, and Fisherian inference, exponential
families, empirical Bayes (**deconvolveR**), James-Stein and ridge
shrinkage (**glmnet**), generalized linear models and regression trees
(**rpart**), survival analysis and the EM algorithm (**survival**), the
jackknife and bootstrap (**boot**, **bcaboot**), cross-validation and
covariance penalties, objective Bayes and MCMC, false-discovery rates
(**locfdr**), the lasso and least-angle regression (**lars**,
**glmnet**), random forests and gradient boosting (**ranger**, **gbm**),
neural networks and autoencoders (**nnet**), support-vector machines and
kernels (**e1071**), post-selection inference, and empirical Bayes
deconvolution on datasets from **CASIdata** and the CASI data archive,
using AI to build an analysis in their own Quarto document. Built with
**[learnr2](https://github.com/PPBDS/learnr2)**.

## Installation

``` r
remotes::install_github("learnr2-tutorials/efron.inference", dependencies = TRUE)
```

## Suggested paths

Adapted from the three-part historical structure described in the
[preface](https://hastie.su.domains/CASI/) of *Computer Age Statistical
Inference*:

- **Classical and computer-age statistical inference:** Tutorials 1
  through 5 on classical frequentist, Bayesian, Fisherian, and
  exponential-family foundations (Part I), followed by Tutorials 6
  through 14 on empirical Bayes, shrinkage, generalized linear models,
  survival analysis, the bootstrap, cross-validation, and MCMC (Part
  II).
- **Large-scale inference and empirical Bayes:** Tutorials 1, 3, 6, and
  7 on parallel estimation and shrinkage, followed by Tutorials 15, 20,
  and 21 on false-discovery rates, post-selection inference, Tweedie’s
  formula, and *g*-modeling deconvolution.
- **Statistical learning and prediction algorithms:** Tutorials 1, 7, 8,
  and 12 on regression, shrinkage, trees, and prediction-error
  assessment, followed by Tutorials 16 through 20 on sparse lasso
  models, random forests, gradient boosting, neural networks,
  support-vector machines, and inference after model selection.
- **Resampling and modern uncertainty quantification:** Tutorials 1, 2,
  and 4 on plug-in, Fisherian, and permutation foundations, followed by
  Tutorials 10, 11, 12, 17, and 20 on the jackknife, nonparametric and
  parametric bootstrap, $BC_a$ intervals, out-of-bag and
  infinitesimal-jackknife forest variance, and bagged post-selection
  estimators.

Note on shared data files: Tutorials 10 and 19 download `kidney.csv`
shipped by Tutorial 1 (`algorithms-and-inference`); Tutorials 4 and 11
download `leukemia_gene136.csv` shipped by Tutorial 1
(`algorithms-and-inference`); Tutorials 4, 5, and 10 download `gfr.csv`
shipped by Tutorial 2 (`frequentist-inference`); Tutorials 15, 20, and
21 download `prostz.csv` shipped by Tutorial 3 (`bayesian-inference`);
and Tutorials 12, 16, and 17 download `spam.csv` shipped by Tutorial 8
(`glms-and-trees`).

## Tutorials

``` r
learnr2::run_tutorial(name = "algorithms-and-inference",
                      package = "efron.inference")
```

- *Algorithms and Inference* (“algorithms-and-inference”). Chapter 1.
- *Frequentist Inference* (“frequentist-inference”). Chapter 2.
- *Bayesian Inference* (“bayesian-inference”). Chapter 3.
- *Fisherian Inference and Maximum Likelihood Estimation*
  (“fisherian-inference”). Chapter 4.
- *Parametric Models and Exponential Families* (“parametric-models”).
  Chapter 5.
- *Empirical Bayes* (“empirical-bayes”). Chapter 6.
- *James-Stein Estimation and Ridge Regression*
  (“james-stein-and-ridge”). Chapter 7.
- *Generalized Linear Models and Regression Trees* (“glms-and-trees”).
  Chapter 8.
- *Survival Analysis and the EM Algorithm* (“survival-analysis-and-em”).
  Chapter 9.
- *The Jackknife and the Bootstrap* (“jackknife-and-bootstrap”). Chapter
  10.
- *Bootstrap Confidence Intervals* (“bootstrap-intervals”). Chapter 11.
- *Cross-Validation and Cp Estimates of Prediction Error*
  (“cross-validation-and-cp”). Chapter 12.
- *Objective Bayes Inference and Markov Chain Monte Carlo*
  (“objective-bayes-and-mcmc”). Chapter 13.
- *Statistical Inference and Methodology in the Postwar Era*
  (“postwar-inference”). Chapter 14.
- *Large-Scale Hypothesis Testing and False-Discovery Rates*
  (“large-scale-testing”). Chapter 15.
- *Sparse Modeling and the Lasso* (“sparse-modeling-and-lasso”). Chapter
  16.
- *Random Forests and Boosting* (“random-forests-and-boosting”). Chapter
  17.
- *Neural Networks and Deep Learning* (“neural-networks”). Chapter 18.
- *Support-Vector Machines and Kernel Methods* (“svms-and-kernels”).
  Chapter 19.
- *Inference After Model Selection* (“post-selection-inference”).
  Chapter 20.
- *Empirical Bayes Estimation Strategies*
  (“empirical-bayes-strategies”). Chapter 21 and Epilogue.
