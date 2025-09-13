# -*- coding: utf-8 -*-
"""
Created on Sat Jul 19 19:51:31 2025

@author: kmanc
"""

import requests
from bs4 import BeautifulSoup


# Scrape the content
url = 'https://avatar.fandom.com/wiki/Aang'
headers = {'User-Agent': 'Mozilla/5.0'}
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

# Get the main content block
content_div = soup.find('div', class_='mw-parser-output')

# Grab the first paragraph (often the summary)
if content_div:
    first_para = content_div.find('p')
    if first_para:
        print(first_para.text.strip())
    else:
        print("No paragraph found.")
else:
    print("Page layout not detected.")
