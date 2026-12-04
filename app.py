# Scholarship Shortlist
# William Cao - CISC 121 project
#
# Ranks scholarship applicants by a final score using merge sort.
# I wrote the sort myself (no sorted() or .sort() for the actual sorting,
# those only show up in the tests to check my answers).
#
# Final score is out of 100:
#   gpa part  - (gpa / 4.0) * 50
#   essay part - (essay / 100) * 30
#   volunteer part - (hours / 200) * 20, hours over 200 count as 200
# I picked these weights because gpa should matter the most, then the
# essay, then volunteering. The cap is there so someone can't win just
# by having a huge amount of hours.

import os

import gradio as gr


def final_score(gpa, hours, essay):
    hours_for_score = hours
    if hours_for_score > 200:
        hours_for_score = 200
    score = (gpa / 4.0) * 50 + (essay / 100) * 30 + (hours_for_score / 200) * 20
    return round(score, 1)


# merge sort, based on the merge sort slides (W10L1).
# this version sorts by score, biggest first.
# in merge I use >= instead of >. when two scores are tied, the person
# from the left half goes first, and the left half is the people who
# were typed in earlier. so ties keep their original order (stable).
def merge(left, right, steps):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        steps.append(
            "Compare " + left[i]["name"] + " (" + str(left[i]["score"]) + ")"
            + " with " + right[j]["name"] + " (" + str(right[j]["score"]) + ")"
        )
        if left[i]["score"] >= right[j]["score"]:
            result.append(left[i])
            steps.append("  -> take " + left[i]["name"])
            i = i + 1
        else:
            result.append(right[j])
            steps.append("  -> take " + right[j]["name"])
            j = j + 1

    # whichever list still has people left, add them all
    while i < len(left):
        result.append(left[i])
        i = i + 1
    while j < len(right):
        result.append(right[j])
        j = j + 1

    return result


def merge_sort(applicants, steps):
    n = len(applicants)

    # 0 or 1 person is already sorted
    if n < 2:
        return applicants

    mid = n // 2
    left = applicants[:mid]
    right = applicants[mid:]
    steps.append(
        "Split " + names_only(applicants) + " into "
        + names_only(left) + " and " + names_only(right)
    )

    left_sorted = merge_sort(left, steps)
    right_sorted = merge_sort(right, steps)

    merged = merge(left_sorted, right_sorted, steps)
    steps.append("Merged: " + names_only(merged))
    return merged


def display_number(number):
    # so 200.0 shows as 200 but 3.8 stays 3.8
    if number == int(number):
        return str(int(number))
    return str(number)


def names_only(applicants):
    text = "["
    i = 0
    while i < len(applicants):
        if i > 0:
            text = text + ", "
        text = text + applicants[i]["name"]
        i = i + 1
    text = text + "]"
    return text


# input format is one applicant per line:
#   Name, GPA, volunteer hours, essay score
# if a line is wrong I save an error for it instead of crashing
def parse_input(text):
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
                "Line " + str(i + 1) + ": needs 4 things "
                "(name, gpa, volunteer hours, essay score)."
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
                "Line " + str(i + 1) + ": gpa, hours and essay score "
                "have to be numbers."
            )
            i = i + 1
            continue

        if name == "":
            errors.append("Line " + str(i + 1) + ": name can't be empty.")
        elif gpa < 0 or gpa > 4.0:
            errors.append(
                "Line " + str(i + 1) + ": gpa has to be between 0 and 4.0."
            )
        elif hours < 0:
            errors.append(
                "Line " + str(i + 1) + ": volunteer hours can't be negative."
            )
        elif essay < 0 or essay > 100:
            errors.append(
                "Line " + str(i + 1) + ": essay score has to be between 0 and 100."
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


def rank_applicants(text, top_n):
    applicants, errors = parse_input(text)

    if len(errors) > 0:
        message = "Some lines have problems:\n"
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
        + str(ranked[0]["score"]) + ". If two people tie, whoever was "
        "typed in first stays first, because merge sort is stable."
    )

    steps_text = (
        "How the ranking was done, step by step.\n"
        "Split = the list gets cut into two halves. Compare = during a "
        "merge, the first person left in each half gets compared and "
        "the higher score goes next (left one wins ties).\n\n"
    )
    i = 0
    while i < len(steps):
        steps_text = steps_text + steps[i] + "\n"
        i = i + 1

    return top_text, full_text, steps_text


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
        "One applicant per line: **Name, GPA, volunteer hours, essay score**. "
        "GPA is out of 4.0 and the essay score is out of 100.\n\n"
        "Final score (out of 100): GPA counts for up to 50 points, the essay "
        "up to 30, and volunteering up to 20 (hours capped at 200). "
        "Applicants get ranked highest to lowest score with merge sort, "
        "and the steps box shows every split and comparison it made."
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
