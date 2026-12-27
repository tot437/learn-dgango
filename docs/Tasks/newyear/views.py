import datetime
from django.shortcuts import render


def newyear(request):
    now = datetime.datetime.now()
    return render(
        request,
        "newyear/index.html",
        {"newyear": now.month == 1 and now.day == 1},
    )
