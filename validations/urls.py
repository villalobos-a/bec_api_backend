from django.urls import path
from .views import ValidationListCreateView, ValidationDetailView
from files_app.views import ValidationFileUploadView

urlpatterns = [
    path("validations", ValidationListCreateView.as_view()),
    path("validations/<int:id>", ValidationDetailView.as_view()),
    path("validations/<int:id>/file", ValidationFileUploadView.as_view()),
]