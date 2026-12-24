from enum import Enum


class EmailTemplate(str, Enum):
    PASSWORD_RESET = "PASSWORD_RESET"

    def __str__(self):
        return self.value

    @classmethod
    def choices(cls):
        return [(type.value, type.name) for type in cls]
