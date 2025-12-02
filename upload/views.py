from django.http import JsonResponse
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import FormView, ListView

from .forms import DocumentForm
from .models import Document
from .services import backend_payload, frontend_payload


class NavigationContextMixin:
    """
    Pequeno mixin para manter qual aba esta ativa e reaproveitar o layout.
    """

    active_page = ""

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["active_page"] = self.active_page
        return context


class DocumentUploadView(NavigationContextMixin, FormView):
    template_name = "upload/upload_form.html"
    form_class = DocumentForm
    success_url = reverse_lazy("upload_list")
    active_page = "upload"

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_documents"] = Document.objects.count()
        context["last_document"] = Document.objects.order_by("-uploaded_at").first()
        return context


class DocumentListView(NavigationContextMixin, ListView):
    template_name = "upload/upload_list.html"
    model = Document
    context_object_name = "documents"
    ordering = "-uploaded_at"
    active_page = "list"

    def get_queryset(self):
        return super().get_queryset().order_by(self.ordering)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_documents"] = context["object_list"].count()
        return context


class FrontendInfoView(View):
    def get(self, request, *args, **kwargs):
        return JsonResponse(frontend_payload())


@method_decorator(csrf_exempt, name="dispatch")
class BackendInfoView(View):
    def get(self, request, *args, **kwargs):
        return JsonResponse(backend_payload())
