from django.shortcuts import redirect

class MyCustomMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        if request.path.startswith('/api/'):
            return self.get_response(request)

        if not request.user.is_authenticated:
            if request.path not in [ '/accounts/login/', '/signup/']:
                return redirect('/accounts/login/')
        

        response = self.get_response(request)
        
        return response