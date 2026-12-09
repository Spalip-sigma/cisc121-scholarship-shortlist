# Scholarship Shortlist — Merge Sort

## Chosen Problem

Scholarship Shortlist. Each applicant has a GPA, volunteer hours, and an essay score. The app ranks everyone highest to lowest and gives the top N.

## Chosen Algorithm

Merge sort, written by hand from the W10L1 slides. I picked it because it is always O(n log n) (W9L3) while quick sort can drop to O(n²) (W10L2), and it is stable, so tied applicants keep the order they were typed in.

Final score, out of 100: (GPA / 4.0) × 50 + (essay / 100) × 30 + (hours / 200) × 20. Hours over 200 count as 200. GPA counts the most, then the essay, then volunteering.

## Demo

![Screenshot of the live app](screenshot.png)

Example data, Top N = 3:

```
1. Emma Roy - 98.5
2. Ava Chen - 85.9
3. Liam Patel - 79.0
```

## Steps to Run

1. `pip install -r requirements.txt`
2. `python app.py`
3. Open http://127.0.0.1:7860

Tests: `python -m pytest test_app.py`

## Problem Breakdown & Computational Thinking

```mermaid
flowchart TD
    A[Type in applicants + Top N] --> B[Check each line: 4 values? numbers? in range?]
    B --> C{Any mistakes?}
    C -->|Yes| D[Show the bad lines, stop]
    C -->|No| E[Score each applicant, then merge sort, highest first]
    E --> F[Show Top N, full ranking, and the sort steps]
```

The four pillars (W1L2):

- **Decomposition** — the code is split into small functions: `parse_input`, `final_score`, `merge_sort`, `merge`.
- **Pattern Recognition** — sorting the whole list is the same job as sorting each half, just smaller.
- **Abstraction** — the app shows names, scores, and each split and comparison, not the internal recursion.
- **Algorithmic thinking** — input, processing, output: type in applicants, check and score them, sort, show results.

Applicants are stored as dictionaries (`name`, `gpa`, `hours`, `essay`, `score`) in a list.

## Render Link

The Dec 2 announcement said new Hugging Face accounts can't make Gradio workspaces, so the app is on Render instead:

Live app: https://cisc121-scholarship-shortlist.onrender.com
GitHub: https://github.com/Spalip-sigma/cisc121-scholarship-shortlist

## Testing

Tests are in `test_app.py` (20 tests, all passing), following W11L1 and W11L2. Examples:

| What I tried | Expected | Actual |
|---|---|---|
| Example data, Top N = 3 | Emma Roy, Ava Chen, Liam Patel, in that order | Same |
| Two applicants tied at 79.0 | Whoever was typed in first stays first | Same |
| Empty input | Message, no crash | Same |
| GPA 4.5, hours -5, essay 101 | Error naming the line | Same |
| GPA 0 and 4.0, essay 0 and 100 | Accepted | Same |
| 300 volunteer hours | Counts as 200 | Same |

## Author & Acknowledgment

William Cao, CISC 121 Section 002, Queen's University.

Sources: course slides (W1L2, W9L3, W10L1, W10L2, W11L1–W11L3), the Project Guidelines, the Dec 2 onQ announcement, and the Week 12 Gradio notebook.

AI use (Level 4): The project is allowed Level 4 AI use. Level 4 means full assistance — I can use AI generated solutions with minimal changes — but I have to disclose it, and this is the disclosure (W1L1, "Scale for acceptable levels of AI use"). What I used AI for:

- reading the slides and the guidelines, and checking that everything in the project comes from them or is cited here
- writing app.py, test_app.py, and requirements.txt, and this README
- putting the files on GitHub, deploying the app on Render, and fixing the crash when the first deploy failed
- running the tests and checking the live app works
- rewriting this README in my own words and making it shorter, and cutting down the comments

What I did myself: I picked the problem and the algorithm, I decided what to change each time, I checked the app and the README, and I can explain how the code works. I'm responsible for it being right.
