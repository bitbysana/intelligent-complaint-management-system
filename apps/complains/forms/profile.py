from django import forms

from .base import StyledFormMixin
from ..models import DistrictLevel, ProvencialLevel, RelevantDepartment


class RelevantDepartmentForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = RelevantDepartment
        fields = (
            "department_name",
            "department_type",
            "country",
            "division",
            "province",
            "district",
        )
        labels = {
            "department_name": "Department",
            "department_type": "Category",
        }


class DistrictLevelForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = DistrictLevel
        fields = ("head_rank", "country", "division", "province", "district")
        labels = {"head_rank": "Your rank"}


class ProvencialLevelForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = ProvencialLevel
        fields = ("head_rank", "country", "division", "province")
        labels = {"head_rank": "Your rank"}
