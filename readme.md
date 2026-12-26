# پروژه مدیریت وظایف (Todo App)

## پیش‌نیاز
Python 3.8 یا بالاتر

## نصب و راه‌اندازی

۱. ساخت محیط مجازی:
   python -m venv venv

۲. فعال‌سازی محیط مجازی (در ویندوز):
   venv\Scripts\activate

۳. نصب Django:
   pip install django==4.2.7

۴. اعمال تغییرات پایگاه داده:
   cd backend
   python manage.py migrate

۵. اجرای سرور:
   python manage.py runserver

## دسترسی به برنامه

پس از اجرای سرور، مرورگر را باز کرده و به آدرس زیر بروید:
http://127.0.0.1:8000/

## اجرای آزمون‌های خودکار

آزمون‌ها در فایل todo_app/tests.py نوشته شده‌اند و با فریم‌ورک تست جنگو اجرا می‌شوند.
این آزمون‌ها روی یک دیتابیس تست مجزا (خارج از دیتابیس اصلی) اجرا می‌شوند.

۱. فعال‌سازی محیط مجازی: venv\Scripts\activate
۲. اجرای آزمون‌ها: python manage.py test todo_app