from django.shortcuts import redirect

class MyCustomMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        if request.path.startswith('/api/'):
            return self.get_response(request)

        allowed_paths = ['/accounts/login', '/signup/', '/admin/login',]

        if not request.user.is_authenticated:
            if (request.path not in  allowed_paths
                and not
            request.path.startswith('/static/')
                and not
            request.path.startswith('/media/')):
                return redirect('/accounts/login/')
        

        response = self.get_response(request)
        
        return response