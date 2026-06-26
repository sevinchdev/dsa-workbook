# 58-days-of-dsa

My solutions and notes from a 58-day, pattern-first Data Structures & Algorithms study plan — built to get from "I know the theory" to "I can solve mediums calmly under interview pressure" by **August 20, 2026**.

**58 days · 113 problems · 13 units · 10 spaced-repetition review days · 3 mock interview days**

This isn't a problem dump. Each folder corresponds to one pattern (two pointers, sliding window, graphs, DP, etc.), and each file is one problem, solved the day it was assigned. Review days re-solve earlier problems closed-book — those commits are deliberately separate from the first attempt so the history shows the repetition, not just the count.

---

## How this repo is organized

One folder per unit, numbered in the order the patterns were learned. Inside each folder, one file per problem, named after the problem itself.

```text
leetcode-solutions/
├── README.md
├── 01-arrays-hashing/
│   ├── contains-duplicate.py
│   └── concatenation-of-array.py
├── 02-two-pointers/
│   ├── valid-palindrome.py
│   └── merge-strings-alternately.py
├── 03-sliding-window/
│   ├── maximum-average-subarray-i.py
│   └── permutation-in-string.py
├── 04-binary-search/
│   ├── binary-search.py
│   └── search-insert-position.py
├── 05-linked-lists/
│   ├── reverse-linked-list.py
│   └── merge-two-sorted-lists.py
├── 06-stack/
│   ├── valid-parentheses.py
│   └── min-stack.py
├── 07-trees/
│   ├── invert-binary-tree.py
│   └── maximum-depth-of-binary-tree.py
├── 08-heap/
│   ├── last-stone-weight.py
│   └── kth-largest-element-in-an-array.py
├── 09-graphs/
│   ├── number-of-islands.py
│   └── max-area-of-island.py
├── 10-backtracking/
│   ├── subsets.py
│   └── combination-sum.py
├── 11-dynamic-programming/
│   ├── climbing-stairs.py
│   └── min-cost-climbing-stairs.py
├── 12-mixed-medium-grind/
│   ├── two-sum-ii-input-array-is-sorted.py
│   └── spiral-matrix.py
└── 13-mock-interviews/
    ├── longest-substring-without-repeating-characters.py
    └── course-schedule.py
```

**File naming convention:** lowercase, hyphen-separated, matching the LeetCode problem title exactly (so `ctrl+F` against the README always finds the right file).

**Per-file convention:** a short docstring at the top of each solution with the problem name, a one-line approach summary, and time/space complexity — this is what actually gets reviewed on review days, not just the code.

```python
"""
Two Sum
Approach: hash map, single pass — store complement, check before inserting.
Time: O(n)   Space: O(n)
"""

def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
```

---

## Progress

Click a unit to expand it. Each problem is a checkbox — checking it on GitHub edits the README directly, no extra tooling needed.

<details>
<summary><strong>01. Arrays & Hashing</strong> &nbsp; <code>Day 01–06</code> &nbsp; <code>01-arrays-hashing/</code></summary>


**Day 01 · Jun 24 · Big-O Review + Python Data Structures**

- [ ] Contains Duplicate `E`
- [ ] Concatenation of Array `E`
- [ ] Find Numbers with Even Number of Digits `E`

**Day 02 · Jun 25 · Array Fundamentals + Two Sum**

- [ ] Remove Duplicates from Sorted Array `E`
- [ ] Best Time to Buy and Sell Stock `E`
- [ ] Two Sum `M`

**Day 03 · Jun 26 · Prefix Thinking**

- [ ] Majority Element `E`
- [ ] Product of Array Except Self `M`
- [ ] Maximum Subarray `M`

**Day 04 · Jun 27 · Prefix Sum Pattern**

- [ ] Running Sum of 1D Array `E`
- [ ] Find Pivot Index `E`
- [ ] Subarray Sum Equals K `M`

**Day 05 · Jun 28 · Hashing for Strings**

- [ ] Valid Anagram `E`
- [ ] Ransom Note `E`
- [ ] Isomorphic Strings `E`
- [ ] Group Anagrams `M`

</details>

<details>
<summary><strong>02. Two Pointers</strong> &nbsp; <code>Day 07–11</code> &nbsp; <code>02-two-pointers/</code></summary>


**Day 07 · Jun 30 · Two Pointers — Opposite Ends**

- [ ] Valid Palindrome `E`
- [ ] Merge Strings Alternately `E`
- [ ] Move Zeroes `M`

**Day 08 · Jul 01 · Two Pointers — Sum Problems**

- [ ] 3Sum `M`
- [ ] Container With Most Water `M`

**Day 09 · Jul 02 · Two Pointers — Harder Variants**

- [ ] 3Sum Closest `M`
- [ ] Sort Colors `M`
- [ ] Trapping Rain Water `H`

**Day 10 · Jul 03 · Fast & Slow Pointers**

