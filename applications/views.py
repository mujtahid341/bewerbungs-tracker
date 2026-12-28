from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ApplicationForm
from .models import Application
from django.utils import timezone 


@login_required
def application_list(request):
    applications = Application.objects.filter(owner=request.user)
    counts = []
    for value, label in Application.STATUS_CHOICES:
      counts.append((label, applications.filter(status=value).count()))
    upcoming = applications.filter(interview_on__gte=timezone.localdate()).order_by("interview_on")
    context = {"applications": applications, "counts": counts, "upcoming": upcoming}
    return render(request, "applications/list.html", context)


@login_required
def application_add(request):
    form = ApplicationForm(request.POST or None)
    if form.is_valid():
        application = form.save(commit=False)
        application.owner = request.user
        application.save()
        return redirect("application_list")
    return render(request, "applications/form.html", {"form": form}) 


@login_required
def application_edit(request, pk):
    application = get_object_or_404(Application, pk=pk, owner=request.user)
    form = ApplicationForm(request.POST or None, instance=application)
    if form.is_valid():
        form.save()
        return redirect("application_list")
    return render(request, "applications/form.html", {"form": form})


@login_required
def application_delete(request, pk):
    application = get_object_or_404(Application, pk=pk, owner=request.user)
    if request.method == "POST":
        application.delete()
        return redirect("application_list")
    return render(request, "applications/delete.html", {"application": application})