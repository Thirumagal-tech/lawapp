from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .forms import AppointmentForm
from .models import Lawyer, PracticeArea, Testimonial


def home(request):
    return render(request, "core/home.html", {
        "lawyers": Lawyer.objects.all()[:2],
        "areas": PracticeArea.objects.all()[:6],
        "testimonials": Testimonial.objects.filter(is_published=True)[:3],
    })


def about(request):
    return render(request, "core/about.html", {"lawyers": Lawyer.objects.all()})


def lawyer_list(request):
    return render(request, "core/lawyer_list.html", {"lawyers": Lawyer.objects.all()})


def lawyer_detail(request, slug):
    lawyer = get_object_or_404(Lawyer, slug=slug)
    return render(request, "core/lawyer_detail.html", {"lawyer": lawyer})


def practice_areas(request):
    return render(request, "core/practice_areas.html", {"areas": PracticeArea.objects.all()})


def appointment(request):
    initial = {}
    if request.GET.get("lawyer"):
        initial["lawyer"] = Lawyer.objects.filter(slug=request.GET["lawyer"]).first()
    form = AppointmentForm(request.POST or None, initial=initial)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Thank you. We have received your request and will call you within one working day.")
        return redirect("appointment")
    return render(request, "core/appointment.html", {"form": form})
