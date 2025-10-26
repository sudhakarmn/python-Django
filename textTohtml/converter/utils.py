import csv
import os
import datetime
from django.conf import settings
import html
import json

def save_to_csv(input_text, output_html, username):
    csv_path = os.path.join(settings.BASE_DIR, 'conversion_history.csv')
    file_exists = os.path.exists(csv_path)

    with open(csv_path, mode='a', encoding='utf-8', newline='') as file:
        fieldnames = ['username', 'input_text', 'output_html', 'timestamp']
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            'username': username,
            'input_text': input_text,
            'output_html': output_html,
            'timestamp': str(datetime.datetime.now())
        })


def convert_to_html(input_text):
    """
    Converts plain text to HTML by wrapping each non-empty line in <p> tags.
    Escapes special characters to prevent HTML injection.
    """
    import html

    lines = input_text.split("\n")
    html_lines = [f"<p>{html.escape(line.strip())}</p>" for line in lines if line.strip()]
    return "\n".join(html_lines)


def save_history_to_file(user, input_text, output_html):
    history_dir = os.path.join(settings.BASE_DIR, 'user_history')
    os.makedirs(history_dir, exist_ok=True)

    file_path = os.path.join(history_dir, f"{user.username}.json")

    entry = {
        "input_text": input_text,
        "output_html": output_html,
        "timestamp": str(datetime.datetime.now())
    }

    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            data = json.load(f)
    else:
        data = []

    data.append(entry)

    with open(file_path, 'w') as f:
        json.dump(data, f, indent=2)