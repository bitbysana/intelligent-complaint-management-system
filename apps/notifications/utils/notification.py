from enum import Enum


class NotificationSeverity(Enum):

    INFO = "info"
    WARNING = "warning"
    ERROR = "error"

    def __str__(self):
        return self.name

    @classmethod
    def choices(cls):
        return [(type.value, type.name) for type in cls]
