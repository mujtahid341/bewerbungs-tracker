from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ApplicationForm
from .models import Application


@login_required(login_url="admin:login")
def application_list(request):
    applications = Application.objects.filter(owner=request.user)
    return render(request, "applications/list.html", {"applications": applications})


@login_required(login_url="admin:login")
def application_add(request):
    form = ApplicationForm(request.POST or None)
    if form.is_valid():
        application = form.save(commit=False)
        application.owner = request.user
        application.save()
        return redirect("application_list")
    return render(request, "applications/form.html", {"form": form}) 


@login_required(login_url="admin:login")
def application_edit(request, pk):
    application = get_object_or_404(Application, pk=pk, owner=request.user)
    form = ApplicationForm(request.POST or None, instance=application)
    if form.is_valid():
        form.save()
        return redirect("application_list")
    return render(request, "applications/form.html", {"form": form})


@login_required(login_url="admin:login")
def application_delete(request, pk):
    application = get_object_or_404(Application, pk=pk, owner=request.user)
    if request.method == "POST":
        application.delete()
        return redirect("application_list")
    return render(request, "applications/delete.html", {"application": application})