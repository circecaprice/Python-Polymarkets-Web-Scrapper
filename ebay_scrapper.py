#todo 

#1. Make a request to polymarket.com and get a page
#2. Collect data from each detail page
#3. Collect all links to detail pages fo eahc product 
#4. Write scraped data to a CSV file 

import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import csv

def get_page(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9",
    }
    response = requests.get(url, headers=headers, timeout=20)
    print(response.ok)
    print(response.status_code)

    if not response.ok:
        print("Server responded", response.status_code)
    else: 
        soup = BeautifulSoup(response.text, 'lxml')
    return soup

def get_detail_data(soup): 
    #bet title
    try: 
        title = soup.find_all('h1')
    except: 
        title = ''
    if title:
        print(title[0].get_text(strip=True))
    else:
        print("Title not found")

    #most favored 
    try: 
        favored = soup.find('p', class_='relative overflow-hidden text-ellipsis font-semibold text-base leading-normal mr-auto w-full pr-3 grow max-w-[calc(100vw-2rem-70px)] lg:max-w-[400px] lg:grow-0 lg:[@media(min-width:1024px)_and_(max-width:1080px)]:max-w-[240px] lg:[@media(min-width:1080px)_and_(max-width:1140px)]:max-w-[280px] lg:[@media(min-width:1140px)_and_(max-width:1220px)]:max-w-[320px]')
    except:
        favored = '' 

    if favored:
        print(favored.get_text(strip=True))
    else:
        print("Most favored not found")
    #bet percentages for most favored

    try: 
        percentage = soup.find('p', class_='font-semibold text-heading-2xl text-[28px] text-text-primary')
    except:
        percentage = '' 

    if percentage:
        print(percentage.get_text(strip=True))
    else:
        print("Most favored not found")

    #total trading volumer

    try: 
        trading_volume = soup.find('p', class_='text-text-primary text-[13px] tracking-[-0.09px] font-medium whitespace-nowrap')
    except:
        trading_volume = ''
    
    if trading_volume:
        print(trading_volume.get_text(" ", strip=True))
    else:
        print("Trading volume not found")

    data = {
        "title": title[0].get_text(strip=True) if title else '',
        "most_favored": favored.get_text(strip=True) if favored else '',
        "percentage": percentage.get_text(strip=True) if percentage else '',
        "trading_volume": trading_volume.get_text(" ", strip=True) if trading_volume else ''
    }

    return data 

def get_index_data(soup):
    try:
        links = soup.find_all('a', class_='h-fit w-full relative cursor-pointer group flex')
    except:
        links = []
    urls = [urljoin("https://polymarket.com", item.get('href')) for item in links if item.get('href')]
    print(urls)
    return urls

def write_csv(data, link):
    with open('output.csv', 'a') as csvfile:
        write = csv.writer(csvfile)
        row = [data['title'], data['most_favored'], data['percentage'], data['trading_volume'], link]
        write.writerow(row)

    
def main():
    url = "https://polymarket.com/tech"

    bets = get_index_data(get_page(url))
    for link in bets: 
        data = get_detail_data(get_page(link))
        write_csv(data, link)

if __name__ == '__main__':
    main()