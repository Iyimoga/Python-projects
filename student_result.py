def get_grade(score, institution_type):
    if institution_type == "primary" or institution_type == "secondary":
        if score >= 70:
            return "A"
        elif score >= 60:
            return "B"
        elif score >= 50:
            return "C"
        elif score >= 45:
            return "D"
        else:
            return "F"

    else:  # University, College, Polytechnic
        if score >= 70:
            return "A", 5.0
        elif score >= 60:
            return "B", 4.0
        elif score >= 50:
            return "C", 3.0
        elif score >= 45:
            return "D", 2.0
        elif score >= 40:
            return "E", 1.0
        else:
            return "F", 0.0


def get_student_data(institution_type):
    name = input("\nEnter student name: ")
    num_courses = int(input("Enter number of subjects/courses: "))
    
    courses = []
    total_units = 0
    total_weighted_points = 0

    for _ in range(num_courses):
        course_name = input("\nEnter course/subject name: ")
        score = float(input(f"Enter score for {course_name}: "))

        if institution_type in ["university", "polytechnic", "college"]:
            unit = int(input(f"Enter credit unit for {course_name}: "))
            grade, point = get_grade(score, institution_type)
            weighted_point = point * unit
            total_units += unit
            total_weighted_points += weighted_point
        else:
            grade = get_grade(score, institution_type)
            point = None
            unit = None
            weighted_point = None

        courses.append({
            "course": course_name,
            "score": score,
            "unit": unit,
            "grade": grade,
            "point": point,
            "weighted_point": weighted_point
        })

    gpa = round(total_weighted_points / total_units, 2) if total_units > 0 else None

    return {
        "name": name,
        "courses": courses,
        "total_units": total_units,
        "total_weighted_points": total_weighted_points,
        "gpa": gpa
    }


def display_results(students, institution_type):
    print("\n=== STUDENT RESULTS SUMMARY ===")
    for student in students:
        print(f"\nName: {student['name']}")
        print("{:<15} {:<6} {:<6} {:<6} {:<8} {:<10}".format(
            "Course", "Score", "Unit", "Grade", "Point", "WtPt"
        ))
        print("-" * 60)
        for course in student["courses"]:
            print("{:<15} {:<6} {:<6} {:<6} {:<8} {:<10}".format(
                course["course"],
                course["score"],
                course["unit"] if course["unit"] else "-",
                course["grade"],
                course["point"] if course["point"] is not None else "-",
                course["weighted_point"] if course["weighted_point"] is not None else "-"
            ))
        if student["gpa"] is not None:
            print(f"GPA: {student['gpa']}")
        else:
            print("GPA: N/A (not applicable for this institution type)")

    # Calculate CGPA only if GPA exists
    gpas = [s["gpa"] for s in students if s["gpa"] is not None]
    if gpas:
        cgpa = sum(gpas) / len(gpas)
        print(f"\nCumulative GPA (CGPA): {round(cgpa, 2)}")
    else:
        print("\nCGPA: N/A (not applicable)")


def main():
    print("=== STUDENT RESULT PROCESSING SYSTEM ===")

    print("\nInstitution Types:")
    print("1. Primary School")
    print("2. Secondary School")
    print("3. College of Education / Agric")
    print("4. Polytechnic / Monotechnic")
    print("5. University")

    choice = input("Select institution type (1-5): ").strip()

    institution_map = {
        "1": "primary",
        "2": "secondary",
        "3": "college",
        "4": "polytechnic",
        "5": "university"
    }

    institution_type = institution_map.get(choice)
    if institution_type is None:
        print("Invalid choice. Exiting.")
        return

    students = []

    while True:
        student = get_student_data(institution_type)
        students.append(student)

        more = input("\nAdd another student? (yes/no): ").strip().lower()
        if more != 'yes':
            break

    display_results(students, institution_type)


if __name__ == "__main__":
    main()
