from functions.write_file import write_file

# الحالة الأولى: الكتابة على ملف موجود وتعديل محتواه
print("--- Test Case 1: Overwriting existing file ---")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print()

# الحالة الثانية: إنشاء ملف جديد داخل مجلد فرعي غير موجود (سيقوم بإنشائه تلقائياً)
print("--- Test Case 2: Writing to a new sub-directory file ---")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print()

# الحالة الثالثة: محاولة اختراق مسار خارجي /tmp (يجب أن تفشل)
print("--- Test Case 3: Writing outside working directory ---")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))