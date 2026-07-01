from functions.get_file_content import get_file_content

# تأكدي أولاً من إنشاء ملف calculator/lorem.txt وتعبئته بنص طويل جداً (أكثر من 20 ألف حرف)

print("--- Testing lorem.txt Truncation ---")
result_lorem = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result_lorem)}")
print(f"lorem.txt truncated: {'truncated' in result_lorem}")
print()

print("--- Testing main.py ---")
print(get_file_content("calculator", "main.py"))
print()

print("--- Testing pkg/calculator.py ---")
print(get_file_content("calculator", "pkg/calculator.py"))
print()

print("--- Testing Outside Directory (/bin/cat) ---")
print(get_file_content("calculator", "/bin/cat"))
print()

print("--- Testing Non-existent File ---")
print(get_file_content("calculator", "pkg/does_not_exist.py"))