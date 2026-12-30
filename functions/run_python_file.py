schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run a python script with optional parameters",
        "parameters": {
            "required": ["file_path"],
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path - location of file to run",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Additional arguments, optional",
                },
            },
        },
    },
}

import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:

    try:
        working_dir_abs = os.path.abspath(working_directory)

        file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_dir = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(file_path_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path_abs.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", file_path_abs]

        if args:
            command.extend(args)

        process_run = subprocess.run(command, text=True, timeout=30, capture_output=True, cwd=working_dir_abs)

        result = ''
        
        if process_run.returncode != 0:
            result+= f'Process exited with code {process_run.returncode}'

        if process_run.stdout:
            result+=f'STDOUT:\n{process_run.stdout}\n'

        if process_run.stderr:
            result+=f'STDERR:\n{process_run.stderr}\n'

        if (not process_run.stdout and not process_run.stderr):
            result+='No output produced'     

        return result

    except Exception as e:
        return f'Error: executing Python file: {e}'
