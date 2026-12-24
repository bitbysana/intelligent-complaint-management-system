from django import forms

from .base import StyledFormMixin
from ..models import Complain, RelevantDepartment


class ComplainForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Complain
        fields = (
            "complain_title",
            "complain_type",
            "priority",
            "country",
            "division",
            "province",
            "district",
            "address",
            "complain_description",
            "complain_image",
        )
        labels = {
            "complain_title": "Title",
            "complain_type": "Complaint type",
            "complain_description": "Description",
            "complain_image": "Image",
        }
        widgets = {
            "address": forms.TextInput(),
            "complain_image": forms.FileInput(attrs={"accept": "image/*"}),
            "complain_description": forms.Textarea(attrs={"rows": 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["complain_image"].required = True


class DepartmentChoiceForm(forms.Form):
    department_id = forms.ModelChoiceField(
        queryset=RelevantDepartment.objects.none(),
        error_messages={
            "required": "Please choose a department.",
            "invalid_choice": "This department does not serve the location of your complaint.",
        },
    )

    def __init__(self, *args, departments, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["department_id"].queryset = departments


class ResponseForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Complain
        fields = ("response_title", "response_picture")
        labels = {
            "response_title": "Response",
            "response_picture": "Image",
        }
        widgets = {
            "response_picture": forms.FileInput(attrs={"accept": "image/*"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["response_title"].required = True
