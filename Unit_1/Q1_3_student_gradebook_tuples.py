# Name    : Divyansh Sahariya
# Roll No : RU-25-10485
# Unit    : 1 - Python Fundamentals, Strings & Tuples
# Question: 1.3 - Immutable Student Gradebook Analytics

SUBJECTS = ("Maths", "Physics", "Chemistry", "English")
PASS_MARK = 40


def get_grade(percent):
    if percent >= 85:
        return "A"
    elif percent >= 70:
        return "B"
    elif percent >= 55:
        return "C"
    elif percent >= 40:
        return "D"
    else:
        return "F"


def read_marks(name):
    marks = []
    for sub in SUBJECTS:
        while True:
            try:
                m = int(input(f"   {sub} marks of {name} (0-100): "))
                if 0 <= m <= 100:
                    marks.append(m)
                    break
                print("   Marks must be between 0 and 100.")
            except ValueError:
                print("   Please enter a whole number.")
    return tuple(marks)


def input_students():
    while True:
        try:
            n = int(input("How many students? "))
            if n > 0:
                break
            print("Enter at least 1 student.")
        except ValueError:
            print("Invalid number.")

    records = ()
    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = input("   Roll no : ").strip()
        name = input("   Name    : ").strip()
        marks = read_marks(name)
        records = records + ((roll, name, marks),)   # tuples are immutable so we build a new one
    return records


def main():
    print("========== STUDENT GRADEBOOK ==========")
    students = input_students()

    # results stored as tuple too: (roll, name, total, percent, grade)
    results = ()
    for roll, name, (m1, m2, m3, m4) in students:      # nested unpacking
        total = m1 + m2 + m3 + m4
        percent = total / (len(SUBJECTS) * 100) * 100
        results += ((roll, name, total, percent, get_grade(percent)),)

    print("\n" + "-" * 62)
    print(f"{'Roll':<8}{'Name':<15}{'Maths':>6}{'Phy':>5}{'Chem':>6}{'Eng':>5}{'Total':>7}{'%':>8}{'Gr':>4}")
    print("-" * 62)
    for (roll, name, marks), (_, _, total, percent, grade) in zip(students, results):
        m1, m2, m3, m4 = marks
        print(f"{roll:<8}{name:<15}{m1:>6}{m2:>5}{m3:>6}{m4:>5}{total:>7}{percent:>8.2f}{grade:>4}")
    print("-" * 62)

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"\nClass topper : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest score : {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise average:")
    for idx, sub in enumerate(SUBJECTS):
        total = 0
        for _, _, marks in students:
            total += marks[idx]
        print(f"   {sub:<10}: {total / len(students):.2f}")

    pass_all = 0
    for _, _, marks in students:
        if all(m >= PASS_MARK for m in marks):
            pass_all += 1
    print(f"\nStudents passing all subjects: {pass_all} out of {len(students)}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRank list (by percentage):", ranked)
    for pos, name in enumerate(ranked, start=1):
        print(f"   {pos}. {name}")


if __name__ == "__main__":
    main()
