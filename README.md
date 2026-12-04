# Scholarship Shortlist — Merge Sort

## Chosen Problem

The problem I picked is the Scholarship Shortlist one. There is a list of applicants, and each person has a GPA, volunteer hours, and an essay score. The committee needs them ranked from highest to lowest, and a shortlist of just the top N. My app does that ranking with merge sort.

## Chosen Algorithm

I used merge sort. I wrote it myself in `app.py`, based on how it was taught in the merge sort slides (W10L1). The basic idea: split the list in half, sort each half the same way, then merge the two sorted halves back together by comparing the first person left in each half and taking the higher score.

Why I picked merge sort over quick sort:

- It is always O(n log n). In the complexity table from the slides (W9L3), merge sort is O(n log n) in the best, average, and worst case. Quick sort is O(n log n) on average but can drop to O(n²) in the worst case if the splits are uneven (W10L2). For a ranking like this I would rather have the one that is always the same speed.
- It is stable. Stable means if two people have the same key, they stay in the same order they started in (that definition is from W11L3). For a scholarship list that matters, because if two people tie, the fair thing is that whoever was on the list first stays first. Merge sort is stable because in the merge step, when the two scores are equal, it takes the person from the left half first. In my code that is the `>=` in the merge function. Quick sort is not stable.
- The downside is space. Merge sort makes new lists instead of sorting in place, so it uses O(n) extra space (W10L1, W9L3). My lists are small, like 6 people, so I don't really care about that. A bonus is the list I typed in doesn't get changed.

Things my code assumes, and how it deals with them:

- The merge step only works if the two lists going into it are already sorted. That is how the slides describe merge (W10L1). My code follows that by construction: merge is only called on the two halves after they have been sorted by the recursive calls, and a list of 0 or 1 people is already sorted, so that is the base case.
- GPA has to be between 0 and 4.0, essay score between 0 and 100, and volunteer hours can't be negative. The app checks every line and tells you which line is wrong instead of just crashing. More on that in the testing part.
- One thing the slides mentioned (W11L3) is that sorting records is not as simple as sorting numbers, like you can't just flip a `<` to a `>` the same way. My applicants are dictionaries, so in the merge step I compare the `"score"` value inside each dictionary, and I sort highest first.

My final score rule. The problem said to define one and explain it, so here it is. It is out of 100:

- GPA part: (GPA / 4.0) × 50, so up to 50 points
- Essay part: (essay score / 100) × 30, so up to 30 points
- Volunteer part: (volunteer hours / 200) × 20, so up to 20 points. Hours over 200 count as 200, because I didn't want volunteering to be able to carry the whole score by itself

I weighted GPA the most because for a scholarship, grades should matter the most, then the essay, then volunteering.

## Demo

Screenshot of the live app on Render, after clicking "Rank Applicants" with the example data:

![Screenshot of the live app](screenshot.png)

Example run, with the example data that is already in the app when it loads (Top N = 3):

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

You can see the stability thing working here. Liam Patel and Maya Brooks both got 79.0, and Liam was typed in first, so he stays ahead of her.

There is also a `demo_run.txt` file in this repo with a longer run, including the start of the step by step output.

## Steps to Run

On your own computer:

1. `pip install -r requirements.txt`
2. `python app.py`
3. Open the address it prints, it should be http://127.0.0.1:7860

To run the tests: `python -m pytest test_app.py`

For the deployed version, see the link below. The course posted an announcement on Dec 2 saying new Hugging Face accounts might not be able to make a Gradio workspace anymore, so I deployed it on Render instead, as a Web Service connected to this GitHub repo, with the start command `python app.py`.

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

The four pillars, using the definitions from the W1L2 slides, and how they show up in this project:

- **Decomposition** is breaking a big task into smaller steps that are easier to deal with. I broke the app into smaller functions: `parse_input` reads and checks the lines, `final_score` works out one person's score, `merge_sort` and `merge` do the sorting, and `rank_applicants` puts the outputs together. So input, processing, and output are kept separate.
- **Pattern Recognition** is finding patterns, like similarities between smaller problems. Sorting the whole list is the same job as sorting each half, it is just smaller. And inside merge, the same thing repeats over and over: compare two people, take the higher score, move on. Once I noticed the job kept repeating like that, the recursive solution made sense.
- **Abstraction** is keeping the important details and ignoring the rest. What I show the user is the names, the scores, each split, and who gets taken at each comparison and why. What I don't show is stuff like the recursion stack or the temporary lists merge sort builds, because that would just make it harder to follow.
- **Algorithmic thinking** (the algorithm design part) is making a clear step by step plan. Mine is input, then processing, then output, which is the flow from the W1L2 slides. Input: the user types applicants and a Top N. Processing: the app checks the lines, works out the scores, and runs merge sort while saving its steps. Output: the Top N shortlist, the full ranking, and the step by step record.

