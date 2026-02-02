
import requests
from bs4 import BeautifulSoup
import pandas as pd

# url WEB Contoh
url = "https://news.ycombinator.com/"

# Request ke web
response = requests.get(url)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

titles = soup.select(".titleline a")

data = []
for t in titles:
    data.append({
        "title": t.text,
        "link": t['href']
    })
df = pd.DataFrame(data)
df.head()