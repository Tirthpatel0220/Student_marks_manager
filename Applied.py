students = [
    {"name": "Tirth", "rollno": 21, "marks": 90},
    {"name": "Abhi", "rollno": 20, "marks": 89},
    {"name": "Aaditya", "rollno": 19, "marks": 88},
    {"name": "Veer", "rollno": 18, "marks": 86},
]

class Solution:
    def find_by_name(self, students, name):
        for student in students:
            if student["name"].lower() == name.lower():
                return student
        return None

    def roll_exists(self, students, rollno):
        for student in students:
            if student["rollno"] == rollno:
                return True
        return False

    def sort_students(self, students, key):
        n = len(students)
        for passes in range(n - 1):
            min_index = passes
            for i in range(passes + 1, n):
                if students[i][key] < students[min_index][key]:
                    min_index = i
            students[passes], students[min_index] = students[min_index], students[passes]
        return students

    def find_by_rollno(self, students, rollno):
        low = 0
        high = len(students) - 1
        while low <= high:
            mid = (low + high) // 2
            if students[mid]["rollno"] == rollno:
                return students[mid]
            elif students[mid]["rollno"] > rollno:
                high = mid - 1
            else:
                low = mid + 1
        return None

    def sort_by_rank(self, students):
        n = len(students)
        for passes in range(n - 1):
            for i in range(n - 1 - passes):
                if students[i]["marks"] < students[i + 1]["marks"]:
                    students[i], students[i + 1] = students[i + 1], students[i]
        return students

solution = Solution()

while True:
    print("\n1.Add  2.Search name  3.Search roll  4.Rank list  5.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        rollno = int(input("Enter roll no: "))
        marks = int(input("Enter marks: "))
        if solution.roll_exists(students, rollno):
            print("Roll number already exists")
        else:
            students.append({"name": name, "rollno": rollno, "marks": marks})
            print("Student added")

    elif choice == "2":
        name = input("Enter name to search: ")
        result = solution.find_by_name(students, name)
        if result == None:
            print("Student not found")
        else:
            print(result)

    elif choice == "3":
        rollno = int(input("Enter roll no to search: "))
        solution.sort_students(students, "rollno")
        result = solution.find_by_rollno(students, rollno)
        if result == None:
            print("Student not found")
        else:
            print(result)

    elif choice == "4":
        rank = 1
        for student in solution.sort_by_rank(students):
            print(rank, student["name"], student["marks"])
            rank = rank + 1

    elif choice == "5":
        print("Goodbye")
        break

    else:
        print("Invalid choice")