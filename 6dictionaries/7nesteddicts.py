def report_card(student,name):
    print(f"Report card for {name}:")
    grades = student.get(name)
    for subject,marks in grades.items():
        print(f"subject: {subject}, grade: {marks}")
def main():
                # {str:dict{str:int}}
                # name: subject and marks
    student = {"Alice": {"Math": 85, "Science": 90},}
    report_card(student, "Alice")
main()