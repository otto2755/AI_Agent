from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python import run_python_files

def test():
    print(run_python_files("calculator", "main.py") + "\n")
    print(run_python_files("calculator", "main.py", ["3 + 5"]) + "\n")
    print(run_python_files("calculator", "tests.py") + "\n")
    print(run_python_files("calculator", "../main.py") + "\n")
    print(run_python_files("calculator", "nonexistent.py") + "\n")


if __name__ == "__main__":
    test()