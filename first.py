class Student:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    def greet(self) -> str:
        return f"Hello, my name is {self.name} and I am {self.age} years old."
def main() -> str:
    student = Student("Alice", 20)
    return student.greet()
v=main()
print(v)


