NUM = 15
TITLE = "Statistics and Probability for Data Science Under the Hood"
LEAD = ("The probability and statistics a data scientist and engineer actually uses: describing data, probability and "
        "Bayes' theorem, distributions, the central limit theorem, estimation and confidence intervals, hypothesis tests "
        "and their traps, the bootstrap, A/B testing, linear and logistic regression, Bayesian inference, time series and "
        "causality. Every formula is derived step by step with every symbol explained, and every claim is checked by a "
        "simulation that was actually run.")
NAV = [("#contents", "Contents"), ("#ch0", "0 Notation"), ("#ch1", "I Describing data"), ("#ch4", "II Probability"),
       ("#ch11", "III Inference"), ("#ch19", "IV Modelling"), ("#ch25", "V Practice"), ("#appx", "Appendices")]
CONTENTS = [
    ("#ch0", "Chapter 0 · Notation and the minimum maths", "Every symbol used in the book, explained once"),
    ("#ch1", "Part I · Describing data", "1. Data, variables and samples · 2. Centre and spread · 3. Distributions, plots and correlation"),
    ("#ch4", "Part II · Probability", "4. Probability rules and counting · 5. Conditional probability and Bayes' theorem · 6. Random variables and expectation · 7. Discrete distributions · 8. Continuous distributions and the normal · 9. Joint distributions, covariance and correlation · 10. The law of large numbers and the central limit theorem"),
    ("#ch11", "Part III · Inference", "11. Sampling distributions and standard errors · 12. Estimation and maximum likelihood · 13. Confidence intervals · 14. Hypothesis testing, p-values and power · 15. Common tests · 16. Multiple testing and honest analysis · 17. Bootstrap and permutation tests · 18. A/B testing in practice"),
    ("#ch19", "Part IV · Modelling", "19. Simple linear regression · 20. Multiple regression and diagnostics · 21. Logistic regression · 22. Bayesian inference · 23. Time series basics · 24. Causality and confounding"),
    ("#ch25", "Part V · Practice", "25. Statistics in a data science workflow"),
    ("#appx", "Appendices", "A. Formula sheet · B. Distribution table · C. Glossary"),
]
NOTE = ("Blocks marked <em>Real output</em> come from Python 3 programs (NumPy, SciPy, scikit-learn) run while this book "
        "was written; random seeds are fixed so results are reproducible. Simulations are used to check every formula: "
        "if a theorem says 95 %, a simulation shows about 95 %. Every chapter opens with a \"Read first\" line and ends with "
        "exercises solved step by step.")
FOOTER = "Statistics and Probability for Data Science Under the Hood · Book 15 of the Under the Hood series · December 2026."
LABELS = {
    "outliers": "Real output · NumPy and SciPy, ten salaries with and without a typo",
    "anscombe": "Real output · NumPy, Anscombe's four datasets",
    "bayes": "Real output · exact calculation and simulation of 1,000,000 transactions",
    "poisson": "Real output · 1,800 random orders in 600 minutes vs the Poisson model",
    "clt": "Real output · 200,000 samples per size from an exponential distribution",
    "ci_coverage": "Real output · 100,000 simulated studies per sample size",
    "pvalues": "Real output · 20,000 simulated two-sample t-tests per setting",
    "multiple": "Real output · 5,000 simulated experiments with 20 metrics each",
    "bootstrap": "Real output · NumPy bootstrap on 400 skewed order values",
    "abtest": "Real output · sample-size formula and 4,000 simulated A/A tests",
    "regression": "Real output · least squares by formula and by NumPy on 60 flats",
    "logistic": "Real output · scikit-learn logistic regression on 20,000 simulated customers",
    "betabinom": "Real output · SciPy Beta posteriors and 200,000 posterior samples",
    "simpson": "Real output · Python arithmetic on a classic two-group dataset",
}
