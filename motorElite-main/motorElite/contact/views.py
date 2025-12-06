
from django.views.generic import FormView, TemplateView
from django.urls import reverse_lazy
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from .forms import ContactForm

class ContactView(FormView):
    template_name = "contact/contact.html"
    form_class = ContactForm
    success_url = reverse_lazy("contact:contact")

    def form_valid(self, form):
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        message = form.cleaned_data['message']
        
        full_message = f"Nuevo mensaje de contacto:\n\nNombre: {name}\nCorreo: {email}\n\nMensaje:\n{message}"
        
        try:
            send_mail(
                subject=f"Nuevo contacto de {name}",
                message=full_message,
                from_email=None,  # Usa DEFAULT_FROM_EMAIL
                recipient_list=settings.CONTACT_RECIPIENTS,
            )
            messages.success(self.request, "Tu mensaje ha sido enviado correctamente.")
        except Exception as e:
            messages.error(self.request, "Hubo un error al enviar el mensaje. Inténtalo más tarde.")
            
        return super().form_valid(form)
