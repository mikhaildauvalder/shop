import time
from collections import defaultdict
from django.http import HttpResponse, HttpRequest


class IPLimitMiddleware:
    _last_requests = defaultdict(float)
    _min_interval = 1.0

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request: HttpRequest):
        ip = request.META.get("REMOTE_ADDR", "127.0.0.1")
        key = f"ip:{ip}"
        now = time.time()
        last = self._last_requests.get(key, 0)
        #if now - last < self._min_interval:
            #return HttpResponse(
                #"Слишком частые запросы с этого IP, попробуйте позже",
                #status=429,
            #)
        self._last_requests[key] = now
        response = self.get_response(request)
        return response