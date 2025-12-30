import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        path = os.path.join(working_directory, file_path)

        abs_path = os.path.abspath(path)
        working_dir_abs_path = os.path.abspath(working_directory)
        if not abs_path.startswith(working_dir_abs_path):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(abs_path) or not os.path.exists(abs_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not abs_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", abs_path]

        if args is not None:
            command.extend(args)

        completedProcess = subprocess.run(command, cwd=working_dir_abs_path, text=True, timeout=30, capture_output=True)
        retcode = completedProcess.returncode
        output_str = ""
        if retcode != 0:
            output_str += f"Process exited with code {retcode}\n"
        
        if completedProcess.stdout == None and completedProcess.stderr == None:
            output_str += "No output produced\n"
        
        if completedProcess.stdout != None:
            output_str += f"STDOUT: {completedProcess.stdout}\n"
        if completedProcess.stderr != None:
            output_str += f"STDERR: {completedProcess.stderr}\n"
        
        return output_str
    except Exception as e:
        return f"Error: executing Python file: {e}"