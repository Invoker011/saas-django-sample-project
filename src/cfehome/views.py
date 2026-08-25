from django.http import HttpResponse
from django.shortcuts import render
import pathlib
from visits.models import PageVisit

this_dir = pathlib.Path(__file__).resolve().parent

def home_view(request, *args, **kwargs):
    return about_view(request, *args, **kwargs)

def about_view(request, *args, **kwargs):
    qs = PageVisit.objects.all()
    page_qs = PageVisit.objects.filter(path = request.path)
    time_stamp_qs = PageVisit.objects.order_by('-id').first().timestamp
    try:
        percent = (page_qs.count() *100.0)/qs.count()
    except:
        percent = 0
    page_content = {
        "user_name": "Atharva",
        "user_profession":"Software Engineer",
        "total_count": qs.count(),
        "page_count": page_qs.count(),
        "percent": percent,
        "time_stamp": time_stamp_qs,
    }

    PageVisit.objects.create(path = request.path)
    template_file = "home.html"
    return render(request, template_file, page_content)