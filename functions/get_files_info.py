import os

def get_files_info(working_directory, directory="."):
    try:
        path = os.path.join(working_directory, directory)
        if not os.path.isdir(path):
            return f'Error: "{directory}" is not a directory'
        
        abs_path = os.path.abspath(path)
        working_dir_abs_path = os.path.abspath(working_directory)
        if not abs_path.startswith(working_dir_abs_path):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        ret_str = ""

        file_list = os.listdir(abs_path)
        for file in file_list:
            file_abs_path = "/".join([abs_path, file])
            ret_str +=  f"-{file}: file_size={os.path.getsize(file_abs_path)}, is_dir={os.path.isdir(file_abs_path)}\n"
        return ret_str
    except Exception as ex:
        raise Exception(f"Error: {ex}")