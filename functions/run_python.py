from os import path
import subprocess 
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns the output from the interpreter.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    file_abs_path = path.abspath(path.join(working_directory, file_path))
    full_abs_path = path.abspath(working_directory)

    if not file_abs_path.startswith(full_abs_path):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not path.isfile(file_abs_path):
        return f'Error: File "{file_path}" not found.'
    
    if not file_abs_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        cmd = ["uv","run", file_path] + args

        completed_process = subprocess.run(args=cmd, timeout=30000, capture_output=True, cwd=full_abs_path)

        if not completed_process:
            return "No output produced."
        
        message = f"STDOUT: {completed_process.stdout} STDERR: {completed_process.stderr}"
        if completed_process.returncode > 0:
            message += f" Process exited with code {completed_process.returncode}"
        return message
    except Exception as e:
        return f"Error: executing Python file: {e}"