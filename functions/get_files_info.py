import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    try:
        wd_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(wd_path, directory))
        valid_target_dir = os.path.commonpath([wd_path, target_dir]) == wd_path
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{target_dir}" is not a directory'
        dir_contents = os.listdir(target_dir)
        print(f"dir_contents: {dir_contents}")
        contents_list = []
        for item in dir_contents:
            item_path = os.path.join(target_dir, item)
            is_dir = os.path.isdir(item_path)
            size = os.path.getsize(item_path)
            contents_list.append(f"  - {item}: file_size={size} bytes, is_dir={is_dir}")
        contents_str = "\n".join(contents_list)
        return contents_str
    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
