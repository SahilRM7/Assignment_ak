from django.http import JsonResponse
from .rectangle import Rectangle

def rectangle_view(request):
    rect = Rectangle(length=10, width=5)
    return JsonResponse(list(rect), safe=False)
