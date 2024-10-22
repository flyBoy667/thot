from django.shortcuts import redirect


# class GroupRedirectMiddleware:
#
#     def __init__(self, get_response):
#         self.get_response = get_response
#
#     def __call__(self, request):
#
#         if request.user.is_authenticated:
#             if request.user.groups.filter(name='administrators').exists():
#                 return redirect('administrator')
#             elif request.user.groups.filter(name='students').exists():
#                 return redirect('home')
#         print('error')
#         response = self.get_response(request)
#         return response
