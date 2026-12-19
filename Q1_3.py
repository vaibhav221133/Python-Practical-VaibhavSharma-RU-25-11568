# Name: Vaibhav Sharma
# Roll Number (ERP): RU-25-11568
# Unit: 1
# Question Number: 1.3

def read_int(prompt, minimum, maximum=None):
    while True:
        try:
            value = int(input(prompt))
            if value < minimum or (maximum is not None and value > maximum):
                raise ValueError
            return value
        except ValueError:
            print("Enter a valid integer in the required range.")


def grade(percent):
    if percent >= 90:
        return "A"
    if percent >= 75:
        return "B"
    if percent >= 60:
        return "C"
    if percent >= 40:
        return "D"
    return "F"


def main():
    n = read_int("Number of students: ", 1)
    students = ()
    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = input("Roll number: ")
        name = input("Name: ")
        marks = tuple(read_int(f"Subject {j + 1} marks (0-100): ", 0, 100)
                      for j in range(4))
        students += ((roll, name, marks),)

    print("\n{:<15} {:<20} {:>7} {:>10} {:>6}".format(
        "Roll", "Name", "Total", "Percent", "Grade"))
    results = ()
    subject_totals = [0, 0, 0, 0]
    pass_count = 0
    for roll, name, marks in students:
        total = sum(marks)
        percent = total / 4
        results += ((roll, name, percent),)
        if all(m >= 40 for m in marks):
            pass_count += 1
        for i, mark in enumerate(marks):
            subject_totals[i] += mark
        print(f"{roll:<15} {name:<20} {total:>7} {percent:>9.2f}% {grade(percent):>6}")

    ranked = tuple(sorted(results, key=lambda x: x[2], reverse=True))
    print("\nTopper:", ranked[0][1], f"({ranked[0][2]:.2f}%)")
    print("Lowest scorer:", ranked[-1][1], f"({ranked[-1][2]:.2f}%)")
    for i, total in enumerate(subject_totals, 1):
        print(f"Subject {i} average: {total / n:.2f}")
    print("Passed all subjects:", pass_count)
    print("Ranked names:", tuple(name for _, name, _ in ranked))


if __name__ == "__main__":
    main()
