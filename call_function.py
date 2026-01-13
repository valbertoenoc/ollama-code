from google.genai import types
from functions.get_files_info import (
    schema_get_file_info,
    schema_json_get_file_info,
    get_files_info,
)
from functions.get_file_content import (
    schema_get_file_content,
    schema_json_get_file_content,
    get_file_content,
)
from functions.run_python_file import (
    schema_run_python_file,
    schema_json_run_python_file,
    run_python_file,
)
from functions.write_file import schema_write_file, schema_json_write_file, write_file

available_functions = types.Tool(
    function_declarations=[
        schema_get_file_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ]
)

available_functions_json = [
    schema_json_get_file_info,
    schema_json_get_file_content,
    schema_json_run_python_file,
    schema_json_write_file,
]

available_functions_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "write_file": write_file,
}
