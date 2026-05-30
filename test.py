import os
import sys
import math
import subprocess
import random
import pytest

from fact import fact_it, fact_rec
from show_employee import show_employee
from sum_and_sub import sum_and_sub
from process_list import process_list, process_list_gen
from my_sum import my_sum
from files_sort import sorted_files_by_extension
from file_search import find_file, read_first_lines
from email_validation import fun as email_fun, filter_mail
from fibonacci import fibonacci, cube
from average_scores import compute_average_scores
from plane_angle import Point, plane_angle
from phone_number import _format_phone, sort_phone
from people_sort import name_format, person_lister
from complex_numbers import Complex
from circle_square_mk import circle_square_mk
from pathlib import Path
from log_decorator import function_logger

PYTHON = sys.executable


def run_script(path, args=None, input_text=None, cwd=None):
    cmd = [PYTHON, str(path)]
    if args:
        cmd += list(args)
    p = subprocess.run(
        cmd,
        input=input_text,
        text=True,
        capture_output=True,
        cwd=cwd,
        check=False,
    )
    return p.returncode, p.stdout.strip(), p.stderr.strip()


@pytest.mark.parametrize(
    "n, expected",
    [
        (1, 1),
        (2, 2),
        (5, 120),
        (10, 3628800),
        (20, 2432902008176640000),
        (50, math.factorial(50)),
    ],
)
def test_fact_values(n, expected):
    assert fact_it(n) == expected
    assert fact_rec(n) == expected


def test_fact_rec_equals_it_for_some():
    for n in [3, 7, 11, 25]:
        assert fact_rec(n) == fact_it(n)


def test_fact_errors():
    with pytest.raises(ValueError):
        fact_it(0)
    with pytest.raises(ValueError):
        fact_rec(-1)
    with pytest.raises(TypeError):
        fact_it(3.5)
    with pytest.raises(TypeError):
        fact_rec("5")


def test_show_employee_default_salary():
    assert show_employee("Иванов Иван Иванович") == "Иванов Иван Иванович: 100000 ₽"


def test_show_employee_custom_salary():
    assert show_employee("Петров Пётр", 30000) == "Петров Пётр: 30000 ₽"


def test_show_employee_zero_salary():
    assert show_employee("A", 0) == "A: 0 ₽"


@pytest.mark.parametrize(
    "a, b, s, d",
    [
        (1.5, 2.25, 3.75, -0.75),
        (-3.0, 2.0, -1.0, -5.0),
        (0.0, 0.0, 0.0, 0.0),
    ],
)
def test_sum_and_sub(a, b, s, d):
    res = sum_and_sub(a, b)
    assert res[0] == s
    assert res[1] == d


@pytest.mark.parametrize(
    "arr, expected",
    [
        ([1, 2, 3], [1, 4, 27]),
        ([0], [0]),
        ([2, 4, 6], [4, 16, 36]),
        ([1, 5, 7], [1, 125, 343]),
        ([-2, -1, 0, 1, 2], [4, -1, 0, 1, 4]),
    ],
)
def test_process_list(arr, expected):
    assert process_list(arr) == expected
    assert list(process_list_gen(arr)) == expected


@pytest.mark.parametrize(
    "args, expected",
    [
        ([], 0),
        ([1], 1),
        ([1, 2, 3, 4, 5], 15),
        ([-1, -2, 3], 0),
        ([0.1, 0.2, 0.3], pytest.approx(0.6)),
    ],
)
def test_my_sum(args, expected):
    assert my_sum(*args) == expected


@pytest.mark.parametrize(
    "args, expected",
    [
        (["1", "2", "3"], "6"),
        ( ["1.5", "2.5"], "4"),
        ([], "0"),
    ],
)
def test_my_sum_argv_script(args, expected, tmp_path):
    script = tmp_path / "my_sum_argv.py"
    script.write_text(open("my_sum_argv.py", encoding="utf-8").read(), encoding="utf-8")
    tmp_path.joinpath("my_sum.py").write_text(open("my_sum.py", encoding="utf-8").read(), encoding="utf-8")
    code, out, err = run_script(script, args=args, cwd=tmp_path)
    assert code == 0
    assert err == ""
    assert out == expected


def test_sorted_files_by_extension_basic(tmp_path):
    (tmp_path / "a.py").write_text("", encoding="utf-8")
    (tmp_path / "b.py").write_text("", encoding="utf-8")
    (tmp_path / "c.py").write_text("", encoding="utf-8")
    (tmp_path / "a.txt").write_text("", encoding="utf-8")
    (tmp_path / "b.txt").write_text("", encoding="utf-8")
    (tmp_path / "c.txt").write_text("", encoding="utf-8")
    assert sorted_files_by_extension(tmp_path) == [
        "a.py",
        "b.py",
        "c.py",
        "a.txt",
        "b.txt",
        "c.txt",
    ]


