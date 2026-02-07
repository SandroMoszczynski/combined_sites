from django.urls import path, include
from sms_backend import views as backend_views
from sms_api import views as api_view
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('o/', include('oauth2_provider.urls', namespace='oauth2_provider')),
]

# Pages
urlpatterns += [
    path('' , backend_views.HomePage.as_view(), name='index'),
    path('about', backend_views.AboutView.as_view(), name='about'),
    path('cpp_project', backend_views.CppProjectView.as_view(), name='cpp_project'),
    path('python_project', backend_views.PythonProjectView.as_view(), name='python_project'),
    path('cv', backend_views.CVView.as_view(), name='cv'),
    path('hobbies', backend_views.HobbiesView.as_view(), name='hobbies'),
    path('programming', backend_views.ProgrammingView.as_view(), name='programming'),
]  + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Internal endpoints
urlpatterns += [
    path("show_latest_pdf/<str:tag>/", backend_views.pdf_view, name="show_latest_pdf")
]

app_name = 'sms_api'

public_urls_v1 = [
    path('happy_message', api_view.return_happy_message, name='happy_message'),
]

urlpatterns += [
    path('api/public/v1/', include((public_urls_v1, 'api'), namespace='public_v1')),
]