from django.http import HttpResponse
from django.shortcuts import render
import pathlib
from visits.models import PageVisit

this_dir = pathlib.Path(__file__).resolve().parent

def home_page_view(request, *args, **kwargs):
    qs = PageVisit.objects.all()
    page_qs = PageVisit.objects.filter(path = request.path)
    time_stamp_qs = PageVisit.objects.get(id=25).timestamp
    page_content = {
        "user_name": "Atharva",
        "user_profession":"Software Engineer",
        "total_count": qs.count(),
        "page_count": page_qs.count(),
        "time_stamp": time_stamp_qs,
    }

    PageVisit.objects.create(path = request.path)
    template_file = "home.html"
    return render(request, template_file, page_content)

