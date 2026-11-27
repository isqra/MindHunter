python_students = {"Ivan", "Alexander", "Roman", "Ilya"}
java_students = {"Maxim", "Ivan", "Sergei", "Roman"}
cpp_students = {"Anatoli", "Mikhail", "Oleg", "Ivan"}


def Python_Students():
    print(python_students)


def PythonJava_Students():
    print(python_students & java_students)


def Unique_Students():
    all_students = python_students | java_students | cpp_students

    unique_students = {
        student
        for student in all_students
        if sum(student in group for group in
               [python_students, java_students, cpp_students]) == 1
    }

    print(unique_students)


def OnlyPython_Students():
    for values in python_students:
        if values not in java_students | cpp_students:
            print(values)


def OneFromThree_Students():
    print(python_students | java_students | cpp_students)


def AllLang_Students():
    print(python_students & java_students & cpp_students)


def TwoFromThree_Students():
    python_java = python_students & java_students
    python_cpp = python_students & cpp_students
    java_cpp = java_students & cpp_students

    print((python_java | python_cpp | java_cpp) - (
            python_students & java_students & cpp_students
    ))


def run():
    print("\n--- SET MASTER ---")
    Python_Students()
    PythonJava_Students()
    Unique_Students()
    OnlyPython_Students()
    OneFromThree_Students()
    AllLang_Students()
    TwoFromThree_Students()
