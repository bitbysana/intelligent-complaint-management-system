from django import forms


class StyledFormMixin:
    widget_classes = {
        forms.Select: "form-select w-full",
        forms.Textarea: "form-textarea w-full",
        forms.FileInput: "form-file w-full",
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            css_class = self.widget_classes.get(type(field.widget), "form-input w-full")
            field.widget.attrs["class"] = css_class

            if isinstance(field.widget, forms.Select):
                label = field.label.lower().removeprefix("your ")
                options = [choice for choice in field.choices if choice[0]]
                field.choices = [("", f"Select {label}"), *options]

    def full_clean(self):
        super().full_clean()

        for name in self.errors.keys() & self.fields.keys():
            attrs = self.fields[name].widget.attrs
            attrs["class"] = f"{attrs['class']} is-invalid"
            attrs["aria-invalid"] = "true"
            attrs["aria-describedby"] = f"id_{name}_error"
