from tracemalloc import start

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from datetime import datetime


# Class for creating a saved schedule

class Courseuler:
    """
    Creating a saved schedule where user can add courses, remove courses, show schedule as a dataframe, and show schedule as a weekly calendar."
    """
    def __init__(self, name):
        """
        Allows user to name their schedule, creates empty dataframe with labeled columns
            ---
        Parameter
            name: str
                Name of user's schedule
            ---
        Returns: None
        """

        assert type(name) is str, "Error: name should be a string"

        self.name = name

        self.schedule_df = pd.DataFrame(
            columns=[
                "Code", "Name", "Days", "Start",
                "End", "Location", "Credits"])

    def add_course(self, department_abbreviation, course_number,
                   course_name, course_day, course_start,
                   course_end, location, credit_number=4):
        """
        Adds a course to the schedule if the course is not already on there or if the course does not overlap in time with existing courses.
            ---
        Parameters
            department_abbreviation: str
                Department of the course in abbreviation form, length of 3 letter
                Ex: "SDS" for SDS271
            course_number: int
                Course number, which is a 3 character integer
                Ex: 271 for SDS271
            course_name: str
                Name of the course
                Ex: "Programming with Python" for SDS271
            course_day: str
                Meeting days of the course (M for Monday, T for Tuesday, W for Wednesday, R for Thursday, F for Friday,
                entered as uppercase characters with no spaces
                Ex: "MW" for SDS271
            course_start: str
                Time of the start of the course, entered as a string with a colon seperating the hour and minutes
                Ex: "9:25" for SDS271
            course_end: str
                Time of end of the course, entered as a string with a colon seperating the hour and minutes
                Ex: "10:40" for SDS271
            location: str
                Location  of course
                Ex: "Bass 002" for SDS271
            credit_number: int
                Number of credits the course is, defaults as 4 credits
            ---
        Returns
            schedule_df: df
                Dataframe of the course schedule, with the new course added as the last row of the schedule
        """

        assert len(department_abbreviation) == 3 and type(department_abbreviation) is str
        assert type(course_number) is int
        assert type(course_name) is str
        assert type(course_start) is str
        assert type(course_end) is str
        assert type(location) is str
        assert type(credit_number) is int

        # Check for valid meeting days
        valid_days = "MTWRF"

        for day in course_day:
            if day not in valid_days:
                return "Error: course_day should only have M, T, W, R, F"

        # Create course code
        course_code = department_abbreviation + str(course_number)

        # Convert time strings into datetime objects
        start_time = datetime.strptime(
            course_start, "%H:%M"
        ).time()

        end_time = datetime.strptime(
            course_end, "%H:%M"
        ).time()

        if start_time >= end_time:
            return "Error: End time must be after start time."

        # Check for duplicate courses and scheduling conflicts
        for i in range(len(self.schedule_df)):

            existing_course = self.schedule_df.iloc[i]

            if existing_course["Code"] == course_code:
                return (
                    f"Error: {course_code} is already in the "
                    "saved schedule.",
                    self.schedule_df)

            # Check whether the courses meet on the same day
            for day in course_day:

                if day in existing_course["Days"]:

                    # Check whether their meeting times overlap
                    if (
                        start_time < existing_course["End"]
                        and existing_course["Start"] < end_time):
                        return (
                            f"Error: {existing_course['Code']} "
                            f"overlaps with {course_code}.",
                            self.schedule_df)

        # Add course, including its classroom location
        self.schedule_df.loc[len(self.schedule_df)] = [
            course_code,
            course_name,
            course_day,
            start_time,
            end_time,
            location,
            credit_number]

        return self.schedule_df

    def remove_course(self, course_code):
        """ 
        Removes a course from the schedule. If the course doesn't exist in the schedule, does not change schedule.
            ---
        Parameters
            course_code: str
                Course idenitifier code
                Ex: "SDS210", "MTH211", "BIO314"
            ---
        Returns
            schedule_df: df
                Dataframe of the course schedule 
        """

        assert type(course_code) is str, "Error: course_code should be a string."

        self.schedule_df = (
            self.schedule_df[
                self.schedule_df["Code"] != course_code
            ].reset_index(drop=True))

        return self.schedule_df

    def show_schedule(self):
        """ 
        Shows the existing schedule as a dataframe
            ---
        Parameters
            None
            ---
        Returns
            schedule_df: df
                Dataframe of the course schedule
        """

        return self.schedule_df

    def schedule_calendar(self, save_as=None):
        """
        Creates a weekly visual calendar using Matplotlib.

        Parameters:
            save_as: str, optional
                Filename for saving the calendar as PNG or PDF.

        Returns:
            fig, ax: Matplotlib figure and axes.
        """

        fig, ax = plt.subplots(figsize=(12, 8))

        # Assign each weekday a horizontal position
        day_positions = {
            "M": 0,
            "T": 1,
            "W": 2,
            "R": 3,
            "F": 4}

        day_names = [
            "Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday"]

        # Convert datetime.time into decimal hours
        def time_to_decimal(time):
            return time.hour + time.minute / 60

        # Draw each course
        for _, course in self.schedule_df.iterrows():
            start = time_to_decimal(course["Start"])
            end = time_to_decimal(course["End"])
            height = end - start

            # Ensure each course's meeting days are read correctly
            for day in str(course["Days"]).strip():
                if day not in day_positions:
                    raise ValueError(f"Invalid weekday: {day}")

                x = day_positions[day]

                # Draw the class rectangle
                rectangle = patches.Rectangle(
                    (x + 0.05, start),
                    0.90,
                    height,
                    facecolor="lightsteelblue",
                    edgecolor="black")

                ax.add_patch(rectangle)

                # Display course information and location
                ax.text(
                    x + 0.5,
                    start + height / 2,
                    f"{course['Code']}\n"
                    f"{course['Name']}\n"
                    f"{course['Location']}",
                    ha="center",
                    va="center",
                    fontsize=8,
                    wrap=True)

        # Configure horizontal axis
        ax.set_xlim(0, len(day_names))

        ax.set_xticks([
            i + 0.5 for i in range(len(day_names))])

        ax.set_xticklabels(day_names)

        # Configure vertical axis
        ax.set_ylim(17, 8)

        ax.set_yticks(range(8, 18))

        ax.set_yticklabels([
            f"{hour % 12 or 12} "
            f"{'AM' if hour < 12 else 'PM'}"
            for hour in range(8, 18)])

        # Format calendar
        ax.set_title(
            f"{self.name} Class Schedule",
            fontsize=14)

        ax.set_ylabel("Time")

        ax.grid(
            axis="y",
            linestyle="--",
            alpha=0.5)

        ax.set_axisbelow(True)

        plt.tight_layout()

        # Save calendar if filename is provided
        if save_as is not None:
            fig.savefig(
                save_as,
                dpi=300,
                bbox_inches="tight")

        plt.show()

        return fig, ax