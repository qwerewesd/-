"""
  * @Author ius.
  * @Date 2025/6/7
  * @File main.py
  * @Contact qaq.al
"""
import base64
import random
import time

import cv2
import numpy as np
import requests


class CryptoParams:
    SBOX = [
        1, 88, 132, 233, 162, 39, 185, 237, 238, 159, 164, 76, 59, 144, 97, 94,
        214, 196, 213, 221, 65, 116, 49, 222, 224, 63, 51, 118, 157, 106, 53, 45,
        191, 58, 253, 71, 148, 254, 131, 40, 43, 57, 13, 128, 178, 30, 46, 226,
        183, 67, 243, 44, 6, 192, 172, 29, 32, 210, 82, 170, 142, 19, 231, 127,
        161, 146, 168, 195, 105, 69, 249, 246, 26, 151, 215, 190, 92, 245, 86, 4,
        112, 109, 11, 50, 99, 96, 176, 117, 95, 244, 198, 177, 87, 169, 68, 153,
        229, 5, 110, 89, 218, 137, 12, 7, 104, 54, 119, 21, 101, 155, 28, 211,
        123, 34, 93, 2, 166, 230, 108, 42, 209, 75, 187, 14, 78, 41, 251, 240,
        189, 115, 135, 252, 236, 60, 202, 70, 134, 100, 174, 9, 38, 33, 22, 17,
        121, 201, 8, 239, 182, 47, 167, 179, 147, 173, 98, 152, 216, 203, 73,
        150, 165, 223, 206, 138, 188, 199, 31, 74, 205, 242, 27, 125, 248, 81,
        20, 255, 114, 139, 36, 61, 56, 145, 48, 16, 225, 83, 219, 62, 85, 126,
        208, 0, 160, 171, 181, 102, 184, 23, 3, 140, 15, 250, 133, 113, 241,
        141, 52, 163, 156, 80, 111, 90, 220, 143, 120, 84, 175, 217, 18, 186,
        25, 79, 37, 154, 207, 180, 136, 64, 204, 158, 24, 193, 234, 72, 35,
        129, 55, 232, 228, 149, 91, 122, 77, 212, 200, 235, 103, 124, 130,
        247, 66, 10, 107, 227, 194, 197
    ]
    ROUND_KEYS = [
        71273853, 2008715155, 2023534942, 4068148403, 4271297986, 3985097575,
        4249877446, 3650934003, 86888268, 2377299641, 676152382, 1328846744,
        2377008672, 2003526700, 1276278588, 3251650253, 2050718423, 855985561,
        3406453630, 891402436, 1088422844, 2555710248, 2204722429, 285861725,
        1858091327, 1152810995, 4045056524, 144737900, 1864177124, 3172438407,
        2988070373, 1574635448
    ]


def encrypt(key, text, con=0):
    print(key, text)
    if con == 1:
        key = key.encode('utf-8')
        text = text.encode('utf-8')

    S = bytearray(256)
    key_array = bytearray(256)
    result = bytearray(len(text))

    for i in range(256):
        S[i] = 255 - i

    for i in range(256):
        key_array[i] = key[i % len(key)]

    j = 0
    for i in range(256):
        j = (j + S[i] + key_array[i]) & 255
        S[i], S[j] = S[j], S[i]

    i = k = 0
    for n in range(len(text)):
        i = (i + 1) & 255
        k = (k + S[i]) & 255
        S[i], S[k] = S[k], S[i]
        t = S[(S[i] + S[k]) & 255]
        result[n] = text[n] ^ t

    return result


def generate_random_hex(length=16):
    hex_chars = "0123456789abcdef"
    return ''.join(random.choice(hex_chars) for _ in range(length))


def bytes_to_hex_string(bytes_list):
    return ''.join(f"{byte:02x}" for byte in bytes_list)


def hex_to_bytes(hex_string):
    return bytearray(int(hex_string[i:i + 2], 16) for i in range(0, len(hex_string), 2))


def decode_array(data):
    result = []
    for i in range(0, len(data), 4):
        chunk = data[i:i + 4]
        val = 0
        for j, byte in enumerate(chunk):
            val |= (byte << (8 * (3 - j)))
        result.append(val)
    return result


def rol32(x, n):
    return ((x << n) & 0xFFFFFFFF) | (x >> (32 - n))


