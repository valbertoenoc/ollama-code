import os


def write_file(working_directory: str, file_path: str, content: str):
    working_dir_abs = os.path.abspath(working_directory)
    target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
    is_valid_dir = (
        os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
    )

    if not is_valid_dir:
        print(
            f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        )
        return

    if os.path.isdir(target_file_path):
        print(f'Error: Cannot write to "{file_path}" as it is a directory')
        return

    target_file_path_dir = os.path.dirname(target_file_path)
    os.makedirs(target_file_path_dir, exist_ok=True)

    with open(target_file_path, "w") as f:
        f.write(content)

    print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
