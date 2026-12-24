from django.contrib import admin

from .models import Complain, RelevantDepartment, DistrictLevel, ProvencialLevel


@admin.register(RelevantDepartment)
class RelevantDepartmentAdmin(admin.ModelAdmin):
    list_display = (
        "department_name",
        "department_type",
        "country",
        "province",
        "district",
        "no_of_complains_received",
        "no_of_complains_solved",
        "created_at",
        "updated_at",
    )
    list_filter = ("country", "province", "district", "department_type")
    search_fields = ("department_name", "district", "province")
    readonly_fields = (
        "created_at",
        "updated_at",
        "no_of_complains_received",
        "no_of_complains_solved",
    )


@admin.register(Complain)
class ComplainAdmin(admin.ModelAdmin):
    list_display = (
        "complain_id",
        "complain_title",
        "author",
        "relevant_department",
        "priority",
        "agree_to_response",
        "created_at",
        "updated_at",
    )
    list_filter = ("priority", "province", "district", "country", "agree_to_response")
    search_fields = ("complain_id", "complain_title", "author__username", "address")
    readonly_fields = ("created_at", "updated_at", "response_at")


@admin.register(DistrictLevel)
class DistrictLevelAdmin(admin.ModelAdmin):
    list_display = (
        "head_rank",
        "division",
        "country",
        "province",
        "district",
        "created_at",
        "updated_at",
    )
    list_filter = ("country", "province", "district", "division")
    search_fields = ("head_rank", "district", "province")
    readonly_fields = (
        "created_at",
        "updated_at",
    )


@admin.register(ProvencialLevel)
class ProvencialLevelAdmin(admin.ModelAdmin):
    list_display = (
        "head_rank",
        "division",
        "country",
        "province",
        "created_at",
        "updated_at",
    )
    list_filter = ("country", "province", "division")
    search_fields = ("head_rank", "district", "province")
    readonly_fields = (
        "created_at",
        "updated_at",
    )
