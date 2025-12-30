import os

def get_file_content(working_directory, file_path):
    try:
        path = os.path.join(working_directory, file_path)

        abs_path = os.path.abspath(path)
        working_dir_abs_path = os.path.abspath(working_directory)
        if not abs_path.startswith(working_dir_abs_path):
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        
        MAX_CHARS = 10000

        with open(abs_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
        if len(file_content_string) == MAX_CHARS:
            file_content_string += f'[...File "{file_path}" truncated at 10000 characters]'
        # print(file_content_string)
        return file_content_string
    except Exception as e:
        return f"Error: {e}"