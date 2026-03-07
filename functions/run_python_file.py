import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        wd_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(wd_path, file_path))
        valid_target_file = os.path.commonpath([wd_path, target_file]) == wd_path
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_file[-3:] != '.py':
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args and len(args) > 0:
            command.extend(args)
        process_result = subprocess.run(command, cwd=wd_path, capture_output=True, text=True, timeout=30)
        result_string = ""
        if process_result.returncode != 0:
            result_string += f'Process exited with code {process_result.returncode}'
        if process_result.stdout == None and process_result.stderr == None:
            result_string += "No output produced"
        else:
            if process_result.stdout:
                result_string += f'STDOUT: {process_result.stdout}'
            if process_result.stderr:
                result_string += f'STDERR: {process_result.stderr}'
        return result_string
    except Exception as e:
        return f'Error: executing Python file: {e}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the function in the python file at the specified file_path relative to the working directory with any provided args.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to run, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Array of string arguments to run on the requested Python file",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Argument to pass into the desired function."
                ) 
            ),
        },
        required=["file_path"]
    ),
)
