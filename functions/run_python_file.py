import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        # 1. التحقق من الأمان المعتاد
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        
        valid_target = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not valid_target:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        # 2. التحقق أن الملف موجود وهو ملف فعلي
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        # 3. التحقق أن الملف ينتهي بامتداد .py
        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        # 4. بناء أمر التشغيل في الـ Terminal
        command = ["python", target_path]
        if args is not None:
            command.extend(args)  # إضافة أي مدخلات إضافية للأمر
            
        # 5. تشغيل الملف باستخدام subprocess وانتظار النتيجة
        result = subprocess.run(
            command,
            cwd=working_dir_abs,      # تحديد مجلد العمل أثناء التشغيل
            stdout=subprocess.PIPE,   # التقاط المخرجات العادية
            stderr=subprocess.PIPE,   # التقاط رسائل الخطأ إن وجدت
            text=True,                # تحويل النتيجة لنص (String) بدلاً من بايتس
            timeout=30                # إلغاء التشغيل لو استمر أكثر من 30 ثانية حمايةً للجهاز
        )
        
        # 6. صياغة النص النهائي بناءً على نتيجة التشغيل
        output_parts = []
        
        # إذا انتهى البرنامج بكود لا يساوي 0 (يعني حدث خطأ برمي أثناء التشغيل)
        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")
            
        # إذا لم يطبع البرنامج أي شيء مطلقاً
        if not result.stdout and not result.stderr:
            output_parts.append("No output produced")
        else:
            # إذا طبع مخرجات عادية
            if result.stdout:
                output_parts.append(f"STDOUT:\n{result.stdout}")
            # إذا طبع أخطاء أثناء التشغيل
            if result.stderr:
                output_parts.append(f"STDERR:\n{result.stderr}")
                
        return "\n".join(output_parts)
        
    except Exception as e:
        return f"Error: executing Python file: {e}"