import os

def write_file(working_directory, file_path, content):
    try:
        path = os.path.join(working_directory, file_path)

        abs_path = os.path.abspath(path)
        working_dir_abs_path = os.path.abspath(working_directory)
        if not abs_path.startswith(working_dir_abs_path):
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'

        file_dir = os.path.dirname(abs_path)
        if not os.path.exists(file_dir):
            os.makedirs(file_dir)
        
        with open(abs_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'