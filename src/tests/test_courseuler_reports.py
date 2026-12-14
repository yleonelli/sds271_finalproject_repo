# Unit Tests


import pytest

from src.courseuler_reports import Course, GraduationRequirements


@pytest.fixture
def student():
    return GraduationRequirements(
        student_name="Test Student",
        majors=["SDS", "NSC"],
        cumulative_gpa=3.5,
        writing_intensive_completed=True,
        residence_semesters=4,
        residence_credits=64,
        junior_senior_residence_semesters=2,
    )


def course(
    code="SDS 192",
    name="Introduction to Data Science",
    credits=4,
    majors=None,
    sds_requirement="foundations",
    advisor_approved=False,
):
    return Course(
        code=code,
        name=name,
        credits=credits,
        majors=["SDS"] if majors is None else majors,
        sds_requirement=sds_requirement,
        advisor_approved=advisor_approved,
    )



# Course

def test_course_accepts_list_of_majors():
    c = course(majors=["SDS", "NSC"])
    assert c.majors == ["SDS", "NSC"]


def test_course_normalizes_code_to_uppercase():
    c = course(code="sds 192")
    assert c.code == "SDS 192"


def test_course_stores_sds_requirement_category():
    c = course(sds_requirement="programming")
    assert c.sds_requirement == "programming"


def test_course_default_majors_and_requirement():
    c = Course("BIO 150", "Biology", 4)
    assert c.majors == []
    assert c.sds_requirement is None
    assert c.advisor_approved is False


def test_course_rejects_negative_credits():
    with pytest.raises(ValueError):
        Course("SDS 192", "Data Science", -4)


def test_course_string_representation():
    c = course()
    assert "SDS 192" in str(c)



# GraduationRequirements initialization

def test_student_accepts_multiple_majors():
    s = GraduationRequirements("Test Student", ["SDS", "NSC"])
    assert s.majors == ["SDS", "NSC"]


def test_student_accepts_missing_optional_information():
    s = GraduationRequirements("Test Student", ["SDS"])
    assert s.cumulative_gpa is None
    assert s.writing_intensive_completed is None

def test_application_domain_requires_advisor_approval(student):
    student.add_course(
        course(
            code="PSY 201",
            majors=["SDS"],
            sds_requirement="application_domain",
            advisor_approved=False,
        )
    )
    assert "Application domain" in student.check_sds_requirements()["missing"]


def test_advisor_approved_application_domain_is_counted(student):
    student.add_course(
        course(
            code="PSY 201",
            majors=["SDS"],
            sds_requirement="application_domain",
            advisor_approved=True,
        )
    )
    result = student.check_sds_requirements()
    assert result["completed"]["Application domain"] == "PSY 201"


def test_sds_100_is_tracked_separately(student):
    student.add_course(
        course(code="SDS 100", sds_requirement=None)
    )
    result = student.check_sds_requirements()
    assert result["sds100"] is True


def test_sds_course_count_counts_unique_courses(student):
    student.add_course(
        course(code="SDS 192", sds_requirement="foundations")
    )
    result = student.check_sds_requirements()
    assert result["course_count"] == 1



# General graduation requirements

def test_general_graduation_checks_met_thresholds():
    s = GraduationRequirements(
        "Graduate",
        ["SDS"],
        cumulative_gpa=3.0,
        writing_intensive_completed=True,
        residence_semesters=4,
        residence_credits=64,
        junior_senior_residence_semesters=2,
    )

    # 36 credits in SDS and 92 credits outside SDS.
    for i in range(9):
        s.add_course(
            course(
                code=f"SDS {200 + i}",
                credits=4,
                majors=["SDS"],
                sds_requirement="elective",
            )
        )

    for i in range(23):
        s.add_course(
            course(
                code=f"BIO {100 + i}",
                credits=4,
                majors=[],
                sds_requirement=None,
            )
        )

    result = s.check_graduation_requirements()
    assert result["128 total credits"] is True
    assert result["36 credits in SDS"] is True
    assert result["64 credits outside SDS"] is True
    assert result["2.0 cumulative GPA"] is True
    assert result["Writing-intensive course"] is True


def test_graduation_report_contains_student_and_progress(student, capsys):
    student.graduation_report()
    output = capsys.readouterr().out
    assert "SMITH COLLEGE GRADUATION REPORT" in output
    assert "Test Student" in output
    assert "OVERALL PROGRESS" in output