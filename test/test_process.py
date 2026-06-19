import json

from helpers.ats_functions import get_item_info
from processes.process_item import process_item
from processes.queue_handler import create_sort_key, retrieve_items_for_queue


def main():
    items = retrieve_items_for_queue()

    sorted_items = sorted(items, key=create_sort_key)

    for item in sorted_items:
        reference, data = item.values()
        process_item(item_data=data, item_reference=reference)


if __name__ == "__main__":
    main()
