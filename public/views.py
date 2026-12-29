from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import AffordabilityForm


def home(request):
    return render(request, "public/home.html")


def options(request):
    return render(request, "public/options.html")


def calculator(request):
    form = AffordabilityForm(request.GET or None)
    result = None
    if form.is_valid():
        data = form.cleaned_data
        loan = int(max(0, data["income"] - data["debts"] * 12) * 4.5)
        result = {"loan": loan, "price": loan + data["deposit"]}
    return render(request, "public/calculator.html", {"form": form, "result": result})


def enquiry(request, form_class, kind, title):
    form = form_class(request.POST or None)
    if form.is_valid():
        item = form.save(commit=False)
        item.kind = kind
        item.save()
        messages.success(request, "Thank you. Your request has been saved.")
        return redirect(request.path)
    return render(request, "public/enquiry.html", {"form": form, "title": title})
