from .complain import ComplainForm


class PostForm(ComplainForm):
    class Meta(ComplainForm.Meta):
        fields = (
            "complain_title",
            "country",
            "division",
            "province",
            "district",
            "address",
            "complain_description",
            "complain_image",
        )
