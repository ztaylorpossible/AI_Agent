from functions.get_file_content import get_file_content

def main():
    file_names = ["main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"]
    for file_name in file_names:
        print(f"Result for {file_name}:")
        print(get_file_content("calculator", file_name))

main()
