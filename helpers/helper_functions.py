from datetime import date
from decimal import Decimal


def value_formatter(value):
    """Formatterer enkeltværdier til JSON-/HTML-venlige typer."""
    if isinstance(value, date):
        return value.strftime("%d-%m-%Y")
    elif isinstance(value, Decimal):
        return int(value)
    elif isinstance(value, set):
        return [value_formatter(v) for v in value]
    elif isinstance(value, dict):
        return dict_formatter(value)
    elif isinstance(value, (list, tuple)):
        return [value_formatter(v) for v in value]
    return value


def dict_formatter(input_dict):
    return_dict = {k: value_formatter(v) for k, v in input_dict.items()}

    return return_dict
