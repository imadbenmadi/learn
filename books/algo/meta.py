NUM = 14
TITLE = "Algorithms, Data Structures and Complexity Under the Hood"
LEAD = ("The data structures and algorithms every software engineer uses, built from scratch side by side in Java and "
        "JavaScript, with a full treatment of how to calculate time and space complexity: counting operations, loops, "
        "recursion and recurrences, the master theorem, amortised analysis, and why constant factors and memory layout "
        "still matter. Every claim about speed is checked by a program that was actually run.")
NAV = [("#contents", "Contents"), ("#ch0", "0 Java for JS devs"), ("#ch1", "I Complexity"), ("#ch6", "II Data structures"),
       ("#ch15", "III Algorithms"), ("#ch27", "IV Practice"), ("#appx", "Appendices")]
CONTENTS = [
    ("#ch0", "Chapter 0 · Java for JavaScript developers", "Just enough Java to read and write every example in this book, mapped to JavaScript"),
    ("#ch1", "Part I · Complexity", "1. Algorithms and correctness · 2. Counting operations and Big-O · 3. Loops, logarithms and growth in practice · 4. Recursion, recurrences and the master theorem · 5. Amortised analysis, space and the machine"),
    ("#ch6", "Part II · Data structures", "6. Arrays and dynamic arrays · 7. Linked lists · 8. Stacks, queues and deques · 9. Hash tables · 10. Trees and binary search trees · 11. Balanced trees and B-trees · 12. Heaps and priority queues · 13. Tries · 14. Graphs and union-find"),
    ("#ch15", "Part III · Algorithms", "15. Recursion and backtracking · 16. Sorting · 17. Binary search · 18. Two pointers, sliding windows and prefix sums · 19. Graph traversal · 20. Shortest paths and spanning trees · 21. Dynamic programming I · 22. Dynamic programming II · 23. Greedy algorithms · 24. String algorithms · 25. Bits and randomised algorithms · 26. P, NP and hard problems"),
    ("#ch27", "Part IV · Practice", "27. Algorithms inside real systems · 28. A method for solving problems"),
    ("#appx", "Appendices", "A. Complexity cheat sheet · B. Java and JavaScript collections side by side · C. Glossary"),
]
NOTE = ("Blocks marked <em>Real output</em> come from programs run while this book was written, with Java 21 (HotSpot) and "
        "Node.js 22 (V8) on a 2-core Linux machine. Times depend on the machine; ratios and operation counts are what to "
        "compare. Code is shown in Java first, then JavaScript, labelled. Every chapter opens with a \"Read first\" line and "
        "ends with exercises and answers.")
FOOTER = "Algorithms, Data Structures and Complexity Under the Hood · Book 14 of the Under the Hood series · December 2026."
LABELS = {
    "growth": "Real output · Java 21, best of 7 runs per size after warm-up",
    "depth": "Real output · Java 21 and Node.js 22 with default stack sizes",
    "amortized": "Real output · Node.js 22, a doubling dynamic array that counts its copies",
    "boxing": "Real output · Java 21, the same sum over three containers",
    "hashdemo": "Real output · Java 21 java.util.HashMap with three key types",
    "topk": "Real output · Node.js 22, top 10 of n random numbers",
    "sorting": "Real output · Node.js 22, five sorts on 20,000 numbers in three orders",
    "search": "Real output · Node.js 22, 1,000 random lookups per size",
    "graph": "Real output · Node.js 22, BFS, Dijkstra and A* on a 300 x 300 grid",
    "dp": "Real output · Node.js 22, call counts and a DP table",
    "strings": "Real output · Node.js 22, character comparisons counted",
    "tsp": "Real output · Node.js 22, exact search vs heuristic on random cities",
}
