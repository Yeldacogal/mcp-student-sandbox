LOG_FILE = "log.txt"
MULTIPLIER = 1.15


def _calculate_value(item):
    return item * MULTIPLIER


def _format_total_message(value):
    return f"Total: {value:.2f}"


def _append_log(results):
    with open(LOG_FILE, "a") as log_file:
        log_file.write(str(results) + "\n")


def process_data(data):
    results = []
    for item in data:
        value = _calculate_value(item)
        print(_format_total_message(value))
        results.append(value)

    _append_log(results)
    return results
