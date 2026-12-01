# DSA Workbook

A continuously growing collection of Data Structures and Algorithms solutions, LeetCode problems, and algorithmic implementations.

This repository documents my ongoing practice in problem-solving, algorithmic thinking, and understanding fundamental computer science concepts. It started as a structured **58-day DSA challenge** and has since evolved into my main workspace for studying and practicing Data Structures and Algorithms.

## Background

The repository was originally created for a 58-day, pattern-first DSA study plan running from June 24 to August 20, 2026.

The original challenge was designed to build problem-solving skills through structured practice, covering fundamental data structures, common algorithmic patterns, and progressively challenging LeetCode problems.

**Original challenge overview:**
- 58-day study plan
- 113 planned problems
- 13 learning units
- 10 spaced-repetition review days
- 3 mock interview days

Although the original challenge has ended, the repository remains active. I continue adding LeetCode solutions, revisiting previously solved problems, and exploring new algorithmic concepts.

## Repository Structure

Solutions are organized primarily by data structures, algorithms, and problem-solving patterns.

```text
dsa-workbook/
│
├── README.md
│
├── 01-arrays-hashing/
├── 02-two-pointers/
├── 03-sliding-window/
├── 04-binary-search/
├── 05-linked-lists/
├── 06-stack/
├── 07-trees/
├── 08-heap/
├── 09-graphs/
├── 10-backtracking/
├── 11-dynamic-programming/
├── 12-mixed-medium-grind/
├── 13-mock-interviews/
│
└── [additional topics and solutions]
```

Each topic has its own directory containing individual problem solutions.

New topics and problem categories may be added as my studies progress.

## Solution Format

Solutions are primarily written in Python.

Where appropriate, each solution includes a short documentation header describing:

- **Problem:** The problem's name.
- **Approach:** The algorithm or problem-solving technique used.
- **Time Complexity:** The asymptotic running time.
- **Space Complexity:** The additional space required.

Example:

```python
"""
Two Sum

Approach: Hash map, single pass.
Time Complexity: O(n)
Space Complexity: O(n)
"""

def two_sum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i
```

## Topics Covered

The repository currently focuses on the following areas:

- Arrays and Hashing
- Two Pointers
- Sliding Window
- Binary Search
- Linked Lists
- Stacks and Queues
- Trees and Binary Search Trees
- Heaps and Priority Queues
- Graphs
- Backtracking
- Dynamic Programming
- Mixed Algorithmic Problems

This list will expand as I explore more advanced topics and problem-solving techniques.

## Learning Approach

My approach to DSA practice emphasizes understanding patterns rather than memorizing individual solutions.

The main objectives are to:

- Understand the underlying concepts and data structures.
- Recognize recurring patterns across different problems.
- Develop efficient and readable solutions.
- Analyze time and space complexity.
- Revisit previously solved problems to strengthen retention.
- Gradually improve at solving medium and hard algorithmic problems independently.

## Progress

This is an ongoing learning repository, not a time-limited challenge.

New solutions, implementations, and improvements are added as I continue studying Data Structures and Algorithms.

---

**Language:** Python

**Practice Platform:** [LeetCode](https://leetcode.com/)

**Repository:** DSA Workbook
