# Scholarship Shortlist — Merge Sort

## Chosen Problem

Scholarship Shortlist. Each applicant has a GPA, volunteer hours, and an essay score. The app ranks everyone from highest to lowest score and gives a shortlist of the top N.

## Chosen Algorithm

Merge sort, written by hand based on the W10L1 slides. Split the list in half, sort each half, then merge them by comparing the first person left in each half and taking the higher score.

Why merge sort and not quick sort:

- It is always O(n log n), best, average, and worst case (W9L3). Quick sort can drop to O(n²) in the worst case (W10L2).
- It is stable, so if two people tie, whoever was typed in first stays first. In my merge function that is the `>=`, which takes the left person on a tie. Quick sort is not stable.
- Downside is it uses O(n) extra space because it builds new lists. My lists are tiny so that doesn't matter here.

My final score rule, out of 100:

- GPA: (GPA / 4.0) × 50
- Essay: (essay / 100) × 30
- Volunteering: (hours / 200) × 20, hours over 200 count as 200

GPA is weighted most because for a scholarship grades should count the most. The cap stops someone from winning just off a huge number of hours.

The app checks every line first (4 values, all numbers, GPA 0–4.0, essay 0–100, hours not negative) and says which line is wrong instead of crashing.

## Demo

The live app on Render, after clicking "Rank Applicants" with the example data (Top N = 3):

![Screenshot of the live app](screenshot.png)

```
1. Emma Roy - 98.5
2. Ava Chen - 85.9
3. Liam Patel - 79.0
```

Liam Patel and Maya Brooks both scored 79.0 in the full ranking. Liam was typed in first, so he stays ahead. That is the stability part working.

## Steps to Run

1. `pip install -r requirements.txt`
2. `python app.py`
3. Open http://127.0.0.1:7860

Tests: `python -m pytest test_app.py`

## Problem Breakdown & Computational Thinking

Flowchart:

```
[Type in the applicants + Top N]
          |
          v
[Check every line: 4 values? numbers? in range?]
          |
     <any mistakes?> -- yes --> [Show which lines are wrong, stop]
          | no
          v
[Work out each person's final score]
          |
          v
[Merge sort them, highest score first,
 and write down every split and comparison]
          |
          v
[Show the Top N, the full ranking, and the steps]
```

The four pillars, definitions from W1L2:

- **Decomposition** — breaking a big task into smaller steps. My code is split into small functions: `parse_input` checks the lines, `final_score` scores one person, `merge_sort` and `merge` do the sorting.
- **Pattern Recognition** — finding patterns between smaller problems. Sorting the whole list is the same job as sorting each half, just smaller, and merge repeats the same compare-and-take step over and over.
- **Abstraction** — keeping the important details and ignoring the rest. The app shows names, scores, splits, and comparisons. It doesn't show the recursion stack or temporary lists.
- **Algorithmic thinking** — a clear step by step plan. Mine follows input, processing, output from W1L2: type in applicants, check and score them, run merge sort, show the results.

In the steps box, **Split** means a list got cut in two, **Compare** shows the two people being compared during a merge, and **Merged** shows the two halves put back together in order. This is divide and conquer from W10L1.

Data types: input is text, one line per person. Each applicant is a dictionary with `name` (string) and `gpa`, `hours`, `essay`, `score` (numbers), kept in a list.

## Hugging Face Link

The Dec 2 course announcement said new Hugging Face accounts can't make Gradio workspaces, so the app is on Render instead:

Live app: https://cisc121-scholarship-shortlist.onrender.com
GitHub: https://github.com/Spalip-sigma/cisc121-scholarship-shortlist

It's on Render's free plan, so the first load after sitting idle can take a minute.

## Testing

Testing followed W11L1 and W11L2: test the empty case and the one item case, test invalid input, and test values right at the boundaries. There are 20 tests in `test_app.py` and all of them pass. Some examples:

| What I tried | Expected | Actual |
|---|---|---|
| Example data, Top N = 3 | Emma Roy (98.5), Ava Chen (85.9), Liam Patel (79.0) | Same |
| Tie at 79.0, Liam typed in before Maya | Liam stays in front | Same |
| Empty input | Message saying no applicants found, no crash | Same |
| One applicant only | That person is ranked 1st | Same |
| GPA of 4.5 | Error naming the line | Same |
| GPA exactly 0 and 4.0, essay exactly 0 and 100 | Accepted | Same |
| Hours of -5, essay of 101 | Error naming the line | Same |
| 300 volunteer hours | Counts as 200 because of the cap | Same |
| Top N bigger than the list | Note shown, shortlist shows everyone | Same |
| My sort vs Python's built in sort (test only, to check my answer) | Same order | Same |
| Original list after sorting | Unchanged, merge sort is out of place | Same |

## Author & Acknowledgment

William Cao, CISC 121 Section 002, Queen's University.

Sources: the course slides (W1L2 for computational thinking, W9L3 for Big O, W10L1 for merge sort, W10L2 for quick sort, W11L1–W11L3 for testing and stability), the CISC 121 Project Guidelines and the Dec 2 onQ announcement for the requirements and Render instructions, and the Week 12 Gradio notebook for the app layout.

AI use: I used AI help on this project, which the syllabus allows for the Project at Level 4, and I'm disclosing it here like it asks. I ran the app and all the tests myself and I can explain how the code works.
