# Scholarship Shortlist — Merge Sort

## Chosen Problem

A scholarship committee has a list of applicants, and each applicant has a GPA, a number of volunteer hours, and an essay score. The committee needs the applicants ranked from strongest to weakest, and a shortlist of the top N, in a way that is fair and easy to explain. This app computes one final score for each applicant and ranks them with merge sort.

## Chosen Algorithm

**Merge sort**, implemented by hand in `app.py` following the course slides (W10L1, "Merge Sort"): split the list in half, sort each half with the same algorithm, then merge the two sorted halves by repeatedly comparing the first remaining applicant in each half and taking the one with the higher score.

Why merge sort fits this problem:

- **It is always O(n log n).** The slides' complexity table gives merge sort O(n log n) in the best, average, and worst case (W9L3; W10L1, "Merge Sort's Average & Worst Case is: O(n log n)"). A committee ranking is a job that has to finish predictably, and merge sort has no bad input. Quick sort, the other choice, averages O(n log n) but falls to O(n²) in the worst case when partitions are unbalanced (W10L2; W9L3).
- **It is stable.** A stable sort keeps objects with equal keys in the same order in the output as in the input (W11L3, "Stable and unstable"). Here that means two applicants with the same final score stay in the order they were entered, which is the fair tie rule for a shortlist. Merge sort is stable because its merge step takes the left element when the two compared scores are equal (using `>=` in this app's descending version), while quick sort is not stable (W10L1 merge strategy; W10L2, "Stability").
- **The trade-off is space.** Merge sort is out-of-place: it builds new lists instead of changing the original, and it uses O(n) extra space (W10L1; W9L3, "Space Complexity"). For a shortlist of applicants (a small list), that extra memory costs almost nothing, and leaving the typed-in list unchanged is a bonus.

Assumptions and preconditions:

- The merge step only works because its two input lists are **already sorted** (W10L1, "Merge sort: the merge"). The app enforces this by construction: `merge()` is only ever called on the two halves after `merge_sort()` has sorted them, and the base case (a list of 0 or 1 applicants) is already sorted, so the precondition holds at every step.
- Input preconditions: GPA must be between 0 and 4.0, volunteer hours cannot be negative, and the essay score must be between 0 and 100. The app checks every line and reports problems by line number instead of crashing (see Testing).
- Sorting records instead of plain numbers: the slides note that changing sorting direction for lists of dictionaries is more involved than flipping a sign for numbers (W11L3, "Sorting order"). In this app each applicant is a dictionary, and the merge step compares the `"score"` value inside each dictionary, highest first.

The final score rule (defined for this problem, since the problem statement asks for a rule to be defined and explained):

- GPA part: (GPA / 4.0) × 50 — up to 50 points
- Essay part: (essay score / 100) × 30 — up to 30 points
- Volunteer part: (volunteer hours / 200) × 20 — up to 20 points, with hours above 200 counted as 200 so volunteering alone cannot take over the score
- Final score = the three parts added together, out of 100

## Demo

Screenshot of the live app on Render, after clicking "Rank Applicants" with the example data:

![Screenshot of the live app](screenshot.png)

Example run with the built-in example data (Top N = 3):

```
Top N Shortlist
1. Emma Roy - 98.5
2. Ava Chen - 85.9
3. Liam Patel - 79.0

Full Ranking
1. Emma Roy - final score 98.5 (GPA 4.0, 200 volunteer hours, essay 95)
2. Ava Chen - final score 85.9 (GPA 3.8, 120 volunteer hours, essay 88)
3. Liam Patel - final score 79.0 (GPA 3.6, 100 volunteer hours, essay 80)
4. Maya Brooks - final score 79.0 (GPA 3.2, 120 volunteer hours, essay 90)
5. Noah Smith - final score 61.2 (GPA 2.9, 40 volunteer hours, essay 70)
6. Lucas Kim - final score 60.5 (GPA 3.4, 0 volunteer hours, essay 60)
```

Note Liam Patel stays ahead of Maya Brooks: both scored 79.0, Liam was entered first, and merge sort is stable.

## Steps to Run

Local:

1. Install the one dependency: `pip install -r requirements.txt` (Gradio)
2. Run the app: `python app.py`
3. Open the local address the app prints (http://127.0.0.1:7860)

Run the tests: `python -m pytest test_app.py`

Deployed version: see the live link below. Deployment follows the course's December 2, 2026 onQ announcement: because new Hugging Face accounts may no longer be able to create a Gradio workspace, the app is deployed on Render as a Web Service connected to the GitHub repo, with start command `python app.py`.

## Problem Breakdown & Computational Thinking

Flowchart (plain-text diagram):

```
[Type applicants + Top N]
          |
          v
[Check each line: 4 values? numbers? in range?]
          |
     <any errors?> -- yes --> [Show the errors by line number and stop]
          | no
          v
[Compute each applicant's final score]
          |
          v
[Merge sort the applicants, highest score first,
 recording every Split / Compare / Merged step]
          |
          v
[Show Top N shortlist + full ranking + the steps]
```

The four pillars of computational thinking (definitions from W1L2), applied to this project:

- **Decomposition** — breaking a complex task into smaller, more manageable steps (W1L2, "Decomposition"). This app is split into separate pieces: reading and checking the input (`parse_input`), computing one score (`final_score`), sorting (`merge_sort` and `merge`), and formatting the results (`rank_applicants`) — the same input / processing / output separation the slide's applied example uses.
- **Pattern Recognition** — identifying patterns and similarities in sub-problems (W1L2, "Pattern recognition"). Sorting the whole list is the same job as sorting each half: every merge repeats one pattern — compare the first two remaining applicants, take the higher score, repeat. That repeating pattern is what makes the recursive solution possible.
- **Abstraction** — identifying the essential characteristics of a problem and ignoring unnecessary details (W1L2, "Abstraction"). What the user sees: the applicants' names and scores, each split, and which applicant is taken at each comparison and why. What is hidden: the recursion call stack and the temporary lists merge sort builds, which would only confuse the explanation.
- **Algorithmic thinking** (the rubric's "algorithm design") — developing a step-by-step plan (W1L2, "Algorithmic thinking"). Input → Processing → Output (the flow in W1L2's Input → Processing → Output diagram): the user types applicants and a Top N → the app validates the lines, computes final scores, and runs merge sort while recording its steps → the app displays the Top N shortlist, the full ranking, and the step-by-step record.

What the user sees during the simulation, and what it means:

- **Split** lines show a list being divided into its two halves — the divide step.
- **Compare** lines show the two applicants at the front of the two sorted halves during a merge, with their scores; the line under it says who was taken and why (higher score, or equal score so the left — earlier-entered — applicant goes first).
- **Merged** lines show the result of each merge, so the ranking can be watched being built from small sorted pieces into the full sorted list, which is the divide-and-conquer pattern from W10L1 (divide into smaller similar subproblems, conquer each, combine the solutions).

Data types and structures (stated as the guidelines require): the input is text, one line per applicant. Each applicant is stored as a Python dictionary with `name` (string), `gpa`, `hours`, `essay`, and `score` (numbers). The applicants are kept in a list, and merge sort returns a new list (out-of-place, as in the slides).

## Hugging Face Link

Live app (Render, per the December 2, 2026 course announcement that replaced Hugging Face for new accounts): https://cisc121-scholarship-shortlist.onrender.com

GitHub repository: https://github.com/Spalip-sigma/cisc121-scholarship-shortlist

## Testing

Tests follow the course testing slides: test more than one input and compare expected vs actual output (W11L1), always test the empty and single-item cases and the invalid inputs a specification rules out (W11L1, "Specification-Based Testing"), test values that approach, reach, and exceed the limits (W11L1, "Boundary Testing"), and keep one behaviour per test in Arrange–Act–Assert form (W11L2). The full automated test file is `test_app.py` (20 tests, all passing).

| # | What was tried | Expected | Actual |
|---|---|---|---|
| 1 | Example data, Top N = 3 | Emma Roy (98.5) first, then Ava Chen (85.9), then Liam Patel (79.0) | Matched |
| 2 | Tie: Liam Patel (79.0) entered before Maya Brooks (79.0) | Liam stays ahead of Maya (stable sort) | Matched |
| 3 | Empty input | Helpful "No applicants found" message, no crash | Matched |
| 4 | One applicant only | That applicant ranked #1 | Matched |
| 5 | GPA of 4.5 (above the 4.0 limit) | Error naming the line, no crash | Matched |
| 6 | Boundary values: GPA exactly 0 and exactly 4.0, essay exactly 0 and exactly 100 | Both accepted as valid | Matched |
| 7 | Negative volunteer hours (-5) | Error naming the line | Matched |
| 8 | Essay score of 101 | Error naming the line | Matched |
| 9 | A line with only 3 values, and a line with words instead of numbers | Error naming the line for each | Matched |
| 10 | Top N = 5 with only 1 applicant | Note that Top N is bigger than the list, shortlist shows everyone | Matched |
| 11 | Top N = 0 | "Top N must be at least 1" error | Matched |
| 12 | 300 volunteer hours | Volunteer points capped the same as 200 hours | Matched |
| 13 | Hand-written merge sort vs Python's built-in sort on a mixed list of 5 (validation in the test only, as the guidelines allow) | Same score order | Matched |
| 14 | Original input list after sorting | Unchanged order (merge sort is out-of-place) | Matched |

Edge cases covered: empty list, single applicant, equal scores (tie), scores already in order, scores in reverse order, boundary GPA/essay values, hours above the cap, and every invalid-input type the app rules out.

## Author & Acknowledgment

Author: William Cao, CISC 121 (Section 002), Queen's University.

Sources:

- Course slides, CISC 121 (Yasmeen Hashish): W1L2 (computational thinking, problem-solving process, Input → Processing → Output), W9L3 (Big-O and the sorting complexity table, space complexity), W10L1 (merge sort, the merge step, divide and conquer, stability through `<=`), W10L2 (quick sort comparison, stability), W11L1 and W11L2 (testing: multiple inputs, empty/singleton cases, boundary testing, Arrange–Act–Assert), W11L3 (stable sort definition, sorting records in descending order). Course material used under the course's own terms; the merge sort code shape follows W10L1.
- CISC 121 Project Guidelines, Fall 2026 (project requirements, problem ideas, and rubric), and the December 2, 2026 onQ project announcement (Render deployment instructions and launch settings).
- Gradio — the UI library required by the project guidelines. The interface layout (input components, a button, output components) follows the Week 12 course Gradio notebook; Gradio usage details are from the Gradio documentation and the beginners' guide linked in the Project Guidelines: https://medium.com/@turna.fardousi/build-share-python-apps-instantly-with-gradio-and-hugging-face-cb36d100d5e9

AI use acknowledgment: This project was completed with AI assistance at Level 4, the level the course syllabus permits for the Project, with full disclosure as required. The algorithm, score rule, testing, and documentation were reviewed and verified by running the app and the automated tests (20 tests, all passing).
