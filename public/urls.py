from django.urls import path

from . import views
from .forms import ConsultationForm, ContactForm

app_name = "public"

urlpatterns = [
    path("", views.home, name="home"),
    path("mortgage-options/", views.options, name="options"),
    path("affordability-calculator/", views.calculator, name="calculator"),
    path("book-consultation/", views.enquiry,
         {"form_class": ConsultationForm, "kind": "Consultation", "title": "Book a Consultation"},
         name="consultation"),
    path("contact/", views.enquiry,
         {"form_class": ContactForm, "kind": "Contact", "title": "Contact"}, name="contact"),
]
