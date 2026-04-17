from django.http import JsonResponse
from datetime import datetime
import json


def home(request):
    theme = request.COOKIES.get('theme', 'light')
    return JsonResponse({'theme': theme})


def set_theme(request, theme):
    if theme not in ['light', 'dark']:
        theme = 'light'

    response = JsonResponse({'success': True, 'theme': theme})
    response.set_cookie('theme', theme, max_age=30 * 24 * 60 * 60, samesite='Lax')
    return response


def login_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            if username:
                request.session['username'] = username
                request.session['loginTime'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                request.session['visit_count'] = 0
                return JsonResponse({'success': True, 'message': 'Đăng nhập thành công'})
        except:
            return JsonResponse({'success': False, 'message': 'Dữ liệu không hợp lệ'}, status=400)

    return JsonResponse({'success': False, 'message': 'Chỉ nhận phương thức POST'}, status=405)


def profile(request):
    if 'username' not in request.session:
        return JsonResponse({'success': False, 'message': 'Bạn chưa đăng nhập'}, status=401)

    visits = request.session.get('visit_count', 0)
    visits += 1
    request.session['visit_count'] = visits

    return JsonResponse({
        'success': True,
        'username': request.session['username'],
        'loginTime': request.session['loginTime'],
        'visit_count': visits
    })


def logout_view(request):
    request.session.flush()
    return JsonResponse({'success': True, 'message': 'Đã đăng xuất'})