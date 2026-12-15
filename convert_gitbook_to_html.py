import os
import sys
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup


def save_page(url, destination):
    try:
        response = requests.get(url)
        response.raise_for_status()
        with open(destination, "w", encoding="utf-8") as file:
            file.write(response.text)
        print(f"Web page saved as {destination}")
    except requests.exceptions.RequestException as error:
        print(f"An error occurred: {error}")


def destination_for(url, output_directory):
    path = urlparse(url).path.lstrip("/").replace("/", "_")
    return os.path.join(output_directory, path + ".html")


def convert(base_url, output_directory):
    try:
        response = requests.get(base_url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        links = soup.find_all("a")
        os.makedirs(output_directory, exist_ok=True)
        for link in links:
            href = link.get("href")
            if href and href.startswith("/"):
                full_url = urljoin(base_url, href)
                save_page(full_url, destination_for(full_url, output_directory))
    except requests.exceptions.RequestException as error:
        print(f"An error occurred: {error}")


def main():
    if len(sys.argv) != 3:
        print("Usage: python convert_gitbook_to_html.py <gitbook_url> <output_directory>")
        sys.exit(1)
    convert(sys.argv[1], sys.argv[2])


if __name__ == "__main__":
    main()
