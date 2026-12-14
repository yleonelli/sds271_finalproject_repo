
# Course Name
class Course:
    """
    Represents an individual Smith College course.
    """

    def __init__(
        self,
        code,
        name,
        credits,
        majors=None,
        sds_requirement=None,
        advisor_approved=False
    ):
        """
        Information about a course.
            ---
        Parameters
            code: str 
                The course code
            name: str
                Name of the course
            credits: int
                Number of credits for the course
            majors: list or None
                Majors this course counts toward, ex: ["SDS", "Neuroscience"]
            sds_requirement: bool or None
                SDS requirement category, if applicable
            advisor_approved: bool
                Whether course is approved by advisor, used for the application domain requirement. Default is False.
            ---
        Returns: None
        """
        assert type(code) is str
        assert type(name) is str
        assert type(credits) is int
        assert isinstance(majors, (list, type(None)))
        assert isinstance(sds_requirement, (str, type(None)))
        assert type(advisor_approved) is bool
        
        self.code = code.upper()
        self.name = name
        
        if credits < 0:
            raise ValueError("Credits cannot be negative.")
        self.credits = credits

        self.majors = majors if majors else []
        self.sds_requirement = sds_requirement
        self.advisor_approved = advisor_approved
        

    def __str__(self):
        """Returns a readable description of the course."""
        return f"{self.code}: {self.name} ({self.credits} credits)"

