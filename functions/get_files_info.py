from os import path, listdir
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

def get_files_info(working_directory, directory="."):
    directory_abs_path = path.abspath(path.join(working_directory, directory))
    full_abs_path = path.abspath(working_directory)
    if not directory_abs_path.startswith(full_abs_path):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not path.isdir(directory_abs_path):
        return f'Error: "{directory}" is not a directory'
    
    dir_file_list = list(map(lambda x: file_data_mapper(directory_abs_path, x), listdir(directory_abs_path)))

    return "\n".join(dir_file_list)

def file_data_mapper(working_directory, file):
    try:
        dir_file = path.abspath(path.join(working_directory, file))
        is_dir = path.isdir(dir_file)
        return f"- {file}: file_size={path.getsize(dir_file)} bytes, is_dir={is_dir}"
    except Exception as e:
        return f"Error: {e}"