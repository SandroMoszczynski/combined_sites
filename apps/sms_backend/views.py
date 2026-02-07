from django.http import FileResponse, Http404
from combined_admin.models import Files
from django.views.generic import TemplateView

# Create your views here.

def pdf_view(request, tag):
    file = Files.objects.filter(tag=tag).latest()
    try:
        return FileResponse(open(file.file.path, 'rb'), content_type = 'application/pdf')
    except FileNotFoundError:
        raise Http404
    
class HomePage(TemplateView):
    template_name = "index.html"

class AboutView(TemplateView):
    template_name = "about.html"

class CppProjectView(TemplateView):
    template_name = "cpp_project.html"

class PythonProjectView(TemplateView):
    template_name = "python_project.html"

class CVView(TemplateView):
    template_name = "cv.html"

class HobbiesView(TemplateView):
    template_name = "hobbies.html"

class ProgrammingView(TemplateView):
    template_name = "programming.html"