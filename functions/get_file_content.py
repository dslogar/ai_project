import os

def get_file_content(working_directory: str, file_path: str) -> str:


     try:
        working_dir_abs = os.path.abspath(working_directory)
#        print(f"directory path: {working_dir_abs}")

#        file_path_abs = os.path.abspath(file_path)
        file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))


#        print(f"file path: {file_path_abs}")

        valid_target_dir = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs

        valid_target_dir_temp = os.path.commonpath([working_dir_abs, file_path_abs])

 #       print(f"common path: {valid_target_dir_temp}")

  #      print(f"is ok: {valid_target_dir}")

   #     print(f"isfile: {os.path.isfile(file_path_abs)}")
        
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if os.path.isfile(file_path_abs):
            max_chars = 10000
            
            with open(file_path_abs, "r") as f:
               chunk = f.read(max_chars)

               if f.read(1):
                   chunk += f'[...File "{file_path}" truncated at 10000 characters]'

            return chunk

        else:

            return f'Error: File not found or is not a regular file: "{file_path}"'
     except Exception as e:
         return  f'Error: {e}'
    
