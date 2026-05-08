from pyscript import document #type: ignore

students = []

class Student:
    def __init__(self, fullname, section, favorite_subject):
        self.fullname = fullname
        self.section = section
        self.favorite_subject = favorite_subject

    def details(self):
        return f"{self.fullname} | {self.section} | Loves {self.favorite_subject}"


def add_classmate(event):
    student_name = document.getElementById("name").value
    student_section = document.getElementById("section").value
    student_subject = document.getElementById("subject").value

    if student_name != "" and student_section != "" and student_subject != "":

        student = Student(
            student_name,
            student_section,
            student_subject
        )

        students.append(student)

        output = document.getElementById("list")

        new_box = document.createElement("p")
        new_box.innerText = student.details()

        output.appendChild(new_box)

        document.getElementById("name").value = ""
        document.getElementById("section").value = ""
        document.getElementById("subject").value = ""


def display_classmates(event):
    output = document.getElementById("list")
    output.innerHTML = ""

    if len(students) == 0:
        empty_text = document.createElement("p")
        empty_text.innerText = "No classmates added yet."
        output.appendChild(empty_text)

    else:
        for person in students:
            item = document.createElement("p")
            item.innerText = person.details()
            output.appendChild(item)