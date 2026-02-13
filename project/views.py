from django.shortcuts import render, get_object_or_404
from .models import Filial

def index(request):
    data = Filial.objects.all()
    return render(request, 'index.html', {"data": data})

def detailed_filial(request, pk):
    data = get_object_or_404(Filial, pk=pk)
    rooms = data.rooms.all()
    # print("Data: ", data.__dict__)
    return render(request, 'detail.html', {"data": data, "rooms": rooms})