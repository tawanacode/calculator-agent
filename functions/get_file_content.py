from os import path
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads and returns the first {MAX_CHARS} characters of the content from a specified file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file whose content should be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)

def get_file_content(working_directory, file_path):
    file_abs_path = path.abspath(path.join(working_directory, file_path))
    full_abs_path = path.abspath(working_directory)

    if not file_abs_path.startswith(full_abs_path):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not path.isfile(file_abs_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(file_abs_path, "r") as f:
            content = f.read(MAX_CHARS)
            if path.getsize(file_abs_path) > MAX_CHARS:
                content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        return content
    except Exception as e:
        return f"Error: {e}"