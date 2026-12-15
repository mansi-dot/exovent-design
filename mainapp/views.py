from urllib.parse import quote
from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from .models import Enquiry, Project

WHATSAPP_NUMBER = getattr(settings, "EXOVENT_WHATSAPP_NUMBER", "919205619480")


def home(request):
    projects = Project.objects.filter(is_published=True, is_featured=True).prefetch_related("photos")[:3]
    return render(request, "mainapp/home.html", {"projects": projects})


def about(request):
    return render(request, "mainapp/about.html")


def services(request):
    return render(request, "mainapp/services.html")


def portfolio(request):
    projects = Project.objects.filter(is_published=True).prefetch_related("photos")
    return render(request, "mainapp/portfolio.html", {"projects": projects})


@require_http_methods(["GET", "POST"])
def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        message = request.POST.get("message", "").strip()
        if not all([name, email, phone, message]):
            messages.error(request, "Please complete all required fields.")
            return redirect("contact")
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Please enter a valid email address.")
            return redirect("contact")
        if len(name) > 120 or len(phone) > 30 or len(phone) < 7:
            messages.error(request, "Please check the name and phone number fields.")
            return redirect("contact")
        enquiry = Enquiry.objects.create(
            name=name,
            company=request.POST.get("company", "").strip()[:150],
            email=email,
            phone=phone,
            event_name=request.POST.get("event_name", "").strip()[:160],
            stall_size=request.POST.get("stall_size", "").strip()[:80],
            message=message,
        )
        subject = f"New website enquiry #{enquiry.pk} — {name}"
        body = (
            f"A new enquiry was submitted on the EXOVENT DESIGN website.\n\n"
            f"Name: {name}\nCompany: {enquiry.company or 'Not provided'}\n"
            f"Email: {email}\nPhone: {phone}\nEvent: {enquiry.event_name or 'Not provided'}\n"
            f"Stall size: {enquiry.stall_size or 'Not provided'}\n\nMessage:\n{message}\n\n"
            f"Enquiry ID: {enquiry.pk}"
        )
        try:
            send_mail(subject, body, settings.DEFAULT_FROM_EMAIL,
                      [settings.EXOVENT_ENQUIRY_EMAIL], fail_silently=False)
            request.session["enquiry_email_sent"] = True
        except Exception:
            # The enquiry remains safely stored; SMTP can be configured in .env.
            request.session["enquiry_email_sent"] = False
        request.session["whatsapp_message"] = (
            f"Hello EXOVENT DESIGN, I submitted a website enquiry.\n"
            f"Name: {name}\nCompany: {enquiry.company or '-'}\nEmail: {email}\nPhone: {phone}\n"
            f"Event: {enquiry.event_name or '-'}\nStall size: {enquiry.stall_size or '-'}\n"
            f"Requirement: {message}"
        )
        request.session["enquiry_id"] = enquiry.pk
        return redirect("enquiry_success")
    return render(request, "mainapp/contact.html")


def enquiry_success(request):
    msg = request.session.get("whatsapp_message", "Hello EXOVENT DESIGN, I would like to discuss an exhibition stall.")
    whatsapp_url = f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(msg)}"
    return render(request, "mainapp/enquiry_success.html", {
        "whatsapp_url": whatsapp_url,
        "email_sent": request.session.pop("enquiry_email_sent", False),
        "enquiry_id": request.session.pop("enquiry_id", None),
    })
