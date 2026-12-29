# Big-O Complexity Analysis

## Summary Operation

The generate_summary() function counts the total
number of issues, open issues and closed issues.

It uses a loop to visit each issue once.

## Time Complexity

O(n)

Where n represents the number of issues.

For example:

- 10 issues require 10 iterations.
- 100 issues require 100 iterations.
- 1000 issues require 1000 iterations.

The execution time increases linearly with
the number of issues.

## Space Complexity

O(1)

The function uses a fixed number of counters
regardless of the number of issues.