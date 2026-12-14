# Unit tests

import pytest
import matplotlib.pyplot as plt

from src.sds271_courseuler import Courseuler


def test_add_course():

    myschedule1 = Courseuler("first_choice")

    myschedule1.add_course(
        "SDS", 210, "Intro to Stats",
        "MWF", "9:25", "10:40", "Bass 002"
    )

    assert len(myschedule1.schedule_df) == 1
    assert myschedule1.schedule_df.loc[0, "Location"] == "Bass 002"
    assert myschedule1.schedule_df.loc[0, "Code"] == "SDS210"


def test_remove_course():

    myschedule2 = Courseuler("second_choice")

    myschedule2.add_course(
        "SDS", 210, "Intro to Stats",
        "MWF", "9:25", "10:40", "Bass 002"
    )

    myschedule2.add_course(
        "BIO", 314, "Advanced Microscopy",
        "F", "1:10", "4:00", "Sabin-Reed 408"
    )

    myschedule2.remove_course("SDS210")

    assert len(myschedule2.schedule_df) == 1
    assert myschedule2.schedule_df.iloc[0]["Code"] == "BIO314"


def test_schedule_conflict():

    myschedule3 = Courseuler("conflict_test")

    myschedule3.add_course(
        "SDS", 210, "Intro to Stats",
        "MWF", "9:25", "10:40", "Bass 002"
    )

    result = myschedule3.add_course(
        "BIO", 314, "Advanced Microscopy",
        "M", "10:00", "11:00", "Ford 122"
    )

    assert isinstance(result, tuple)
    assert len(myschedule3.schedule_df) == 1


def test_schedule_calendar():

    myschedule4 = Courseuler("calendar_test")

    myschedule4.add_course(
        "SDS", 210, "Intro to Stats",
        "MWF", "9:25", "10:40", "Bass 002"
    )

    fig, ax = myschedule4.schedule_calendar()

    assert len(ax.patches) == 3

    plt.close(fig)


def test_invalid_time():

    myschedule5 = Courseuler("invalid_time")

    with pytest.raises(ValueError):
        myschedule5.add_course(
            "SDS", 210, "Intro to Stats",
            "MWF", "invalid", "10:40", "Bass 002"
        )


def test_back_to_back_classes():

    myschedule6 = Courseuler("back_to_back")

    myschedule6.add_course(
        "SDS", 210, "Intro to Stats",
        "M", "9:25", "10:40", "Bass 002"
    )

    myschedule6.add_course(
        "BIO", 314, "Advanced Microscopy",
        "M", "10:40", "11:40", "Ford 122"
    )

    assert len(myschedule6.schedule_df) == 2


def test_remove_nonexistent_course():

    myschedule7 = Courseuler("remove_test")

    myschedule7.add_course(
        "SDS", 210, "Intro to Stats",
        "MWF", "9:25", "10:40", "Bass 002"
    )

    myschedule7.remove_course("BIO314")

    assert len(myschedule7.schedule_df) == 1


def test_empty_schedule_calendar():

    myschedule8 = Courseuler("empty_schedule")

    fig, ax = myschedule8.schedule_calendar()

    assert len(ax.patches) == 0

    plt.close(fig)
