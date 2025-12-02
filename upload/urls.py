from django.urls import path

from .views import (
    BackendInfoView,
    DocumentListView,
    DocumentUploadView,
    FrontendInfoView,
)

urlpatterns = [
    path("", DocumentUploadView.as_view(), name="upload_form"),
    path("files/", DocumentListView.as_view(), name="upload_list"),
    path("frontend-info/", FrontendInfoView.as_view(), name="frontend_info"),
    path("api/backend-info/", BackendInfoView.as_view(), name="backend_info"),
]
