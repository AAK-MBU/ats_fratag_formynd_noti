"""Module to handle item processing"""

# from mbu_rpa_core.exceptions import ProcessError, BusinessError
from processes.subprocesses.notify import notify_on_case_expiration


def process_item(item_data: dict, item_reference: str):
    """Function to handle item processing"""
    assert item_data, "Item data is required"
    assert item_reference, "Item reference is required"

    notify_on_case_expiration(item_data)
