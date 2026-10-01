from functions.get_files_info import get_files_info

tests = [("calculator", "."), ("calculator", "pkg"), ("calculator", "/bin"), ("calculator", "../")]

for test in tests:
    if test[1] == '.':
        print("Result for current directory:")
    else:
        print(f"Result for '{test[1]}' directory:")
    print(get_files_info(test[0], test[1]))        