def test_sorted_files_by_extension_ignores_dirs(tmp_path):
    (tmp_path / "x.md").write_text("", encoding="utf-8")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "y.md").write_text("", encoding="utf-8")
    assert sorted_files_by_extension(tmp_path) == ["x.md"]


def test_sorted_files_by_extension_no_ext(tmp_path):
    (tmp_path / "a").write_text("", encoding="utf-8")
    (tmp_path / "b").write_text("", encoding="utf-8")
    (tmp_path / "c.txt").write_text("", encoding="utf-8")
    assert sorted_files_by_extension(tmp_path) == ["a", "b", "c.txt"]


def test_sorted_files_by_extension_mixed(tmp_path):
    for name in ["z.py", "a.py", "b.txt", "a.txt", "m.md"]:
        (tmp_path / name).write_text("", encoding="utf-8")
    assert sorted_files_by_extension(tmp_path) == ["m.md", "a.py", "z.py", "a.txt", "b.txt"]


def test_find_file_found(tmp_path):
    (tmp_path / "a").mkdir()
    (tmp_path / "a" / "b").mkdir()
    target = tmp_path / "a" / "b" / "x.txt"
    target.write_text("hello\nworld\n", encoding="utf-8")
    found = find_file(tmp_path, "x.txt")
    assert found is not None
    assert os.path.basename(found) == "x.txt"


def test_find_file_not_found(tmp_path):
    (tmp_path / "a").mkdir()
    assert find_file(tmp_path, "nope.txt") is None


def test_read_first_lines_less_than_5(tmp_path):
    p = tmp_path / "t.txt"
    p.write_text("1\n2\n3\n", encoding="utf-8")
    assert read_first_lines(p, 5) == ["1", "2", "3"]


def test_read_first_lines_exact(tmp_path):
    p = tmp_path / "t.txt"
    p.write_text("a\nb\nc\nd\ne\nf\n", encoding="utf-8")
    assert read_first_lines(p, 5) == ["a", "b", "c", "d", "e"]


@pytest.mark.parametrize(
    "s, ok",
    [
        ("lara@mospolytech.ru", True),
        ("brian-23@mospolytech.ru", True),
        ("britts_54@mospolytech.ru", True),
        ("bad..name@site.ru", False),
        ("noatsymbol.ru", False),
        ("name@site.toolong", False),
    ],
)
def test_email_fun(s, ok):
    assert email_fun(s) is ok


def test_filter_mail_keeps_only_valid():
    emails = ["a@b.ru", "bad@b.ruru", "x_y@site.com", "@site.ru"]
    assert filter_mail(emails) == ["a@b.ru", "x_y@site.com"]


def test_email_validation_script_output(tmp_path):
    script = tmp_path / "email_validation.py"
    script.write_text(open("email_validation.py", encoding="utf-8").read(), encoding="utf-8")
    inp = "3\nlara@mospolytech.ru\nbad@site.toolong\nbrian-23@mospolytech.ru\n"
    code, out, err = run_script(script, input_text=inp, cwd=tmp_path)
    assert code == 0
    assert err == ""
    assert out == "['brian-23@mospolytech.ru', 'lara@mospolytech.ru']"


@pytest.mark.parametrize(
    "n, seq",
    [
        (1, [0]),
        (2, [0, 1]),
        (5, [0, 1, 1, 2, 3]),
        (10, [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]),
    ],
)
def test_fibonacci(n, seq):
    assert fibonacci(n) == seq


def test_fibonacci_cubes_script(tmp_path):
    script = tmp_path / "fibonacci.py"
    script.write_text(open("fibonacci.py", encoding="utf-8").read(), encoding="utf-8")
    code, out, err = run_script(script, input_text="5\n", cwd=tmp_path)
    assert code == 0
    assert err == ""
    assert out == "[0, 1, 1, 8, 27]"


@pytest.mark.parametrize(
    "scores, expected",
    [
        ([(1, 2, 3)], (1, 2, 3)),
        ([(10, 20), (30, 40)], (20, 30)),
        ([(0, 100), (100, 0), (50, 50)], (50, 50)),
        ([(90, 91, 92), (90, 91, 92)], (90, 91, 92)),
        ([(89, 90, 78, 93, 80), (90, 91, 85, 88, 86), (91, 92, 83, 89, 90.5)], (90.0, 91.0, 82.0, 90.0, 85.5)),
    ],
)
def test_compute_average_scores(scores, expected):
    res = compute_average_scores(scores)
    assert len(res) == len(expected)
    for a, b in zip(res, expected):
        assert a == pytest.approx(b)