# Checks graduation requirements for major and credits outside of major
class GraduationRequirements:
    """
    Tracks a student's progress toward graduating from Smith College, including the SDS major.
    """

    # -----------------------------------------
    # SMITH COLLEGE GRADUATION REQUIREMENTS
    # -----------------------------------------

    TOTAL_CREDITS = 128
    MIN_MAJOR_CREDITS = 36
    OUTSIDE_MAJOR_CREDITS = 64
    MIN_GPA = 2.0

    # -----------------------------------------
    # SDS MAJOR REQUIREMENTS
    # -----------------------------------------

    # Five foundations and core courses
    SDS_FOUNDATIONS = {
        "CSC 110": ["CSC 110", "CSC 120"],
        "SDS 192": ["SDS 192"],
        "MTH 211": ["MTH 211"],
        "SDS 210": [
            "SDS 210",
            "ECO 220",
            "GOV 203",
            "PSY 201",
            "SOC 204"
        ],
        "SDS 291": ["SDS 291"]
    }

    # One programming depth course
    SDS_PROGRAMMING = [
        "SDS 270",
        "SDS 271",
        "CSC 210",
        "CSC 294"
    ]

    # One statistics depth course
    SDS_STATISTICS = [
        "SDS 290",
        "SDS 293",
        "MTH 320",
        "SDS 320",
        "SDS 390"
    ]

    # One data in context course
    SDS_DATA_CONTEXT = [
        "SDS 109",
        "CSC 109",
        "FYS 189",
        "SDS 231",
        "CSC 235",
        "SDS 235",
        "SDS 236",
        "SDS 237",
        "SDS 238",
        "SDS 239"
    ]

    # One application domain course
    # Requires approval from the SDS major advisor

    # One capstone course
    SDS_CAPSTONE = ["SDS 410"]

    def __init__(
        self,
        student_name,
        majors,
        cumulative_gpa=None,
        writing_intensive_completed=None,
        residence_semesters=None,
        residence_credits=None,
        junior_senior_residence_semesters=None
    ):
        """
        Initializing a student.
            ---
        Parameters
            student_name: str
                Student's name
            majors: list
                Student's majors
            cumulative_gpa: float or None
                Student's cumulative GPA
            writing_intensive_completed: bool or None
                If student has completed writing intensive requirement yet
            residence_semesters: int or None
                Number of semesters student has been at Smith
            residence_credits: int or None
                Number of credits student has earned at Smith
            junior_senior_residence_semesters: int or None
                Number of semesters student has been at Smith in their junior and senior year.
            ---
        Returns: None
        """

        assert type(student_name) is str
        assert isinstance(majors, list)
        assert cumulative_gpa is None or isinstance(cumulative_gpa, float)
        assert writing_intensive_completed is None or isinstance(writing_intensive_completed, bool)
        assert residence_semesters is None or isinstance(residence_semesters, int)
        assert residence_credits is None or isinstance(residence_credits, int)
        assert junior_senior_residence_semesters is None or isinstance(junior_senior_residence_semesters, int)
        
        self.student_name = student_name
        self.majors = majors
        self.courses = []

        # Additional graduation requirements
        self.cumulative_gpa = cumulative_gpa
        self.writing_intensive_completed = writing_intensive_completed
        self.residence_semesters = residence_semesters
        self.residence_credits = residence_credits
        self.junior_senior_residence_semesters = (
            junior_senior_residence_semesters
        )

    def add_course(self, course):
        """
        Adding a course to user's course record.
            ---
        Parameters
            course: Class
                course from the Course class
            ---
        Returns: None
        """

        if not isinstance(course, Course):
            raise TypeError("Please provide a Course object.")

        if course.credits < 0:
            raise ValueError("Credits cannot be negative.")

        if any(c.code == course.code for c in self.courses):
            raise ValueError("This course has already been added.")

        for major in course.majors:
            if major not in self.majors:
                raise ValueError(
                    f"{major} is not one of the student's majors."
                )

        self.courses.append(course)

        print(f"{course.code} successfully added!")

    def remove_course(self, course_code):
        """
        Removing a course from user's course record if course code matches with a course on the record.
            ---
        Parameters
            course_code: str
                Code of the course
            ---
        Returns: None
        """
        assert type(course_code) is str
        
        course_code = course_code.upper()

        for course in self.courses:
            if course.code == course_code:
                self.courses.remove(course)
                print(f"{course_code} successfully removed!")
                return

        print("Course not found.")

    # -----------------------------------------
    # GENERAL CREDIT CALCULATIONS
    # -----------------------------------------

    def total_credits(self):
        """
        Sums up the total number of credits for a student.
            ---
        Parameters: None
            ---
        Returns: int
            Total number of credits
        """
        return sum(
            course.credits for course in self.courses
        )

    def credits_inside_major(self, major):
        """
        Sums up the total credits for courses inside the specified major
            ---
        Parameters
            major: str
                Major of the student for the credits you want to sum up
            ---
        Returns: int
            Total credits inside the specified major
        """
        assert type(major) is str
        
        return sum(
            course.credits
            for course in self.courses
            if major in course.majors
        )

    def credits_outside_major(self, major):
        """
        Sums up the total credits for courses outside the specified major
            ---
        Parameters
            major: str
                Major of the student for the credits you want to sum up
            ---
        Returns: int
            Total credits outside the specified major
        """
        assert type(major) is str
        return sum(
            course.credits
            for course in self.courses
            if major not in course.majors
        )

    # -----------------------------------------
    # CHECKING SDS MAJOR REQUIREMENTS
    # -----------------------------------------

    def check_sds_requirements(self):
        """
        Checks if courses fulfil SDS major course requirements. Only counts Smith courses explicitly assigned to an SDS requirement category
        on the SDS page of the Smith website.
            ---
        Parameters: None
            ---
        Returns
             completed: dictionary
                 Dictionary of completed SDS requirements
             missing: dictionary
                 Dictionary of missing SDS reuirements
             course_count: int
                 Number of courses that fulfil SDS major requirements
             sds100: bool
                 If SDS 100 requirement has been fulfilled
             complete: bool
                 If there are no missing requirements and over 10 taken SDS courses
        """

        completed = {}
        missing = {}

        def find_course(codes, category):
            return [
                c for c in self.courses
                if c.code in codes
                and c.sds_requirement == category
            ]

        # 1. Foundations
        for requirement, options in self.SDS_FOUNDATIONS.items():

            found = find_course(options, "foundations")

            if found:
                completed[requirement] = found[0].code
            else:
                missing[requirement] = options

        # 2. Programming depth
        found = find_course(
            self.SDS_PROGRAMMING,
            "programming"
        )

        if found:
            completed["Programming depth"] = found[0].code
        else:
            missing["Programming depth"] = self.SDS_PROGRAMMING

        # 3. Statistics depth
        found = find_course(
            self.SDS_STATISTICS,
            "statistics"
        )

        if found:
            completed["Statistics depth"] = found[0].code
        else:
            missing["Statistics depth"] = self.SDS_STATISTICS

        # 4. Data in context
        found = find_course(
            self.SDS_DATA_CONTEXT,
            "data_context"
        )

        if found:
            completed["Data in context"] = found[0].code
        else:
            missing["Data in context"] = self.SDS_DATA_CONTEXT

        # 5. Application domain
        found = [
            c for c in self.courses
            if c.sds_requirement == "application_domain"
            and c.advisor_approved
        ]

        if found:
            completed["Application domain"] = found[0].code
        else:
            missing["Application domain"] = (
                "Advisor-approved course required"
            )

        # 6. Capstone
        found = find_course(
            self.SDS_CAPSTONE,
            "capstone"
        )

        if found:
            completed["Capstone"] = found[0].code
        else:
            missing["Capstone"] = self.SDS_CAPSTONE

        # 7. SDS 100 (additional requirement)
        sds100 = any(
            c.code == "SDS 100"
            for c in self.courses
        )

        if not sds100:
            missing["SDS 100"] = ["SDS 100"]

        # 8. Ten required SDS courses
        # SDS 100 does NOT count toward these ten.

        required_categories = {
            "foundations",
            "programming",
            "statistics",
            "data_context",
            "application_domain",
            "capstone"
        }

        sds_courses = [
            c for c in self.courses
            if c.sds_requirement in required_categories
            or c.sds_requirement == "elective"
        ]

        # Count each course only once
        unique_sds_courses = {
            c.code: c for c in sds_courses
        }

        course_count = len(unique_sds_courses)

        if course_count < 10:
            missing["SDS course total"] = (
                f"{10 - course_count} more SDS course(s) needed"
            )

        return {
            "completed": completed,
            "missing": missing,
            "course_count": course_count,
            "sds100": sds100,
            "complete": (
                len(missing) == 0
                and course_count >= 10
            )
        }

    # -----------------------------------------
    # CHECKING GENERAL GRADUATION REQUIREMENTS
    # -----------------------------------------

    def check_graduation_requirements(self):
        """
        Checks if fulfilled graduation requirements.
            ---
        Parameters: None
            ---
        Returns
             results: dictionary
                 Shows boolean for each requirement: if student has 128 total credits, 36 credits inside their major, 64 credits
                 outside their major, above a 2.0 cumulative GPA, taken a writing-intensive course, been at Smith for at least 4 semesters,
                 has at least 64 credits at Smith, and has been at Smith for at least 2 semesters in their junior and senior years
        """

        results = {}

        total = self.total_credits()

        # Total credits
        results["128 total credits"] = total >= 128

        # Minimum credits in each major
        for major in self.majors:

            results[
                f"36 credits in {major}"
            ] = (
                self.credits_inside_major(major) >= 36
            )

            # 64-credit rule
            results[
                f"64 credits outside {major}"
            ] = (
                self.credits_outside_major(major) >= 64
            )

        # Minimum GPA
        if self.cumulative_gpa is not None:

            results["2.0 cumulative GPA"] = (
                self.cumulative_gpa >= self.MIN_GPA
            )

        # Writing-intensive course
        if self.writing_intensive_completed is not None:

            results["Writing-intensive course"] = (
                self.writing_intensive_completed
            )

        # Academic residence
        if self.residence_semesters is not None:

            results["4 semesters in residence"] = (
                self.residence_semesters >= 4
            )

        if self.residence_credits is not None:

            results["64 residence credits"] = (
                self.residence_credits >= 64
            )

        if self.junior_senior_residence_semesters is not None:

            results["2 junior/senior residence semesters"] = (
                self.junior_senior_residence_semesters >= 2
            )

        return results

    # -----------------------------------------
    # COMPLETE GRADUATION PROGRESS REPORT
    # -----------------------------------------

    def graduation_report(self):
        """
        Prints a graduation report of total credits earned and remaining out of 128, major credit requirements, SDS major requirements met and unmet,
        and general graduation requirements met and unmet
            ---
        Parameters: None
            ---
        Returns: None
        """

        total = self.total_credits()

        print("\n" + "=" * 55)
        print("          SMITH COLLEGE GRADUATION REPORT")
        print("=" * 55)

        print(f"\nStudent: {self.student_name}")
        print(f"Majors: {', '.join(self.majors)}")

        # General credits
        print("\n--- TOTAL CREDITS ---")

        print(f"Credits earned: {total}/128")
        print(f"Credits remaining: {max(0, 128-total)}")

        # Major credit requirements
        print("\n--- MAJOR CREDIT REQUIREMENTS ---")

        for major in self.majors:

            inside = self.credits_inside_major(major)
            outside = self.credits_outside_major(major)

            print(f"\n{major}:")

            print(
                f"  Credits inside major: {inside}/36 minimum"
            )

            print(
                f"  Credits outside major: {outside}/64 minimum"
            )

        # SDS requirements
        if "SDS" in self.majors:

            print("\n--- SDS MAJOR REQUIREMENTS ---")

            sds = self.check_sds_requirements()

            print(
                f"SDS courses completed: "
                f"{sds['course_count']}/10"
            )

            print(
                f"SDS 100 completed: {sds['sds100']}"
            )

            print("\nCompleted requirements:")

            if sds["completed"]:

                for requirement, course in sds["completed"].items():

                    print(f"  [X] {requirement}: {course}")

            print("\nOutstanding requirements:")

            if sds["missing"]:

                for requirement, details in sds["missing"].items():

                    print(f"  [ ] {requirement}: {details}")

            else:

                print("  All SDS requirements fulfilled!")

        # Additional graduation requirements
        print("\n--- GENERAL GRADUATION REQUIREMENTS ---")

        results = self.check_graduation_requirements()

        for requirement, satisfied in results.items():

            status = "[X]" if satisfied else "[ ]"

            print(f"{status} {requirement}")

        # Final assessment
        print("\n--- OVERALL PROGRESS ---")

        all_general = all(results.values())

        all_sds = (
            self.check_sds_requirements()["complete"]
            if "SDS" in self.majors
            else True
        )

        if all_general and all_sds:

            print("All tracked graduation requirements satisfied!")

        else:

            print("Some graduation requirements are still outstanding.")

        print("=" * 55)


