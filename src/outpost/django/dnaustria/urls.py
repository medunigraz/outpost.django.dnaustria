from django.urls import path

from . import views

app_name = "dnaustria"

urlpatterns = [
    path("", views.DataView.as_view(), name="data"),
]
