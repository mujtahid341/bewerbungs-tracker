from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Application


@login_required(login_url="admin:login")
def application_list(request):
    applications = Application.objects.filter(owner=request.user)
    return render(request, "applications/list.html", {"applications": applications})