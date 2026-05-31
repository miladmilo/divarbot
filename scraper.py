from http.client import responses

import requests
from bs4 import BeautifulSoup
import re
def get_avg(query):
    headers={'User-Agent': 'Mozilla/5.0'}
    url = f'https://divar.ir/s/tehran?q={query}'
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        return None


    soup = BeautifulSoup(response.text, 'html.parser')
    price_list=[]
    items=soup.find_all('div')

    for item in items:
        text = item.text

        match = re.search(r'(\d[\d,]*)\s*تومان', text)
        if match:
            price_text = match.group(1).replace(',','')
            try:
                price =int(price_text)
                price_list.append(price)

            except:
                continue

        if len(price_list) >= 20:
             break

        if not price_list:
            return None


        return round(sum(price_list)/len(price_list))