def test_plane_angle_orthogonal():
    a = Point(0, 0, 1)
    b = Point(0, 0, 0)
    c = Point(1, 0, 0)
    d = Point(1, 1, 0)
    ang = plane_angle(a, b, c, d)
    assert ang == pytest.approx(90.0)


def test_plane_angle_same_plane():
    a = Point(0, 0, 0)
    b = Point(1, 0, 0)
    c = Point(0, 1, 0)
    d = Point(2, 2, 0)
    ang = plane_angle(a, b, c, d)
    assert ang == pytest.approx(0.0)


def test_plane_angle_straight_180():
    a = Point(0, 0, 0)
    b = Point(1, 0, 0)
    c = Point(0, 1, 0)
    d = Point(-1, -1, 0)
    ang = plane_angle(a, b, c, d)
    assert ang == pytest.approx(0.0)


def test_plane_angle_symmetry():
    a = Point(0, 0, 1)
    b = Point(0, 0, 0)
    c = Point(1, 0, 0)
    d = Point(1, -1, 0)
    ang1 = plane_angle(a, b, c, d)
    ang2 = plane_angle(d, c, b, a)
    assert ang1 == pytest.approx(ang2)


@pytest.mark.parametrize(
    "raw, formatted",
    [
        ("07895462130", "+7 (789) 546-21-30"),
        ("89875641230", "+7 (987) 564-12-30"),
        ("9195969878", "+7 (919) 596-98-78"),
        ("+79195969878", "+7 (919) 596-98-78"),
    ],
)
def test_format_phone(raw, formatted):
    assert _format_phone(raw) == formatted


def test_sort_phone_output_order():
    nums = ["07895462130", "89875641230", "9195969878"]
    res = sort_phone(nums)
    assert res == [
        "+7 (789) 546-21-30",
        "+7 (919) 596-98-78",
        "+7 (987) 564-12-30",
    ]


def test_people_name_format_mr():
    assert name_format([["Mike", "Thomson", "20", "M"]]) == ["Mr. Mike Thomson"]


def test_people_name_format_ms():
    assert name_format([["Andria", "Bustle", "30", "F"]]) == ["Ms. Andria Bustle"]


def test_complex_add_sub_mul_div_and_mod():
    c = Complex(2, 1)
    d = Complex(5, 6)
    assert str(c + d) == "7.00+7.00i"
    assert str(c - d) == "-3.00-5.00i"
    assert str(c * d) == "4.00+17.00i"
    assert str(c / d) == "0.26-0.11i"
    assert str(c.mod()) == "2.24+0.00i"
    assert str(d.mod()) == "7.81+0.00i"


def test_complex_zero_imag_format():
    z = Complex(3, 0)
    assert str(z) == "3.00+0.00i"


def test_complex_zero_real_format():
    z = Complex(0, -2)
    assert str(z) == "0.00-2.00i"


def test_complex_div_by_self_is_one():
    z = Complex(3, -4)
    one = z / z
    assert str(one) == "1.00+0.00i"


def test_circle_square_mk_reasonable_accuracy():
    random.seed(0)
    r = 3.0
    s = circle_square_mk(r, 5000)
    true_s = math.pi * r * r
    assert abs(s - true_s) / true_s < 0.15


def test_circle_square_mk_scales_with_r2():
    random.seed(1)
    s1 = circle_square_mk(2.0, 4000)
    random.seed(1)
    s2 = circle_square_mk(4.0, 4000)
    assert s2 / s1 == pytest.approx(4.0, rel=0.25)

def test_person_lister_sorts_by_age():
    people = [
        ["John", "A", "40", "M"],
        ["Alice", "B", "20", "F"],
        ["Bob", "C", "30", "M"],
    ]

    result = name_format(people)

    assert result == [
        "Ms. Alice B",
        "Mr. Bob C",
        "Mr. John A",
    ]

def test_function_logger_writes_log(tmp_path: Path):
    log_path = tmp_path / "log.txt"
    print(log_path)
    def add(a, b):
        return a + b

    wrapped = function_logger(str(log_path))(add)

    result = wrapped(2, 3)

    assert result == 5
    text = log_path.read_text(encoding="utf-8")

    assert "add" in text
    assert "(2, 3)" in text
    assert "\n5\n" in text