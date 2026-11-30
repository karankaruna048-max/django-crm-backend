
class RequestLoggingMiddleware:

    def __init__(self, get_response):

        self.get_response = get_response

    def __call__(self, request):

        print(
            "Incoming request:",
            request.method,
            request.path
        )

        response = self.get_response(request)

        print(
            "Response status:",
            response.status_code
        )

        return response
