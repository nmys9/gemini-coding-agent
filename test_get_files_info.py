from functions.get_files_info import get_files_info

# الفحص الأول: المجلد الحالي
print('get_files_info("calculator", "."):')
print("Result for current directory:")
print(get_files_info("calculator", "."))
print() # سطر فارغ للترتيب

# الفحص الثاني: مجلد pkg الداخلي
print('get_files_info("calculator", "pkg"):')
print("Result for 'pkg' directory:")
print(get_files_info("calculator", "pkg"))
print()

# الفحص الثالث: محاولة الخروج لـ /bin
print('get_files_info("calculator", "/bin"):')
print("Result for '/bin' directory:")
# هنا بنضيف مسافة (Indentation) قبل الخطأ مثل المطلوب بالظبط في المثال
print(f"    {get_files_info('calculator', '/bin')}")
print()

# الفحص الرابع: محاولة الخروج بـ ../
print('get_files_info("calculator", "../"):')
print("Result for '../' directory:")
print(f"    {get_files_info('calculator', '../')}")