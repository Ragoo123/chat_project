from django.shortcuts import render, get_object_or_404
from core.models import Room
from django.contrib.auth.decorators import login_required

# Create your views here.
def index(request):
    rooms = Room.objects.all()

    context = {
        'rooms': rooms
    }
    return render(request, 'index.html', context)

@login_required
def room(request, room_slug):
    room = get_object_or_404(Room, slug=room_slug)
    messages = room.messages.all()
    context = {
        'room': room,
        'messages': messages
    }
    return render(request, 'room.html', context)

