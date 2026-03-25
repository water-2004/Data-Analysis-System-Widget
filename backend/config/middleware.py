"""Project middleware."""

from django.http import HttpResponse


class SimpleCorsMiddleware:
    """Allow local frontend applications to call the API during development."""

    def __init__(self, get_response):
        self._get_response = get_response

    def __call__(self, request):
        if request.method == 'OPTIONS':
            response = HttpResponse(status=204)
        else:
            response = self._get_response(request)
        response['Access-Control-Allow-Origin'] = '*'
        response['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS'
        response['Access-Control-Allow-Headers'] = 'Content-Type'
        return response