def to_int32(x):
    return x - (1 << 32) if x >= (1 << 31) else x


def expand_key(initial_state, round_keys, ais, total_words=36):
    state = initial_state.copy()
    c = 0
    while len(state) < total_words:
        init_value = state[c]
        temp = state[c + 1]
        temp = to_int32(to_int32(temp) ^ to_int32(state[-2]))
        temp = to_int32(to_int32(temp) ^ to_int32(state[-1]))
        temp = to_int32(to_int32(temp) ^ to_int32(round_keys[c]))
        b0 = (temp >> 24) & 0xFF
        b1 = (temp >> 16) & 0xFF
        b2 = (temp >> 8) & 0xFF
        b3 = temp & 0xFF
        s0 = ais[b0]
        s1 = ais[b1]
        s2 = ais[b2]
        s3 = ais[b3]
        new_val1 = (s0 << 24) | (s1 << 16) | (s2 << 8) | s3
        new_val2 = rol32(new_val1, 2)
        new_val3 = to_int32(to_int32(new_val1) ^ to_int32(new_val2))
        new_val4 = rol32(new_val1, 10)
        new_val5 = to_int32(to_int32(new_val3) ^ to_int32(new_val4))
        new_val6 = rol32(new_val1, 18)
        new_val7 = to_int32(to_int32(new_val5) ^ to_int32(new_val6))
        new_val8 = rol32(new_val1, 24)
        new_val9 = to_int32(to_int32(new_val7) ^ to_int32(new_val8))
        final_val = to_int32(to_int32(init_value) ^ to_int32(new_val9))
        state.append(final_val)
        c += 1
    return state


def four_to_sixteen(int_list):
    byte_list = []
    for x in int_list:
        byte_list.append((x >> 24) & 0xFF)
        byte_list.append((x >> 16) & 0xFF)
        byte_list.append((x >> 8) & 0xFF)
        byte_list.append(x & 0xFF)
    return byte_list


def string_to_bytes(text):
    bytes_list = []
    for char in text:
        code_point = ord(char)
        if code_point < 128:
            bytes_list.append(code_point)
        else:
            char_bytes = char.encode('utf-8')
            bytes_list.extend(list(char_bytes))
    while len(bytes_list) % 4 != 0:
        bytes_list.append(0)
    return bytes_list


def sm4_encrypt(plaintext, sbox, round_keys):
    data_bytes = string_to_bytes(plaintext)
    initial_state = decode_array(data_bytes)
    expanded = expand_key(initial_state, round_keys, sbox, 36)
    last_four = [expanded[-1], expanded[-2], expanded[-3], expanded[-4]]
    byte_list = four_to_sixteen(last_four)
    return bytes_to_hex_string(byte_list)


def to_image(image_data):
    np_array = np.frombuffer(image_data, np.uint8)
    image = cv2.imdecode(np_array, cv2.IMREAD_GRAYSCALE)
    return image


def identify_gap(bg, tp, out):
    bg_edge = cv2.Canny(bg, 100, 200)
    tp_edge = cv2.Canny(tp, 100, 200)
    bg_pic = cv2.cvtColor(bg_edge, cv2.COLOR_GRAY2RGB)
    tp_pic = cv2.cvtColor(tp_edge, cv2.COLOR_GRAY2RGB)
    res = cv2.matchTemplate(bg_pic, tp_pic, cv2.TM_CCOEFF_NORMED)
    _, _, _, max_loc = cv2.minMaxLoc(res)
    th, tw = tp_pic.shape[:2]
    tl = max_loc
    br = (tl[0] + tw, tl[1] + th)
    cv2.rectangle(bg, tl, br, (0, 0, 255), 1)
    cv2.imwrite(out, bg)
    return tl[0]


def resize_image(original_image_path, new_width):
    original_image = original_image_path
    height, width = original_image.shape[:2]
    scale_factor = new_width / width
    resized_image = cv2.resize(original_image, (new_width, int(height * scale_factor)))
    return resized_image


def base64_to_image(base64_string):
    if "base64," in base64_string:
        header, base64_data = base64_string.split("base64,", 1)
    else:
        base64_data = base64_string
    try:
        img_data = base64.b64decode(base64_data)
        np_arr = np.frombuffer(img_data, np.uint8)
        image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        return image
    except Exception as e:
        print(f"Error decoding Base64 string: {e}")
        return None


