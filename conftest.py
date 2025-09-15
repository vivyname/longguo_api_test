import pytest
import requests
import os



@pytest.fixture(scope="session")
def get_token_data():
    url=os.getenv("base_url")+"roncoo-pay-web-boss/dwz/dwz.frag.xml?_=1757852202767"
    print(url)
    res=requests.get(url,timeout=5)
    cookies=res.cookies
    with open('./data/cookies.txt','w') as f:
        f.write(str(cookies))

    print(res.text)