import requests
from bs4 import BeautifulSoup
from pathlib import Path
import re

#fixes uma names so that they will be correct on url
def fixNames():
    for i in range(len(umas)):
        umaName = umas[i].split()
        urlumaname = ""
        for j in umaName: 
            for k in j:
                if re.fullmatch(r"[a-zA-Z]+",k):
                    urlumaname += k.lower()
        umas[i] = urlumaname

def jpNameGrab(soup):
    return soup.find_all("div",class_="name font-weight-bold")[0].text

def listCheck(jpName,imgList):
    conceptKangi ="原案"
    for i in imgList: 
        if(i.find_all("img")[0].get("alt") == f"{jpName} {conceptKangi}"):
            return i.find_all("img")[0].get("src")
        
    return None
        
def yoink(name):
    umaurl = base_url + name
    response = requests.get(umaurl)
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text,"html.parser")
    charactercrap = soup.find_all("div", class_="character-detail__wrapper")[0]
    jpNameSoup = charactercrap.find_all("div", class_="character-detail__text")[0]
    jpName = jpNameGrab(jpNameSoup)
    imageSoup = charactercrap.find_all("div",class_="character-detail__visual")[0]
    imageList = imageSoup.find_all("ul",class_="splide__list")[0].find_all("li")
    imgLink = listCheck(jpName,imageList)
    if imgLink == None:
        return None
    path = Path(f"images/{name}Concept.png")
    imgdata = requests.get(str(imgLink)).content
    path.write_bytes(imgdata)
    
    
    

base_url = "https://umamusume.jp/character/"
umas = Path("umaList.txt").read_text().splitlines()
fixNames()
for i in umas:
    yoink(i)
