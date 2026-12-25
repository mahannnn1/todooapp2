from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Task
import json

@require_http_methods(["GET"])
def get_tasks(request):
    """نمایش فهرست وظایف ثبت‌شده"""
    try:
        tasks = Task.objects.all().order_by('-created_at')
        tasks_data = [{
            'id': task.id,
            'title': task.title,
            'description': task.description or '',
            'status': 'انجام‌شده' if task.status else 'انجام‌نشده',
            'status_value': task.status,
            'priority': task.priority,
            'created_at': task.created_at.strftime('%Y-%m-%d %H:%M')
        } for task in tasks]
        
        return JsonResponse({'success': True, 'data': {'tasks': tasks_data, 'count': len(tasks_data)}})
    except Exception as e:
        return JsonResponse({'success': False, 'message': f'خطای سرور: {str(e)}'}, status=500)


@csrf_exempt
@require_http_methods(["POST"])
def create_task(request):
    """ایجاد وظیفه جدید"""
    try:
        data = json.loads(request.body)
        title = data.get('title', '').strip()
        description = data.get('description', '').strip()
        priority = data.get('priority', 'Medium')
        
        if not title:
            return JsonResponse({
                'success': False, 
                'message': 'عنوان وظیفه نمی‌تواند خالی باشد',
                'errors': {'title': 'عنوان وظیفه نمی‌تواند خالی باشد'}
            }, status=400)
            
        if len(title) > 200:
            return JsonResponse({
                'success': False, 
                'message': 'عنوان وظیفه نمی‌تواند بیشتر از 200 کاراکتر باشد',
                'errors': {'title': 'عنوان وظیفه نمی‌تواند بیشتر از 200 کاراکتر باشد'}
            }, status=400)
        
        if description and len(description) > 300:
            return JsonResponse({
                'success': False, 
                'message': 'توضیحات نمی‌تواند بیشتر از 300 کاراکتر باشد',
                'errors': {'description': 'توضیحات نمی‌تواند بیشتر از 300 کاراکتر باشد'}
            }, status=400)
        if priority not in ['Low', 'Medium', 'High']:
            priority = 'Medium'
        task = Task.objects.create(
            title=title, 
            description=description if description else None, 
            status=False,
            priority=priority
        )
        
        return JsonResponse({
            'success': True,
            'message': 'وظیفه با موفقیت ایجاد شد',
            'data': {
                'task': {
                    'id': task.id,
                    'title': task.title,
                    'description': task.description or '',
                    'status': 'انجام‌نشده',
                    'status_value': False,
                    'priority': task.priority,
                    'created_at': task.created_at.strftime('%Y-%m-%d %H:%M')
                }
            }
        }, status=201)
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'message': 'داده‌های ورودی معتبر نیستند'}, status=400)
    except Exception as e:
        return JsonResponse({'success': False, 'message': f'خطای سرور: {str(e)}'}, status=500)

@csrf_exempt
@require_http_methods(["POST"])
def update_task(request, task_id):
    """ویرایش وظیفه موجود"""
    try:
        try:
            task = Task.objects.get(id=task_id)
        except Task.DoesNotExist:
            return JsonResponse({
                'success': False, 
                'message': 'وظیفه مورد نظر یافت نشد'
            }, status=404)
        
        data = json.loads(request.body)
        title = data.get('title', '').strip()
        description = data.get('description', '').strip()
        priority = data.get('priority', 'Medium')
        
        if not title:
            return JsonResponse({
                'success': False, 
                'message': 'عنوان وظیفه نمی‌تواند خالی باشد',
                'errors': {'title': 'عنوان وظیفه نمی‌تواند خالی باشد'}
            }, status=400)
            
        if len(title) > 200:
            return JsonResponse({
                'success': False, 
                'message': 'عنوان وظیفه نمی‌تواند بیشتر از 200 کاراکتر باشد',
                'errors': {'title': 'عنوان وظیفه نمی‌تواند بیشتر از 200 کاراکتر باشد'}
            }, status=400)
        
        if description and len(description) > 300:
            return JsonResponse({
                'success': False, 
                'message': 'توضیحات نمی‌تواند بیشتر از 300 کاراکتر باشد',
                'errors': {'description': 'توضیحات نمی‌تواند بیشتر از 300 کاراکتر باشد'}
            }, status=400)
        if priority not in ['Low', 'Medium', 'High']:
            priority = 'Medium'
        task.title = title
        task.description = description if description else None
        task.save()
        task.priority = priority
        
        return JsonResponse({
            'success': True,
            'message': 'وظیفه با موفقیت ویرایش شد',
            'data': {
                'task': {
                    'id': task.id,
                    'title': task.title,
                    'description': task.description or '',
                    'status': 'انجام‌شده' if task.status else 'انجام‌نشده',
                    'status_value': task.status,
                    'priority': task.priority,
                    'created_at': task.created_at.strftime('%Y-%m-%d %H:%M')
                }
            }
        })
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'message': 'داده‌های ورودی معتبر نیستند'}, status=400)
    except Exception as e:
        return JsonResponse({'success': False, 'message': f'خطای سرور: {str(e)}'}, status=500)


@csrf_exempt
@require_http_methods(["DELETE"])
def delete_task(request, task_id):
    """حذف وظیفه"""
    try:
        try:
            task = Task.objects.get(id=task_id)
        except Task.DoesNotExist:
            return JsonResponse({
                'success': False, 
                'message': 'وظیفه مورد نظر یافت نشد'
            }, status=404)
        
        task.delete()
        
        return JsonResponse({
            'success': True,
            'message': 'وظیفه با موفقیت حذف شد'
        })
    except Exception as e:
        return JsonResponse({'success': False, 'message': f'خطای سرور: {str(e)}'}, status=500)


@csrf_exempt
@require_http_methods(["POST"])
def toggle_complete(request, task_id):
    """تغییر وضعیت وظیفه (انجام‌شده/انجام‌نشده)"""
    try:
        try:
            task = Task.objects.get(id=task_id)
        except Task.DoesNotExist:
            return JsonResponse({
                'success': False, 
                'message': 'وظیفه مورد نظر یافت نشد'
            }, status=404)
        
        task.status = not task.status
        task.save()
        
        return JsonResponse({
            'success': True,
            'message': 'وضعیت وظیفه تغییر کرد',
            'data': {
                'task': {
                    'id': task.id,
                    'title': task.title,
                    'description': task.description or '',
                    'status': 'انجام‌شده' if task.status else 'انجام‌نشده',
                    'status_value': task.status,
                    'priority': task.priority,
                    'created_at': task.created_at.strftime('%Y-%m-%d %H:%M')
                }
            }
        })
    except Exception as e:
        return JsonResponse({'success': False, 'message': f'خطای سرور: {str(e)}'}, status=500)