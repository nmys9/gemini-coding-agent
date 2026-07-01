from functions.run_python_file import run_python_file

print("--- Case 1: Run main.py without args ---")
print(run_python_file("calculator", "main.py"))
print("-" * 40)

print("--- Case 2: Run main.py with args ['3 + 5'] ---")
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print("-" * 40)

print("--- Case 3: Run tests.py ---")
print(run_python_file("calculator", "tests.py"))
print("-" * 40)

print("--- Case 4: Try outside directory ---")
print(run_python_file("calculator", "../main.py"))
print("-" * 40)

print("--- Case 5: Non-existent file ---")
print(run_python_file("calculator", "nonexistent.py"))
print("-" * 40)

print("--- Case 6: Non-python file ---")
print(run_python_file("calculator", "lorem.txt"))
print("-" * 40)