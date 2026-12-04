# Tests for the Scholarship Shortlist app.
# Written following the course testing slides (W11L1 / W11L2): test more
# than one input, always test the empty and single-item cases, test the
# boundaries of every range, test invalid input, and keep one behaviour
# per test in Arrange - Act - Assert form.
#
# Run with:  python -m pytest test_app.py
# (sorted() is used in ONE test below only to check the hand-written
# merge sort's answer - the project guidelines allow built-in sorting
# for validating results in tests, never in the app itself.)

from app import final_score, merge_sort, parse_input, rank_applicants


def make_applicant(name, gpa, hours, essay):
    """Arrange helper: builds one applicant the same way the app does."""
    return {
        "name": name,
        "gpa": gpa,
        "hours": hours,
        "essay": essay,
        "score": final_score(gpa, hours, essay),
    }


# --- final_score -----------------------------------------------------------

def test_final_score_perfect_applicant_returns_100():
    # Arrange / Act / Assert
    assert final_score(4.0, 200, 100) == 100.0


def test_final_score_zero_applicant_returns_0():
    assert final_score(0, 0, 0) == 0.0


def test_final_score_hours_above_200_are_capped():
    # 300 hours must give the same volunteer points as 200 hours.
    assert final_score(4.0, 300, 100) == final_score(4.0, 200, 100)


def test_final_score_weights_are_50_30_20():
    # GPA only: 2.0 / 4.0 * 50 = 25. Essay only: 100 * 30% = 30.
    assert final_score(2.0, 0, 0) == 25.0
    assert final_score(0, 0, 100) == 30.0
    assert final_score(0, 200, 0) == 20.0


# --- merge_sort ------------------------------------------------------------

def test_merge_sort_empty_list_returns_empty():
    steps = []
    assert merge_sort([], steps) == []


def test_merge_sort_single_applicant_returns_same_applicant():
    steps = []
    one = [make_applicant("Solo", 3.0, 10, 50)]
    result = merge_sort(one, steps)
    assert len(result) == 1
    assert result[0]["name"] == "Solo"


def test_merge_sort_ranks_highest_score_first():
    steps = []
    applicants = [
        make_applicant("Low", 2.0, 0, 40),
        make_applicant("High", 4.0, 200, 100),
        make_applicant("Middle", 3.0, 50, 60),
    ]
    result = merge_sort(applicants, steps)
    assert result[0]["name"] == "High"
    assert result[1]["name"] == "Middle"
    assert result[2]["name"] == "Low"


def test_merge_sort_equal_scores_keep_input_order():
    # Stability: Liam and Maya both score 79.0, Liam was typed first,
    # so Liam must stay first after sorting.
    steps = []
    applicants = [
        make_applicant("Liam", 3.6, 100, 80),
        make_applicant("Maya", 3.2, 120, 90),
    ]
    assert applicants[0]["score"] == applicants[1]["score"]
    result = merge_sort(applicants, steps)
    assert result[0]["name"] == "Liam"
    assert result[1]["name"] == "Maya"


def test_merge_sort_matches_builtin_sort_on_mixed_input():
    # Validation only (allowed in tests): the hand-written sort must
    # order the scores the same way Python's own sort would.
    steps = []
    applicants = [
        make_applicant("A", 3.1, 30, 55),
        make_applicant("B", 2.5, 90, 70),
        make_applicant("C", 3.9, 10, 95),
        make_applicant("D", 3.1, 30, 55),
        make_applicant("E", 1.8, 200, 30),
    ]
    result = merge_sort(applicants, steps)
    result_scores = []
    i = 0
    while i < len(result):
        result_scores.append(result[i]["score"])
        i = i + 1
    assert result_scores == sorted(result_scores, reverse=True)


def test_merge_sort_does_not_change_the_input_list():
    # Merge sort is out-of-place (W10L1): the original list stays as typed.
    steps = []
    applicants = [
        make_applicant("Low", 2.0, 0, 40),
        make_applicant("High", 4.0, 200, 100),
    ]
    merge_sort(applicants, steps)
    assert applicants[0]["name"] == "Low"


# --- parse_input / validation ----------------------------------------------

def test_parse_input_valid_line_builds_applicant():
    applicants, errors = parse_input("Ava, 3.8, 120, 88")
    assert errors == []
    assert len(applicants) == 1
    assert applicants[0]["name"] == "Ava"


def test_parse_input_gpa_above_4_is_an_error():
    applicants, errors = parse_input("Ava, 4.5, 120, 88")
    assert applicants == []
    assert len(errors) == 1


def test_parse_input_negative_hours_is_an_error():
    applicants, errors = parse_input("Ava, 3.8, -5, 88")
    assert applicants == []
    assert len(errors) == 1


def test_parse_input_essay_above_100_is_an_error():
    applicants, errors = parse_input("Ava, 3.8, 120, 101")
    assert applicants == []
    assert len(errors) == 1


def test_parse_input_missing_value_is_an_error():
    applicants, errors = parse_input("Ava, 3.8, 120")
    assert applicants == []
    assert len(errors) == 1


def test_parse_input_words_where_numbers_belong_is_an_error():
    applicants, errors = parse_input("Ava, high, many, good")
    assert applicants == []
    assert len(errors) == 1


def test_parse_input_boundary_values_are_accepted():
    # Boundary testing (W11L1): GPA exactly 0 and exactly 4.0, essay
    # exactly 0 and exactly 100 are all valid.
    applicants, errors = parse_input("Low, 0, 0, 0\nTop, 4.0, 200, 100")
    assert errors == []
    assert len(applicants) == 2


# --- rank_applicants (end to end) ------------------------------------------

def test_rank_applicants_empty_input_gives_helpful_message():
    top, full, steps = rank_applicants("", 3)
    assert "No applicants found" in top
    assert full == ""


def test_rank_applicants_top_n_bigger_than_list_shows_everyone():
    top, full, steps = rank_applicants("Ava, 3.8, 120, 88", 5)
    assert "shows everyone" in top
    assert "Ava" in top


def test_rank_applicants_top_n_zero_is_an_error():
    top, full, steps = rank_applicants("Ava, 3.8, 120, 88", 0)
    assert "at least 1" in top
