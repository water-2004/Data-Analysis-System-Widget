"""HTTP views for analytics endpoints."""

import json

from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST

from analytics import services


@require_POST
def login_view(request):
    """Authenticate a demo user for the frontend login screen."""
    try:
        payload = json.loads(request.body.decode('utf-8') or '{}')
    except json.JSONDecodeError:
        return JsonResponse({'message': '请求体必须是合法的 JSON。'}, status=400)

    username = str(payload.get('username', '')).strip()
    password = str(payload.get('password', ''))

    if not username or not password:
        return JsonResponse({'message': '用户名和密码不能为空。'}, status=400)

    try:
        user = services.authenticate_user(username=username, password=password)
    except ValueError as error:
        return JsonResponse({'message': str(error)}, status=401)

    return JsonResponse({'message': '登录成功。', 'user': user})


@require_GET
def filters_view(request):
    """Return available filter options for the dashboard."""
    return JsonResponse(services.get_filter_options())


@require_GET
def dashboard_view(request):
    """Return dashboard data for the selected filter combination."""
    payload = services.get_dashboard_data(
        region=request.GET.get('region', '').strip(),
        city=request.GET.get('city', '').strip(),
        store_type=request.GET.get('storeType', '').strip(),
        month=request.GET.get('month', '').strip(),
    )
    return JsonResponse(payload)
