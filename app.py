# Scholarship Shortlist - CISC 121 Final Project
# Author: William Cao
#
# This app ranks scholarship applicants from highest to lowest final score
# using merge sort. The merge sort is written by hand following the course
# slides (W10L1 Merge Sort): split the list in half, sort each half, then
# merge the two sorted halves. No built-in sorting (sorted() / list.sort())
# is used anywhere in the sorting code.
#
# Final score rule (out of 100), defined for this problem:
#   GPA part:         (GPA / 4.0) * 50          -> worth up to 50 points
#   Essay part:       (essay score / 100) * 30  -> worth up to 30 points
#   Volunteer part:   (hours / 200) * 20        -> worth up to 20 points,
#                     hours above 200 count as 200 so one part cannot
#                     take over the whole score.

import os

import gradio as gr


# ---------------------------------------------------------------------------
# Final score
# ---------------------------------------------------------------------------

def final_score(gpa, hours, essay):
    """Combines GPA, volunteer hours and essay score into one score / 100."""
    hours_for_score = hours
    if hours_for_score > 200:
        hours_for_score = 200
    score = (gpa / 4.0) * 50 + (essay / 100) * 30 + (hours_for_score / 200) * 20
    return round(score, 1)


# ---------------------------------------------------------------------------
# Merge sort (from the W10L1 slides, changed to sort applicants by score,
# highest first). The merge step uses >= so that when two scores are equal,
# the applicant from the left half is taken first. The left half holds the
# applicants who came earlier in the input, so equal scores keep their
# original order - this is what makes merge sort a stable sort.
# ---------------------------------------------------------------------------

def merge(left, right, steps):
    """Merges two already-sorted lists of applicants into one sorted list."""
    result = []
    i = 0  # index in left
    j = 0  # index in right

    while i < len(left) and j < len(right):
        steps.append(
            "Compare " + left[i]["name"] + " (" + str(left[i]["score"]) + ")"
            + " with " + right[j]["name"] + " (" + str(right[j]["score"]) + ")"
        )
        if left[i]["score"] >= right[j]["score"]:
            result.append(left[i])
            steps.append("  -> take " + left[i]["name"] + " (higher or equal score)")
            i = i + 1
        else:
            result.append(right[j])
            steps.append("  -> take " + right[j]["name"] + " (higher score)")
            j = j + 1

    # One list is finished, so move whatever is left in the other list over.
    while i < len(left):
        result.append(left[i])
        i = i + 1
    while j < len(right):
        result.append(right[j])
        j = j + 1

    return result


def merge_sort(applicants, steps):
    """Sorts a list of applicants by final score, highest first."""
    n = len(applicants)

    # Base case: a list of 0 or 1 applicants is already sorted.
    if n < 2:
        return applicants

    # Divide: split the list into two halves.
    mid = n // 2
    left = applicants[:mid]
    right = applicants[mid:]
    steps.append(
        "Split " + names_only(applicants) + " into "
        + names_only(left) + " and " + names_only(right)
    )

    # Conquer: sort each half with the same algorithm.
    left_sorted = merge_sort(left, steps)
    right_sorted = merge_sort(right, steps)

    # Combine: merge the two sorted halves.
    merged = merge(left_sorted, right_sorted, steps)
    steps.append("Merged: " + names_only(merged))
    return merged


def display_number(number):
    """Shows 200.0 as '200' and 3.8 as '3.8', so output reads naturally."""
    if number == int(number):
        return str(int(number))
    return str(number)


def names_only(applicants):
    """Turns a list of applicants into text like '[Ava, Liam, Maya]'."""
    text = "["
    i = 0
    while i < len(applicants):
        if i > 0:
            text = text + ", "
        text = text + applicants[i]["name"]
        i = i + 1
    text = text + "]"
    return text


# ---------------------------------------------------------------------------
# Input handling. Each line of the input box is one applicant:
#   Name, GPA, volunteer hours, essay score
# Bad lines are reported with their line number instead of crashing the app.
# ---------------------------------------------------------------------------

def parse_input(text):
    """Turns the input text into (applicants, error_message)."""
    applicants = []
    errors = []

    if text is None:
        text = ""
    lines = text.split("\n")

    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line == "":
            i = i + 1
            continue

        parts = line.split(",")
        if len(parts) != 4:
            errors.append(
                "Line " + str(i + 1) + ": expected 4 values "
                "(Name, GPA, volunteer hours, essay score)."
            )
            i = i + 1
            continue

        name = parts[0].strip()
        try:
            gpa = float(parts[1].strip())
            hours = float(parts[2].strip())
            essay = float(parts[3].strip())
        except ValueError:
            errors.append(
                "Line " + str(i + 1) + ": GPA, volunteer hours and essay "
                "score must be numbers."
            )
            i = i + 1
            continue

        if name == "":
            errors.append("Line " + str(i + 1) + ": name cannot be empty.")
        elif gpa < 0 or gpa > 4.0:
            errors.append(
                "Line " + str(i + 1) + ": GPA must be between 0 and 4.0."
            )
        elif hours < 0:
            errors.append(
                "Line " + str(i + 1) + ": volunteer hours cannot be negative."
            )
        elif essay < 0 or essay > 100:
            errors.append(
                "Line " + str(i + 1) + ": essay score must be between 0 and 100."
            )
        else:
            applicant = {
                "name": name,
                "gpa": gpa,
                "hours": hours,
                "essay": essay,
                "score": final_score(gpa, hours, essay),
            }
            applicants.append(applicant)

        i = i + 1

    return applicants, errors


