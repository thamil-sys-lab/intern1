"""Student Marks Analyzer - total, average, grade, pass/fail and class report."""
import sys

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer Sci"]
PASS_MARK = 40  # minimum per subject
GRADES = [(90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D"), (PASS_MARK, "E")]

DEMO = [
    ("Asha",  [92, 88, 95, 81, 97]),
    ("Ravi",  [67, 72, 58, 75, 70]),
    ("Meena", [45, 38, 52, 60, 49]),
    ("Karan", [78, 85, 80, 74, 88]),
]


def get_grade(avg):
    for cutoff, grade in GRADES:
        if avg >= cutoff:
            return grade
    return "F"


def read_mark(subject):
    while True:
        try:
            mark = float(input(f"  {subject}: "))
            if 0 <= mark <= 100:
                return mark
            print("    Enter a value between 0 and 100.")
        except ValueError:
            print("    Enter a valid number.")


def input_students():
    students = []
    while True:
        name = input("\nStudent name (blank to finish): ").strip()
        if not name:
            return students
        students.append({"name": name, "marks": {s: read_mark(s) for s in SUBJECTS}})


def analyze(student):
    marks = student["marks"]
    total = sum(marks.values())
    average = total / len(marks)
    failed = [s for s, m in marks.items() if m < PASS_MARK]
    student.update(
        total=total,
        average=average,
        failed=failed,
        status="FAIL" if failed else "PASS",
        grade="F" if failed else get_grade(average),
    )
    return student


def print_report(students):
    ranked = sorted(students, key=lambda s: s["total"], reverse=True)
    line = "=" * 66
    print(f"\n{line}\n{'STUDENT PERFORMANCE REPORT':^66}\n{line}")
    print(f"{'Rank':<5}{'Name':<12}{'Total':>7}{'Avg':>8}{'Grade':>7}{'Status':>8}  Failed in")
    print("-" * 66)
    for i, s in enumerate(ranked, 1):
        print(f"{i:<5}{s['name']:<12}{s['total']:>7.1f}{s['average']:>8.2f}"
              f"{s['grade']:>7}{s['status']:>8}  {', '.join(s['failed']) or '-'}")

    print(f"\n{'SUBJECT ANALYSIS':^66}\n{'-' * 66}")
    for sub in SUBJECTS:
        scores = {s["name"]: s["marks"][sub] for s in students}
        top = max(scores, key=scores.get)
        print(f"{sub:<14} avg {sum(scores.values()) / len(scores):6.2f} | "
              f"highest {scores[top]:.0f} ({top})")

    passed = sum(s["status"] == "PASS" for s in students)
    class_avg = sum(s["average"] for s in students) / len(students)
    print(f"\n{'CLASS SUMMARY':^66}\n{'-' * 66}")
    print(f"Students: {len(students)} | Passed: {passed} | Failed: {len(students) - passed}"
          f" | Pass %: {passed / len(students) * 100:.1f}")
    print(f"Class average: {class_avg:.2f} | Topper: {ranked[0]['name']} ({ranked[0]['total']:.0f})")


def main():
    if "--demo" in sys.argv:
        students = [{"name": n, "marks": dict(zip(SUBJECTS, m))} for n, m in DEMO]
    else:
        print("Enter marks out of 100 for each subject.")
        students = input_students()
    if not students:
        return print("No data entered.")
    print_report([analyze(s) for s in students])


if __name__ == "__main__":
    main()
