
"""Student Grade Tracker: calculate grades and generate reports."""

import csv


# =====================================
# 1. LOAD STUDENTS
# =====================================

def load_students(filepath):
    """Read student records from a CSV file."""

    try:
        with open(
            filepath,
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:

            reader = csv.DictReader(file)

            required = {
                "student_name",
                "math",
                "science",
                "english",
                "history"
            }

            if (
                not reader.fieldnames
                or not required.issubset(reader.fieldnames)
            ):
                print("Error: CSV is missing required columns.")
                print(
                    "Required: student_name,math,"
                    "science,english,history"
                )
                return []

            return list(reader)

    except FileNotFoundError:
        print(f"Error: Could not find '{filepath}'.")
        print(
            "Please put students.csv inside "
            "the 'data' folder and try again."
        )
        return []

    except (OSError, csv.Error) as error:
        print(f"Error: Could not read '{filepath}': {error}")
        return []


# =====================================
# 2. CALCULATE AVERAGE
# =====================================

def calculate_average(grades):
    """Calculate the average of valid grades."""

    valid_grades = []

    for grade in grades:

        # Skip missing grades
        if grade is None or str(grade).strip() == "":
            continue

        try:
            value = float(grade)

            # Accept grades between 0 and 100
            if 0 <= value <= 100:
                valid_grades.append(value)

        except (TypeError, ValueError):
            # Ignore invalid grade values
            continue

    # Return None if no valid grades exist
    if not valid_grades:
        return None

    average = sum(valid_grades) / len(valid_grades)

    return round(average, 1)


# =====================================
# 3. LETTER GRADE
# =====================================

def get_letter_grade(average):
    """Convert a numeric average to a letter grade."""

    if average is None:
        return "N/A"

    if average >= 90:
        return "A"

    if average >= 80:
        return "B"

    if average >= 70:
        return "C"

    if average >= 60:
        return "D"

    return "F"


# =====================================
# 4. GENERATE REPORT
# =====================================

def generate_report(students):
    """Generate individual and class statistics."""

    grade_distribution = {
        "A": 0,
        "B": 0,
        "C": 0,
        "D": 0,
        "F": 0,
        "N/A": 0
    }

    student_results = []

    for student in students:

        grades = [
            student.get("math", ""),
            student.get("science", ""),
            student.get("english", ""),
            student.get("history", "")
        ]

        average = calculate_average(grades)

        letter = get_letter_grade(average)

        result = {
            "name": student.get(
                "student_name",
                "Unknown"
            ),
            "average": average,
            "letter": letter
        }

        student_results.append(result)

        grade_distribution[letter] += 1

    # Exclude students with no valid grades
    averages = [
        student["average"]
        for student in student_results
        if student["average"] is not None
    ]

    if averages:
        class_average = round(
            sum(averages) / len(averages),
            1
        )

        highest_average = max(averages)
        lowest_average = min(averages)

    else:
        class_average = None
        highest_average = None
        lowest_average = None

    return {
        "total_students": len(students),
        "class_average": class_average,
        "highest_average": highest_average,
        "lowest_average": lowest_average,
        "grade_distribution": grade_distribution,
        "students": student_results
    }


# =====================================
# 5. WRITE REPORT
# =====================================

def write_report(report, filepath):
    """Write the summary to a text file."""

    try:
        with open(
            filepath,
            "w",
            encoding="utf-8"
        ) as file:

            file.write("STUDENT GRADE REPORT\n")
            file.write("====================\n")

            file.write(
                f"Total students: {report['total_students']}\n"
            )

            file.write(
                f"Class average: {report['class_average']}\n"
            )

            file.write(
                f"Highest average: {report['highest_average']}\n"
            )

            file.write(
                f"Lowest average: {report['lowest_average']}\n"
            )

            file.write("\nGrade Distribution:\n")

            for grade, count in report[
                "grade_distribution"
            ].items():

                file.write(
                    f"  {grade}: {count}\n"
                )

            file.write(
                "\nIndividual Student Results:\n"
            )

            for student in report["students"]:

                average = student["average"]

                if average is not None:
                    display_average = f"{average:.1f}"
                else:
                    display_average = "N/A"

                file.write(
                    f"  {student['name']:<22} "
                    f"{display_average:>5} "
                    f"({student['letter']})\n"
                )

    except OSError as error:
        print(
            f"Error: Could not save '{filepath}': {error}"
        )


# =====================================
# 6. MAIN FUNCTION
# =====================================

# The assignment's existing main() flow is preserved.

def main():
    print("Loading student data...")
    students = load_students("data/students.csv")
    print(f"Loaded {len(students)} students.")
    print("generate_report...")
    report = generate_report(students)
    print("\n--- Summary ---")
    print(f"Total students: {report['total_students']}")
    print(f"Class average: {report['class_average']}")
    print(f"Highest average: {report['highest_average']}")
    print(f"Lowest average: {report['lowest_average']}")
    print("\nGrade Distribution:")
    for grade, count in report["grade_distribution"].items():
        print(f" {grade}: {count}")
    valid_students = [student for student in report["students"] if student["average"] is not None]
    sorted_students = sorted(valid_students, key=lambda student: student["average"], reverse=True)
    top_five = sorted_students[:5]
    print("\nTop 5 syudents:")
    for student in top_five:
        print(f" {student['name']} {student['average']} ({student['letter']})")
    write_report(report, "grade_report.txt")
    print("Report written to grade_report,txt")


if __name__ == "__main__":
    main()
