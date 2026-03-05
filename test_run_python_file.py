from functions.run_python_file import run_python_file

def main():
    print(f"Result for main.py")
    print(run_python_file("calculator", "main.py"))
    print(f"Result for main.py, ['3 + 5']")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print(f"Result for tests.py")
    print(run_python_file("calculator", "tests.py"))
    print(f"Result for ../main.py")
    print(run_python_file("calculator", "../main.py"))
    print(f"Result for nonexistent.py")
    print(run_python_file("calculator", "nonexistent.py"))
    print(f"Result for lorem.txt")
    print(run_python_file("calculator", "lorem.txt"))

main()