# ---------------------------------------------------------------------------
# Main function used by the interface
# ---------------------------------------------------------------------------

def rank_applicants(text, top_n):
    """Validates the input, runs merge sort, and formats the three outputs."""
    applicants, errors = parse_input(text)

    if len(errors) > 0:
        message = "Please fix these problems and try again:\n"
        i = 0
        while i < len(errors):
            message = message + "- " + errors[i] + "\n"
            i = i + 1
        return message, "", ""

    if len(applicants) == 0:
        return (
            "No applicants found. Type at least one applicant, one per line: "
            "Name, GPA, volunteer hours, essay score.",
            "",
            "",
        )

    if top_n is None or top_n < 1:
        return "Top N must be at least 1.", "", ""

    top_n = int(top_n)
    note = ""
    if top_n > len(applicants):
        note = (
            "Note: Top N (" + str(top_n) + ") is bigger than the number of "
            "applicants (" + str(len(applicants)) + "), so the shortlist "
            "shows everyone.\n"
        )
        top_n = len(applicants)

    steps = []
    ranked = merge_sort(applicants, steps)

    # Full ranking, numbered from 1.
    full_text = ""
    i = 0
    while i < len(ranked):
        a = ranked[i]
        full_text = full_text + (
            str(i + 1) + ". " + a["name"] + " - final score "
            + str(a["score"]) + " (GPA " + display_number(a["gpa"])
            + ", " + display_number(a["hours"]) + " volunteer hours, essay "
            + display_number(a["essay"]) + ")\n"
        )
        i = i + 1

    # Top N shortlist.
    top_text = note
    i = 0
    while i < top_n:
        a = ranked[i]
        top_text = top_text + (
            str(i + 1) + ". " + a["name"] + " - " + str(a["score"]) + "\n"
        )
        i = i + 1
    top_text = top_text + (
        "\nTop applicant: " + ranked[0]["name"] + " with a final score of "
        + str(ranked[0]["score"]) + ". Applicants with equal scores keep "
        "the order they were typed in, because merge sort is stable."
    )

    # Step-by-step visualization text.
    steps_text = (
        "How merge sort ranked the applicants (highest score first).\n"
        "'Split' breaks a list into two halves. 'Compare' looks at the "
        "first applicant left in each half during a merge and takes the "
        "one with the higher score (the left one when scores are equal).\n\n"
    )
    i = 0
    while i < len(steps):
        steps_text = steps_text + steps[i] + "\n"
        i = i + 1

    return top_text, full_text, steps_text


# ---------------------------------------------------------------------------
# Gradio interface (Gradio is the UI library required by the project
# guidelines; the layout pattern follows the Week 12 Gradio notebook:
# input components, a button, and output components).
# ---------------------------------------------------------------------------

EXAMPLE_INPUT = (
    "Emma Roy, 4.0, 200, 95\n"
    "Ava Chen, 3.8, 120, 88\n"
    "Liam Patel, 3.6, 100, 80\n"
    "Maya Brooks, 3.2, 120, 90\n"
    "Noah Smith, 2.9, 40, 70\n"
    "Lucas Kim, 3.4, 0, 60"
)

with gr.Blocks(title="Scholarship Shortlist - Merge Sort") as demo:
    gr.Markdown("# Scholarship Shortlist")
    gr.Markdown(
        "Type one applicant per line in this format: "
        "**Name, GPA, volunteer hours, essay score** "
        "(GPA from 0 to 4.0, essay score from 0 to 100).\n\n"
        "Final score (out of 100) = GPA part (up to 50) + essay part "
        "(up to 30) + volunteer part (up to 20, hours capped at 200). "
        "The app ranks applicants from highest to lowest final score "
        "using merge sort, and shows every split and comparison it makes."
    )

    input_box = gr.Textbox(
        label="Applicants (one per line)",
        lines=8,
        value=EXAMPLE_INPUT,
    )
    top_n_box = gr.Number(label="Top N to shortlist", value=3, precision=0)
    rank_button = gr.Button("Rank Applicants")

    top_output = gr.Textbox(label="Top N Shortlist", lines=8)
    full_output = gr.Textbox(label="Full Ranking", lines=10)
    steps_output = gr.Textbox(label="Step-by-Step: How Merge Sort Did It", lines=14)

    rank_button.click(
        fn=rank_applicants,
        inputs=[input_box, top_n_box],
        outputs=[top_output, full_output, steps_output],
    )


if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
