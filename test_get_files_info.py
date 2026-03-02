from functions.get_files_info import get_files_info

def main():
    dir_names = [".", "pkg", "/bin", "../"]
    for dir_name in dir_names:
        print(f"Result for {get_dir_string(dir_name)} directory:")
        print(get_files_info("calculator", dir_name))

def get_dir_string(directory):
    if directory == ".":
        dir_name = "current"
    else:
        dir_name = f"'{directory}'"
    return dir_name

main()
