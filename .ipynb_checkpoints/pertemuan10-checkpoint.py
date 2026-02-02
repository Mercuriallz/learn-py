# import request
# from bs4 import BeautifulSoup
# import pandas as pd

# url = "https://news.ycombinator.com"

# response = request.get(url)

# soup = BeautifulSoup(response.text, "html.parser")

# titles = soup.select(".titleline a")

# data = []
# for t in title:
#     data.append({
#         "title": t.text,
#         "link": t["href"]
#     })
#     df = pd.DataFrame(data)
#     df.head()

import pandas as pd
import matplotlib.pyplot as plt

url = "https://www.worldometers.info/world-population/population-by-country"

tables = pd.read_html(url) 
df = tables [0]

df.head()

top10 = df.nlargest(10, "Population 2025")

plt.figure(figsize=(10,6))
plt.bar(top10["Country (or dependency)"], top10["Population 2025"])
# pltxticks(rotation=45, ha="right")
plt.xticks(rotation=45, ha="right")
plt.title("10 Negara dengan Populasi 2025 Terbesar")
plt.xlabel("Populasi (Juta)")
plt.ylabel("Negara")

plt.show()


