from bs4 import BeautifulSoup
import requests
base_link = "https://umamusu.wiki/List_of_Characters"
response = requests.get(base_link)

soup = BeautifulSoup(response.text, 'html.parser')
main_content = soup.find_all("div", class_="mw-content-ltr mw-parser-output")[0].find_all("div")[3] #don't ask me why it's 3 instead of 2 cuz idk
#this essentialy yoiniks that class, then yoinks the stuff from the third div(what i'm interesting in)
umas_divs = main_content.find_all("div",class_="icon-box")
umas = []
for i in  umas_divs:
    umas.append(i.find_all("div",class_="name-box overflow")[0].find_all("a")[0].text)
with open("umaList.txt","w") as umalist:
    umalist.write('\n'.join(umas))