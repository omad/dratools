from bs4 import BeautifulSoup
import sys

def remove_elements(soup, selectors):
    for selector in selectors:
        for element in soup.select(selector):
            element.decompose()

if len(sys.argv) != 3:
    print("Usage: python format_html.py input.html output.html")
    sys.exit(1)

input_file = sys.argv[1]
output_file = sys.argv[2]

with open(input_file, 'r', encoding='utf-8') as file:
    soup = BeautifulSoup(file, 'lxml')

# Selectors for elements to remove
selectors_to_remove = [
    'script',
    'style',
    'link',
    'header',
    'footer',
    'meta',
    'div.header-main',
    'div#hidden-dialogs'
]

remove_elements(soup, selectors_to_remove)

with open(output_file, 'w', encoding='utf-8') as file:
    file.write(soup.prettify())

print(f"Formatted HTML written to {output_file}")
