from curl_cffi import requests
from encode_a import sign_a, check
from decode_img import TextDecoder
from recognize_captcha import find_and_save_longest_frame, recognize


headers = {
    "accept": "application/json, text/javascript, */*; q=0.01",
    "accept-language": "zh-CN,zh;q=0.9",
    "cache-control": "no-cache",
    "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
    "origin": "https://match2025.yuanrenxue.cn",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "referer": "https://match2025.yuanrenxue.cn/match2025/topic/1",
    "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": "\"Windows\"",
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
    "x-requested-with": "XMLHttpRequest"
}
cookies = {
    # "sessionid": "xdk0c6svg4rcrbrhs0sj608kblsnmfk6",
}
session = requests.Session(http_version=2)
r1 = requests.get("https://match2025.yuanrenxue.cn/match2025/topic/1", headers=headers, cookies=cookies,
                 impersonate="chrome124")
session.cookies.update(r1.cookies)

url = "https://match2025.yuanrenxue.cn/match2025/topic/1_captcha_jpg"
data = {
    "a": sign_a()
}
response = session.post(url, headers=headers, data=data)
print(session.cookies)

print(response.json())

img, l = TextDecoder(response.json())
with open('captcha.gif', 'wb') as f:
    f.write(img)

find_and_save_longest_frame('captcha.gif')
result = recognize('longest_frame.png')
check_data = {
    "text": check(result, l)
}
# check_data = urlencode(check_data)
print(check_data)

check_url = 'https://match2025.yuanrenxue.cn/match2025/topic/1_captcha_check'

headers = {
    "Host": "match2025.yuanrenxue.cn",
    "Connection": "keep-alive",
    "Content-Length": "33",
    "sec-ch-ua-platform": "\"Windows\"",
    "X-Requested-With": "XMLHttpRequest",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "sec-ch-ua-mobile": "?0",
    "Origin": "https://match2025.yuanrenxue.cn",
    "Sec-Fetch-Site": "same-origin",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Dest": "empty",
    "Referer": "https://match2025.yuanrenxue.cn/match2025/topic/1",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "zh-CN,zh;q=0.9",
    # "Cookie": "sessionid=xdk0c6svg4rcrbrhs0sj608kblsnmfk6; Hm_lvt_3e4ffd7a3b6387fe4632831f1230b518=1749473599,1749555012,1749611334,1749694198; HMACCOUNT=BD50916188E7CCBC; Hm_lpvt_3e4ffd7a3b6387fe4632831f1230b518=1749743568"
}
session.headers.clear()
session.headers.update(headers)

response = session.post(check_url, headers=headers, data=check_data)
print(response.json())
