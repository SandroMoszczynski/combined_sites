from django.contrib import admin
from combined_admin import views
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('upload_table', views.UploadFileView.as_view(), name="file_upload")
]
