NUM = 16
TITLE = "Mathematics Under the Hood"
LEAD = ("Mathematics from the very beginning to what a data scientist uses: numbers, fractions and percentages; algebra, "
        "functions, exponentials and logarithms; applied maths with units, money and counting; geometry, circles, π, "
        "sine, cosine and tangent; calculus; vectors, matrices and eigenvectors; optimisation; numerical methods on a real "
        "computer; and a map that links every topic to statistics and machine learning. Nothing is assumed: every symbol "
        "is explained when it first appears and every calculation is written out step by step.")
NAV = [("#contents", "Contents"), ("#ch0", "0 Start"), ("#ch1", "I Numbers"), ("#ch7", "II Algebra"),
       ("#ch15", "III Applied"), ("#ch19", "IV Geometry"), ("#ch24", "V Calculus"), ("#ch29", "VI Advanced"),
       ("#ch34", "VII Numerical"), ("#ch38", "VIII Maths → data"), ("#appx", "Appendices")]
CONTENTS = [
    ("#ch0", "Chapter 0 · How to learn mathematics from this book", "Why maths feels hard, how to read a formula, how to practise"),
    ("#ch1", "Part I · Numbers (pre-algebra)", "1. Numbers and the number line · 2. The rules of arithmetic · 3. Fractions · 4. Decimals, percentages and ratios · 5. Powers, roots and scientific notation · 6. Factors, primes and remainders"),
    ("#ch7", "Part II · Algebra", "7. Letters for numbers: expressions · 8. Solving linear equations and inequalities · 9. Functions and graphs · 10. Systems of equations · 11. Quadratics and parabolas · 12. Polynomials and rational expressions · 13. Exponentials and logarithms · 14. Sequences, series and the sigma sign"),
    ("#ch15", "Part III · Applied mathematics", "15. Units, rates and estimation · 16. Money: interest, growth and discounting · 17. Counting and chance · 18. Sets, logic and proof"),
    ("#ch19", "Part IV · Geometry and trigonometry", "19. Angles, triangles and Pythagoras · 20. Circles and π · 21. Trigonometry in right triangles · 22. The unit circle, radians and waves · 23. Coordinates and vectors in the plane"),
    ("#ch24", "Part V · Calculus", "24. Limits and continuity · 25. Derivatives · 26. Using derivatives: optimisation · 27. Integrals · 28. Functions of several variables and the gradient"),
    ("#ch29", "Part VI · Advanced mathematics for data", "29. Vectors and matrices · 30. Linear systems, inverses and determinants · 31. Eigenvalues, eigenvectors and PCA · 32. Optimisation and gradient descent · 33. Complex numbers and Euler's formula"),
    ("#ch34", "Part VII · Numerical mathematics", "34. Numbers inside a computer · 35. Solving equations numerically · 36. Numerical integration and differential equations · 37. Numerical linear algebra and least squares"),
    ("#ch38", "Part VIII · From mathematics to statistics and data science", "38. The map: where each topic appears in statistics · 39. One model, all the maths: logistic regression from scratch"),
    ("#appx", "Appendices", "A. Formula sheet · B. Symbols and the Greek alphabet · C. Four-week study plan (5 January – 1 February) · D. Glossary · E. Mixed review problems"),
]
NOTE = ("Every chapter opens with a \"Read first\" line and ends with exercises whose answers are worked out in full. "
        "Blocks marked <em>Real output</em> come from small Python 3 programs run while this book was written; they check "
        "the hand calculations and show the computer doing the same mathematics.")
FOOTER = "Mathematics Under the Hood · Book 16 of the Under the Hood series · December 2026."
LABELS = {
    "fractions_lab": "Real output · Python's exact fractions versus floating-point decimals",
    "percent_lab": "Real output · Python, percentage changes and compound growth",
    "pi_lab": "Real output · Archimedes' polygon method in Python",
    "trig_lab": "Real output · Python math module, triangle and unit circle",
    "derivative_lab": "Real output · Python, slopes of x² at x = 3 for shrinking h",
    "integral_lab": "Real output · Python, three numerical integration rules",
    "gd_lab": "Real output · Python, gradient descent on a two-variable bowl",
    "matrix_lab": "Real output · NumPy linear algebra",
    "pca_lab": "Real output · NumPy, PCA on 500 simulated heights and weights",
    "float_lab": "Real output · Python floating-point experiments",
    "roots_lab": "Real output · Python, bisection versus Newton's method for √2",
    "euler_lab": "Real output · Python, Euler's method with four step sizes",
    "lstsq_lab": "Real output · NumPy, least squares and condition numbers",
    "logreg_lab": "Real output · NumPy, logistic regression written from scratch",
}