What the user sees during the simulation:

- A **Split** line means a list got cut into two halves.
- A **Compare** line shows the first person left in each half during a merge, with their scores. The line under it says who was taken. If the scores are tied, the left person goes first, and the left half is the people who were typed in earlier.
- A **Merged** line shows the result after two halves were merged, so you can watch the ranking get built out of small sorted pieces. This is the divide and conquer idea from W10L1: divide the problem into smaller similar problems, solve each one, then combine the answers.

Data types, since the guidelines asked for them to be stated: the input is text, one line per person. Each applicant is stored as a dictionary with `name` (a string) and `gpa`, `hours`, `essay`, and `score` (numbers). The applicants are kept in a list, and merge sort returns a new list instead of changing the original one.

## Hugging Face Link

Live app (Render instead of Hugging Face, because of the Dec 2 course announcement): https://cisc121-scholarship-shortlist.onrender.com

GitHub repo: https://github.com/Spalip-sigma/cisc121-scholarship-shortlist

Note: the app is on Render's free plan, so if it has been sitting unused it can take a bit to wake up on the first load. Just give it a minute and refresh.

## Testing

The testing slides (W11L1, W11L2) said to test with more than one input and compare expected vs actual, to always test the empty case and the one item case, to test invalid input, and to test values at the boundaries, like just at a limit and just past it. I also kept it to one behaviour per test, in the Arrange, Act, Assert style from W11L2.

All of these are in `test_app.py`. There are 20 tests and they all pass.

| # | What I tried | Expected | Actual |
|---|---|---|---|
| 1 | Example data, Top N = 3 | Emma Roy (98.5), then Ava Chen (85.9), then Liam Patel (79.0) | Same |
| 2 | Tie, Liam (79.0) typed in before Maya (79.0) | Liam stays in front of Maya | Same |
| 3 | Empty input | A message saying no applicants were found, no crash | Same |
| 4 | Only one applicant | That person is ranked 1st | Same |
| 5 | GPA of 4.5 | Error saying which line, no crash | Same |
| 6 | Boundary values: GPA exactly 0 and 4.0, essay exactly 0 and 100 | Both lines accepted | Same |
| 7 | Volunteer hours of -5 | Error saying which line | Same |
| 8 | Essay score of 101 | Error saying which line | Same |
| 9 | A line with only 3 values, and a line with words where numbers should be | An error for each line | Same |
| 10 | Top N = 5 but only 1 applicant | A note that Top N is bigger than the list, and the shortlist shows everyone | Same |
| 11 | Top N = 0 | Error, Top N must be at least 1 | Same |
| 12 | 300 volunteer hours | Counts the same as 200 hours because of the cap | Same |
| 13 | Compared my merge sort against Python's built in sort on a mixed list of 5 people (this is only in the test, to check my answer, which the guidelines said is allowed) | Same order of scores | Same |
| 14 | Checked the original list after sorting | It stays in the order it was typed in, because merge sort is out of place | Same |

Edge cases I covered: empty list, one person, a tie, a list that is already in order, a list in reverse order, the boundary GPA and essay values, hours over the cap, and each kind of bad input the app is supposed to catch.

## Author & Acknowledgment

Author: William Cao, CISC 121 Section 002, Queen's University.

Where things came from:

- The course slides. Mainly W1L2 for computational thinking and the input, processing, output flow. W9L3 for Big O and the table comparing the sorting algorithms, and space complexity. W10L1 for merge sort itself, the merge step, divide and conquer, and stability. W10L2 for the quick sort comparison and stability. W11L1 and W11L2 for how to test. W11L3 for the definition of a stable sort and the part about sorting records. The way my merge sort code is split into two functions follows W10L1.
- The CISC 121 Project Guidelines for Fall 2026, for the requirements, the problem choices, and the rubric. And the Dec 2, 2026 announcement on onQ, for the Render deployment instructions.
- Gradio, which is the UI library the guidelines said to use. The layout (input boxes, a button, output boxes) follows the Week 12 Gradio notebook from the course. Other Gradio details came from the Gradio documentation and the beginners guide that was linked in the guidelines: https://medium.com/@turna.fardousi/build-share-python-apps-instantly-with-gradio-and-hugging-face-cb36d100d5e9

AI use: I used AI help for this project, which the syllabus allows for the Project at Level 4, and I am disclosing it here like it asks. I ran the app and all 20 tests myself to check that everything actually works, and I can explain how the code works.
