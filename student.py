
def get_student_details(name, usn, college, city, email):
    return {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city,
        "email": email
    }


if __name__ == "__main__":
    name = input("Enter student name: ")
    usn = input("Enter USN: ")
    college = input("Enter college name: ")
    city = input("Enter city: ")
    email = input("Enter email ID: ")

    student = get_student_details(
        name, usn, college, city, email
    )

    print("\nStudent Details")
    print("Name:", student["name"])
    print("USN:", student["usn"])
    print("College:", student["college"])
    print("City:", student["city"])
    print("Email:", student["email"])
