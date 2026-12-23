from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from students import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.student_list, name="student_list"),
    path("add/", views.student_create, name="student_create"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
