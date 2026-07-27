from django.shortcuts import render, get_object_or_404
from .models import Fan, Savol


def home(request):
    fanlar = Fan.objects.all()
    return render(request, "home.html", {"fanlar": fanlar})


def test(request, id):
    fan = get_object_or_404(Fan, id=id)
    savollar = Savol.objects.filter(fan=fan)

    return render(request, "test.html", {
        "fan": fan,
        "savollar": savollar
    })