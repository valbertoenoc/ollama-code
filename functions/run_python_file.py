import os
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        description="Runs a given python script in a working directory.",
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path of the python script relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Additional arguments necessary for each python script. These arguments can be read from the script help output, in case something goes wrong.",
                items=types.Schema(
                    type=types.Type.STRING, description="Python script arguments."
                ),
            ),
        },
    ),
)

schema_json_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs a given python script in a working directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path of the python script relative to the working directory.",
                },
                "args": {
                    "type": "array",
                    "description": "Additional arguments necessary for each python script. These arguments can be read from the script help output, in case something goes wrong.",
                    "items": {
                        "type": "string",
                        "description": "Python script arguments.",
                    },
                },
            },
        },
    },
}


def run_python_file(working_directory: str, file_path: str, args=[]):
    working_dir_abs = os.path.abspath(working_directory)
    target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
    is_valid_dir = (
        os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
    )

    if not is_valid_dir:
        print(
            f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        )
        return

    if not os.path.isfile(target_file_path):
        print(f'Error: "{file_path}" does not exist or is not a regular file')
        return

    if not file_path.endswith(".py"):
        print(f'Error: "{file_path}" is not a Python file')
        return

    command = ["python", target_file_path]
    command.extend(args)
    try:
        completed_process = subprocess.run(
            command, capture_output=True, text=True, timeout=30
        )
    except Exception as e:
        print(f"Error: executing Python file: {e}")
        return

    output_string = f"Process existed with code {completed_process.returncode}\n"
    if not completed_process.stdout and not completed_process.stderr:
        output_string += "No output produced"
    else:
        output_string += f"STDOUT: {completed_process.stdout}"
        output_string += f"STDERR: {completed_process.stderr}"

    print(output_string)
    return output_string
