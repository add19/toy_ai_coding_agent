
from google.genai import types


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
    )
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of the specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative file path from the working directory to read the contents from",
            ),
        },
        required=["file_path"]
    )
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes the provided python file, relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative file path from the working directory to run/execute",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="The list of arguments to be passed to the program to be executed",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="A single argument string",
                )                
            )
        },
        required=["file_path", "args"]
    )
)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the provided content and replaces contents of the given file, relative to the working directory with the provided text",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Relative file path from the working directory to run/execute",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The actual content to be used to replace the contents of the file path relative to the working directory"
            )
        },
        required=["file_path", "content"]
    )
)