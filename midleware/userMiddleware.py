from django.utils.deprecation import MiddlewareMixin
from django.shortcuts import redirect

class UserMiddleware(MiddlewareMixin):
    def process_request(self,request):
        path = request.path_info
        if path == '/login/' or path == '/registry/':
            return None
        else:
            if not request.session.get('username'):
                return redirect('/login/')
            else:
                return None
    def process_view(self,request,callback,callback_args,callback_kwargs):
        pass

    def process_response(self,request,response):
        return response