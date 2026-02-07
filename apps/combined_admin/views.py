from django.views.generic import FormView
from combined_admin.forms import FileForm
import csv
from combined_admin.models import WildMagicTable
from django.urls import reverse_lazy

class UploadFileView(FormView):
    form_class=FileForm
    template_name="upload_csv.html"
    success_url=reverse_lazy("admin:index")

    def form_valid(self, form:FileForm):
        with open(form.file) as csv_file:
            csv_reader = csv.reader(csv_file, delimiter=',')
            for i, line in enumerate(csv_reader):
                if i == 0:
                    continue
                a, created = WildMagicTable.objects.get_or_create(
                    dice_value = line[0],
                    effect = line[1],
                    urls = line[2]
                )
        return super().form_valid(form)
