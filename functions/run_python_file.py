import os
import subprocess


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
