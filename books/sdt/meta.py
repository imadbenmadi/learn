NUM = 13
TITLE = "Software Design and Testing Under the Hood"
LEAD = ("How code inside one service is designed so it stays easy to change, and how it is tested so changes are safe. "
        "The book explains complexity, coupling and cohesion, object-oriented and functional design, the design patterns "
        "that matter, error handling, dependency injection, layered and hexagonal architecture, domain-driven design, "
        "refactoring and legacy code, then the whole testing stack: unit tests, test doubles, TDD, integration, contract, "
        "end-to-end, property-based and mutation testing, flaky tests, performance tests and CI. Examples are in Java and "
        "TypeScript, and every testing claim is backed by a test that was actually run.")
NAV = [("#contents", "Contents"), ("#ch0", "0 Why design"), ("#ch1", "I Code design"), ("#ch10", "II Service architecture"),
       ("#ch17", "III Testing"), ("#ch30", "IV Case study"), ("#appx", "Appendices")]
CONTENTS = [
    ("#ch0", "Chapter 0 · What software design is for", "Cost of change, complexity, and how this book is organised"),
    ("#ch1", "Part I · Designing code", "1. Complexity, coupling and cohesion · 2. Readable code: names, functions, comments · 3. Object-oriented design and SOLID · 4. Functional design · 5. Types and modelling the domain in code · 6. Error handling · 7. Creational patterns and dependency injection · 8. Structural patterns · 9. Behavioural patterns"),
    ("#ch10", "Part II · Architecture inside a service", "10. Layers, hexagonal and clean architecture · 11. Domain-driven design · 12. Modular monoliths and boundaries · 13. Data access design · 14. Concurrency in code · 15. Refactoring · 16. Working with legacy code"),
    ("#ch17", "Part III · Testing", "17. Why and what to test · 18. Unit tests that help · 19. Test doubles · 20. Test-driven development · 21. Integration tests · 22. API and contract tests · 23. End-to-end and UI tests · 24. Property-based testing · 25. Coverage and mutation testing · 26. Flaky tests, time and randomness · 27. Performance tests and benchmarks · 28. Testing in CI/CD and test data · 29. Code review and static analysis"),
    ("#ch30", "Part IV · Case study", "30. Designing and testing an ERP module end to end"),
    ("#appx", "Appendices", "A. Pattern catalogue · B. Testing cheat sheet (Java and TypeScript) · C. Glossary"),
]
NOTE = ("Blocks marked <em>Real output</em> come from programs and tests run while this book was written: Node.js 22 "
        "(its built-in test runner and SQLite module) and Java 21 with JUnit 4.13 (the JUnit available offline on the build "
        "machine; Chapter 18 maps every JUnit 4 feature used to JUnit 5, the version used by Spring Boot). "
        "Every chapter opens with a \"Read first\" line and ends with exercises and answers.")
FOOTER = "Software Design and Testing Under the Hood · Book 13 of the Under the Hood series · December 2026."
LABELS = {
    "refactor": "Real output · Node.js 22 test runner, characterization tests guarding a refactoring",
    "race": "Real output · Java 21, 8 threads incrementing shared counters",
    "nplus1": "Real output · Node.js 22 with node:sqlite, 2,000 customers and 20,000 orders",
    "asserts": "Real output · Node.js 22 test runner, two failing assertions (stack traces removed)",
    "junit": "Real output · Java 21 and JUnit 4.13.2",
    "doubles": "Real output · Node.js 22 test runner with node:test mocks",
    "tdd": "Real output · the same three tests run against each TDD step",
    "pbt": "Real output · a small property-based tester with shrinking, written for this book",
    "coverage": "Real output · node --test --experimental-test-coverage",
    "mutation": "Real output · a minimal mutation tester, 14 mutants of one function",
    "flaky": "Real output · 200 runs of each test, idle machine and loaded machine",
    "warmup": "Real output · Java 21 HotSpot, timing the same method repeatedly",
}
