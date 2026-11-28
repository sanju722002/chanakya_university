from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import *

@api_view(['GET'])
def transport_list(request):
    return Response(list(Bus.objects.values()))