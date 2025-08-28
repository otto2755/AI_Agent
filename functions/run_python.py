import os
import subprocess
import sys

def run_python_files(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(working_directory, file_path))
    if not target_file.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(target_file): 
        return f'Error: File "{file_path}" not found.'
    if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        result = subprocess.run([sys.executable, target_file] + args, capture_output=True, text=True, timeout=30)
        output = f"STDOUT: {result.stdout}, STDERR: {result.stderr}"
        if result.returncode != 0:
            output += f"Process exited with code {result.returncode}"
            return output
        if result.stdout == "" and result.stderr == "":
            return "No output produced"
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"