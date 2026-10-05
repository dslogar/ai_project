import os

def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:
        working_dir_abs = os.path.abspath(working_directory)
#        print(f"directory path: {working_dir_abs}")

#        file_path_abs = os.path.abspath(file_path)
        file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))


#        print(f"file path: {file_path_abs}")

        valid_target_dir = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs

#        valid_target_dir_temp = os.path.commonpath([working_dir_abs, file_path_abs])

 #       print(f"common path: {valid_target_dir_temp}")

  #      print(f"is ok: {valid_target_dir}")

   #     print(f"isfile: {os.path.isfile(file_path_abs)}")

#        os.makedirs(file_path_abs, exist_ok=True)

 #       print(f"is dir: {os.path.isdir(file_path_abs)}")

        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(file_path_abs):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(file_path_abs), exist_ok=True)

        with open(file_path_abs, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return  f'Error: {e}'