- [ ] Linked List Cycle `E`
- [ ] Happy Number `E`
- [ ] Squares of a Sorted Array `M`

</details>

<details>
<summary><strong>03. Sliding Window</strong> &nbsp; <code>Day 12–16</code> &nbsp; <code>03-sliding-window/</code></summary>


**Day 12 · Jul 05 · Sliding Window — Fixed Size**

- [ ] Maximum Average Subarray I `E`
- [ ] Permutation in String `M`

**Day 13 · Jul 06 · Sliding Window — Variable Size**

- [ ] Longest Substring Without Repeating Characters `M`
- [ ] Max Consecutive Ones III `M`

**Day 14 · Jul 07 · Sliding Window — Frequency-Based**

- [ ] Longest Repeating Character Replacement `M`
- [ ] Fruit Into Baskets `M`

**Day 15 · Jul 08 · Sliding Window — Hardest Variants**

- [ ] Minimum Window Substring `M`
- [ ] Minimum Window Substring `H`
- [ ] Sliding Window Maximum `H`

</details>

<details>
<summary><strong>04. Binary Search</strong> &nbsp; <code>Day 17–20</code> &nbsp; <code>04-binary-search/</code></summary>


**Day 17 · Jul 10 · Binary Search — Core Template**

- [ ] Binary Search `E`
- [ ] Search Insert Position `E`
- [ ] First Bad Version `E`

**Day 18 · Jul 11 · Binary Search on Rotated Arrays**

- [ ] Search in Rotated Sorted Array `M`
- [ ] Find Minimum in Rotated Sorted Array `M`

**Day 19 · Jul 12 · Binary Search on Answer Space**

- [ ] Koko Eating Bananas `M`
- [ ] Capacity To Ship Packages Within D Days `M`

</details>

<details>
<summary><strong>05. Linked Lists</strong> &nbsp; <code>Day 21–25</code> &nbsp; <code>05-linked-lists/</code></summary>


**Day 21 · Jul 14 · Linked Lists — Fundamentals**

- [ ] Reverse Linked List `E`
- [ ] Merge Two Sorted Lists `E`
- [ ] Middle of the Linked List `E`

**Day 22 · Jul 15 · Linked Lists — Removal & Cycles**

- [ ] Remove Nth Node From End of List `M`
- [ ] Linked List Cycle II `M`

**Day 23 · Jul 16 · Linked Lists — Restructuring**

- [ ] Add Two Numbers `M`
- [ ] Reorder List `M`

**Day 24 · Jul 17 · Linked Lists — Advanced**

- [ ] Copy List with Random Pointer `M`
- [ ] Sort List `M`

</details>

<details>
<summary><strong>06. Stack</strong> &nbsp; <code>Day 26–29</code> &nbsp; <code>06-stack/</code></summary>


**Day 26 · Jul 19 · Stack — Fundamentals**

- [ ] Valid Parentheses `E`
- [ ] Min Stack `E`

**Day 27 · Jul 20 · Stack — Expression Evaluation**

- [ ] Evaluate Reverse Polish Notation `M`
- [ ] Basic Calculator II `M`

**Day 28 · Jul 21 · Monotonic Stack**

- [ ] Daily Temperatures `M`
- [ ] Car Fleet `M`
- [ ] Largest Rectangle in Histogram `H`

</details>

<details>
<summary><strong>07. Trees</strong> &nbsp; <code>Day 30–34</code> &nbsp; <code>07-trees/</code></summary>


**Day 30 · Jul 23 · Trees — Traversal Basics**

- [ ] Invert Binary Tree `E`
- [ ] Maximum Depth of Binary Tree `E`
- [ ] Same Tree `E`

**Day 31 · Jul 24 · Trees — Structural Properties**

- [ ] Symmetric Tree `E`
- [ ] Balanced Binary Tree `E`
- [ ] Diameter of Binary Tree `M`

**Day 32 · Jul 25 · Trees — BFS, Levels & Views**

- [ ] Binary Tree Level Order Traversal `M`
- [ ] Binary Tree Right Side View `M`

**Day 33 · Jul 26 · BSTs, Ancestors & Construction**

- [ ] Validate Binary Search Tree `M`
- [ ] Lowest Common Ancestor of a Binary Tree `M`
- [ ] Construct Binary Tree from Preorder and Inorder Traversal `M`

</details>

<details>
<summary><strong>08. Heap</strong> &nbsp; <code>Day 35–36</code> &nbsp; <code>08-heap/</code></summary>


**Day 35 · Jul 28 · Heap — Fundamentals & Top-K**

- [ ] Last Stone Weight `E`
- [ ] Kth Largest Element in an Array `M`
- [ ] Top K Frequent Elements `M`

**Day 36 · Jul 29 · Heap — Two Heaps & K-Way Merge**

- [ ] K Closest Points to Origin `M`
- [ ] Find Median from Data Stream `H`
- [ ] Merge k Sorted Lists `H`