# Initialize student
student = GraduationRequirements(
    student_name="Gillian",
    majors=["SDS", "NSC"],
    cumulative_gpa=3.78,
    writing_intensive_completed=True,
    residence_semesters=2,
    residence_credits=33,
    junior_senior_residence_semesters=0
)

# Add completed courses

student.add_course(
    Course(
        "CSC 110",
        "Introduction to Computer Science",
        4,
        majors=["SDS"],
        sds_requirement="foundations"
    )
)

student.add_course(
    Course(
        "SDS 100",
        "Stats Lab",
        1,
        majors=["SDS"],
        sds_requirement="foundations"
    )
)

student.add_course(
    Course(
        "SDS 192",
        "Introduction to Data Science",
        4,
        majors=["SDS"],
        sds_requirement="foundations"
    )
)

student.add_course(
    Course(
        "SDS 210",
        "Intro to Stats",
        4,
        majors=["SDS"],
        sds_requirement="foundations"
    )
)

student.add_course(
    Course(
        "NSC 210",
        "Fundamentals in Neuroscience",
        4,
        majors=["NSC"]
    )
)

student.add_course(
    Course(
        "CHM 111",
        "General Chemistry",
        4,
        majors=["NSC"]
    )
)

student.add_course(
    Course(
        "WRT 118",
        "The Art of the Steal",
        4
    )
)

student.add_course(
    Course(
        "REL 118",
        "The Study of Buddhism",
        4
    )
)

student.add_course(
    Course(
        "SDS 271",
        "Programming with Python",
        4,
        majors=["SDS"],
        sds_requirement="programming"
    )
)



# Generate report
student.graduation_report()