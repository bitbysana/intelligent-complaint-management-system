from shared.enums import EmailTemplate


def get_subject_and_template_name(subject: EmailTemplate, context: dict = None) -> tuple[str, str]:
    match subject:
        case EmailTemplate.PASSWORD_RESET:
            template = "password-reset.html"
            subject = "Reset Your Password"
        case _:
            raise ValueError("Unknown value passed: {}".format(repr(EmailTemplate)))

    return subject, get_email_template(template)


def get_email_template(template_name: str) -> str:
    return "emails/{}".format(template_name)