</details>

<details>
<summary><strong>09. Graphs</strong> &nbsp; <code>Day 37–41</code> &nbsp; <code>09-graphs/</code></summary>


**Day 37 · Jul 30 · Graphs — DFS on Grids**

- [ ] Number of Islands `M`
- [ ] Max Area of Island `M`

**Day 38 · Jul 31 · Graphs — BFS & Multi-Source BFS**

- [ ] Rotting Oranges `M`
- [ ] Walls and Gates `M`

**Day 39 · Aug 01 · Graphs — Adjacency Lists & Cloning**

- [ ] Clone Graph `M`
- [ ] Pacific Atlantic Water Flow `M`

**Day 40 · Aug 02 · Topological Sort**

- [ ] Course Schedule `M`
- [ ] Course Schedule II `M`

</details>

<details>
<summary><strong>10. Backtracking</strong> &nbsp; <code>Day 42–43</code> &nbsp; <code>10-backtracking/</code></summary>


**Day 42 · Aug 04 · Backtracking — Core Template**

- [ ] Subsets `M`
- [ ] Combination Sum `M`
- [ ] Permutations `M`

**Day 43 · Aug 05 · Backtracking — Search & Partitioning**

- [ ] Word Search `M`
- [ ] Palindrome Partitioning `M`

</details>

<details>
<summary><strong>11. Dynamic Programming</strong> &nbsp; <code>Day 44–49</code> &nbsp; <code>11-dynamic-programming/</code></summary>


**Day 44 · Aug 06 · DP — 1D Foundations**

- [ ] Climbing Stairs `E`
- [ ] Min Cost Climbing Stairs `E`

**Day 45 · Aug 07 · DP — House Robber Family**

- [ ] House Robber `M`
- [ ] House Robber II `M`

**Day 46 · Aug 08 · DP — Unbounded & Combinatorial**

- [ ] Coin Change `M`
- [ ] Longest Increasing Subsequence `M`

**Day 47 · Aug 09 · DP — Subset & Partition Problems**

- [ ] Partition Equal Subset Sum `M`
- [ ] Word Break `M`

**Day 48 · Aug 10 · DP — 2D Grids & Strings**

- [ ] Unique Paths `M`
- [ ] Longest Common Subsequence `M`
- [ ] Edit Distance `M`

</details>

<details>
<summary><strong>12. Mixed Medium Grind</strong> &nbsp; <code>Day 50–54</code> &nbsp; <code>12-mixed-medium-grind/</code></summary>


**Day 50 · Aug 12 · Mixed Practice — Set 1**

- [ ] Two Sum II - Input Array Is Sorted `M`
- [ ] Spiral Matrix `M`
- [ ] Jump Game `M`
- [ ] Insert Interval `M`

**Day 51 · Aug 13 · Mixed Practice — Set 2**

- [ ] Merge Intervals `M`
- [ ] Gas Station `M`
- [ ] Rotate Image `M`
- [ ] Set Matrix Zeroes `M`

**Day 52 · Aug 14 · Mixed Practice — Set 3**

- [ ] Letter Combinations of a Phone Number `M`
- [ ] Generate Parentheses `M`
- [ ] Subsets II `M`
- [ ] Decode Ways `M`

**Day 53 · Aug 15 · Mixed Practice — Set 4**

- [ ] Validate Binary Search Tree `M`
- [ ] Binary Tree Level Order Traversal `M`
- [ ] Maximal Square `M`
- [ ] Coin Change II `M`

**Day 54 · Aug 16 · Mixed Practice — Set 5 + Full Review**

- [ ] Find Minimum in Rotated Sorted Array `M`
- [ ] Kth Largest Element in an Array `M`
- [ ] Top K Frequent Elements `M`

</details>

<details>
<summary><strong>13. Mock Interviews</strong> &nbsp; <code>Day 55–58</code> &nbsp; <code>13-mock-interviews/</code></summary>


**Day 55 · Aug 17 · Mock Interview Day 1**

- [ ] Longest Substring Without Repeating Characters `M`
- [ ] Course Schedule `M`
- [ ] House Robber `M`

**Day 56 · Aug 18 · Mock Interview Day 2**

- [ ] 3Sum `M`
- [ ] Number of Islands `M`
- [ ] Coin Change `M`

**Day 57 · Aug 19 · Mock Interview Day 3**

- [ ] Group Anagrams `M`
- [ ] Validate Binary Search Tree `M`
- [ ] Longest Increasing Subsequence `M`

</details>


---

## Notes

- This repo follows my **58-Day Bootcamp** study plan, June 24 – August 20, 2026.
- Commits are made roughly once per day, not once per problem — a commit message like `Day 14: sliding window — frequency-based` is more useful in the log than 50 commits all saying "solved problem."
- Review-day re-solves get their own commit, separate from the original attempt, so the diff (or lack of one) is the actual record of what's been retained.