def pointJson(originalImageBase64, jigsawImageBase64):
    # resized_image = resize_image(base64_to_image(originalImageBase64), 526)
    # resized_image_2 = resize_image(base64_to_image(jigsawImageBase64), 47)
    resized_image = base64_to_image(originalImageBase64)
    resized_image_2 = base64_to_image(jigsawImageBase64)
    missing_block_x = identify_gap(resized_image, resized_image_2, "1.png")
    return missing_block_x


def get_request_headers():
    return {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
        'Accept': "application/json, text/javascript, */*; q=0.01",
        'accept-language': "zh-CN,zh;q=0.9",
        'cache-control': "no-cache",
        'origin': "https://match2025.yuanrenxue.cn",
        'pragma': "no-cache",
        'priority': "u=1, i",
        'referer': "https://match2025.yuanrenxue.cn/match2025/topic/2",
        'sec-ch-ua': "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
        'sec-ch-ua-mobile': "?0",
        'sec-ch-ua-platform': "\"Windows\"",
        'sec-fetch-dest': "empty",
        'sec-fetch-mode': "cors",
        'sec-fetch-site': "same-origin",
        'x-requested-with': "XMLHttpRequest",
        'Cookie': "sessionid=xdk0c6svg4rcrbrhs0sj608kblsnmfk6; Hm_lvt_3e4ffd7a3b6387fe4632831f1230b518=1749211786; HMACCOUNT=27D560F5B986BC33; Hm_lpvt_3e4ffd7a3b6387fe4632831f1230b518=1749277109"
    }


def base64_to_content(base64_string):
    if ',' in base64_string:
        base64_string = base64_string.split(',')[1]

    content = base64.b64decode(base64_string)
    return content


count = 0

def main():
    global count
    urlIndex = "https://match2025.yuanrenxue.cn/match2025/topic/2"
    requests.get(urlIndex, headers=get_request_headers())
    urlLogo = "https://match2025.yuanrenxue.cn/match2025/logo"
    requests.get(urlLogo, headers=get_request_headers())
    key = generate_random_hex()
    user_agent = f'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36{int(time.time() * 1000)}'
    encrypted_data = encrypt(key, user_agent, 1)
    hex_result = bytes_to_hex_string(encrypted_data) + key
    data = {'mmc': hex_result}
    try:
        response = requests.post('https://match2025.yuanrenxue.cn/match2025/topic/2_captcha_jpg',
                                 headers=get_request_headers(), data=data, )
        response_data = response.json()
        data1 = response_data["data1"]
        data2 = response_data["data2"]
        x = pointJson(data2, data1)
        yy = key.encode('utf-8')
        l = hex_to_bytes(response_data["洋芋粑"])
        ff = encrypt(yy, l)
        print("my tim: ", get_ts_transform(key, response_data["洋芋粑"]))
        try:
            tim = ff.decode('utf-8')
            print(tim)
        except UnicodeDecodeError:
            tim = ff.decode('utf-8', errors='ignore')
        d = tim[10:]
        t = tim[:9]
        jiami = f"{x}|{d}{str(int(t) + 1)}"
        print(jiami)
        my_jiami = get_p_str(x, tim)
        print("my jiami: ", my_jiami)
        final_result = sm4_encrypt(jiami, CryptoParams.SBOX, CryptoParams.ROUND_KEYS)
        url = "https://match2025.yuanrenxue.cn/match2025/topic/2_captcha_check"
        payload = {
            'yaseila梁非凡': final_result
        }
        print(final_result)
        print("my final_result: ", get_verify_params(my_jiami))
        response = requests.post(url, data=payload, headers=get_request_headers())
        print(response.text)
        if response.json().get('msg') == "success":
            count = count + 1
            print(count)
            return None
        return None

    except Exception as e:
        print(f"请求出错: {e}")
        return None


if __name__ == "__main__":
    from getCaptcha import get_ts_transform, get_p_str, get_verify_params
    for i in range(100):
        main()
        #请我吃洋芋=-=
    # jiami = "295|71175377271"
    # print(sm4_encrypt(jiami, CryptoParams.SBOX, CryptoParams.ROUND_KEYS))
