# Unit tests
# From schedule.schedule_class import CreateSchedule

def test_add_course():

    myschedule1 = Courseuler("first_choice")

    myschedule1.add_course(
        "SDS", 210, "Intro to Stats",
        "MWF", "9:25", "10:40", "Bass 002")

    assert len(myschedule1.schedule_df) == 1
    assert myschedule1.schedule_df.loc[0, "Location"] == "Bass 002"


def test_remove_course():

    myschedule2 = Courseuler("second_choice")

    myschedule2.add_course(
        "SDS", 210, "Intro to Stats",
        "MWF", "9:25", "10:40", "Bass 002")

    myschedule2.add_course(
        "BIO", 314, "Advanced Microscopy",
        "F", "1:10", "4:00", "Sabin-Reed 408")

    myschedule2.remove_course("SDS210")

    assert len(myschedule2.schedule_df) == 1
    assert myschedule2.schedule_df.iloc[0]["Code"] == "BIO314"


def test_schedule_conflict():

    myschedule3 = Courseuler("conflict_test")

    myschedule3.add_course(
        "SDS", 210, "Intro to Stats",
        "MWF", "9:25", "10:40", "Bass 002")

    result = myschedule3.add_course(
        "BIO", 314, "Advanced Microscopy",
        "M", "10:00", "11:00", "Ford 122")

    assert isinstance(result, tuple)


def test_schedule_calendar():

    myschedule4 = Courseuler("calendar_test")

    myschedule4.add_course(
        "SDS", 210, "Intro to Stats",
        "MWF", "9:25", "10:40", "Bass 002")

    fig, ax = myschedule4.schedule_calendar()

    assert len(ax.patches) == 3

    plt.close(fig)


# Run all tests
test_add_course()
test_remove_course()
test_schedule_conflict()
test_schedule_calendar()

print("All tests passed!")