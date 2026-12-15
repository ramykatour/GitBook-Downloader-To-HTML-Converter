import os
import sys
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

REQUEST_TIMEOUT = 30
IGNORED_PREFIXES = ("#", "mailto:", "tel:", "javascript:", "data:")

def output_name(url, used_names):
    path = urlparse(url).path.strip("/")
    if path.endswith(".html"):
        path = path[: -len(".html")]
    base = path.replace("/", "_") or "index"
    name = base
    suffix = 2
    while name in used_names:
        name = f"{base}-{suffix}"
        suffix += 1
    used_names.add(name)
    return name


def write_page(html, destination):
    with open(destination, "w", encoding="utf-8") as file:
        file.write(html)
    print(f"Web page saved as {destination}")


def save_page(url, destination):
    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        write_page(response.text, destination)
    except requests.exceptions.RequestException as error:
        print(f"An error occurred: {error}")


def linked_urls(html, base_url):
    host = urlparse(base_url).netloc
    urls = []
    for link in BeautifulSoup(html, "html.parser").find_all("a"):
        href = (link.get("href") or "").strip()
        if not href or href.lower().startswith(IGNORED_PREFIXES):
            continue
        full_url = urljoin(base_url, href).split("#")[0]
        parsed = urlparse(full_url)
        if parsed.scheme not in ("http", "https") or parsed.netloc != host:
            continue
        if full_url not in urls:
            urls.append(full_url)
    return urls


def convert(base_url, output_directory):
    try:
        response = requests.get(base_url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        print(f"An error occurred: {error}")
        return
    os.makedirs(output_directory, exist_ok=True)
    used_names = set()
    start_name = output_name(base_url, used_names)
    write_page(response.text, os.path.join(output_directory, start_name + ".html"))
    for url in linked_urls(response.text, base_url):
        name = output_name(url, used_names)
        save_page(url, os.path.join(output_directory, name + ".html"))


def main():
    if len(sys.argv) != 3:
        print("Usage: python convert_gitbook_to_html.py <gitbook_url> <output_directory>")
        sys.exit(1)
    convert(sys.argv[1], sys.argv[2])


if __name__ == "__main__":
    main()
