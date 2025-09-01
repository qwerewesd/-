import random
import base64
import time
from io import BytesIO
import cv2

import ddddocr
import numpy as np
from PIL import Image
import requests


# 合并所有字符串片段
combined_str = "0123456789abcdef0123456789abcdef0123456789abcdef6789abcdef789abcdef6789abcdef"

navigator_ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"

def get_headers():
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
        'Cookie': "sessionid=1guiw7om96cm17p1cnvmuvxv0a8ytzj3; Hm_lvt_3e4ffd7a3b6387fe4632831f1230b518=1749211786; HMACCOUNT=27D560F5B986BC33; Hm_lpvt_3e4ffd7a3b6387fe4632831f1230b518=1749277109"
    }


def transform_list(s):
    return [ord(i) for i in s]


def transform_hex(l):
    byte_string = bytes(l)
    hex_string = byte_string.hex()
    return hex_string


def transform_string(s):
    return ''.join(chr(num) for num in s)


def get_s16():
    result = ''
    for i in range(16):
        # 计算随机索引范围
        random_index = random.randint(0, len(combined_str) - 1)
        # 获取随机字符
        result += combined_str[random_index]
    return result


def get_logo_ts(session):
    url = "https://match2025.yuanrenxue.cn/match2025/logo"
    r = session.get(url, headers=get_headers())
    return r.text


def get_124_original(session):
    ts = get_logo_ts(session)
    return navigator_ua + ts


def get_124_transform(s16, s124):
    # s16: get_s16() 的值
    # s124 get_s124_original() 的值
    l_16 = transform_list(s16) * 16
    l_256 = list(range(255,-1,-1))

    yrx = 0
    for idx in range(256):
        yrx = yrx + l_256[idx] + l_16[idx] & 255
        l_256[idx], l_256[yrx] = l_256[yrx], l_256[idx]

    # print(l_256)
    l_124 = transform_list(s124)
    new_l_124 = [0] * 124
    t = 0
    for idx in range(124):
        t = t + l_256[idx+1] & 255
        l_256[idx+1], l_256[t] = l_256[t], l_256[idx+1]
        v_xor = l_256[l_256[idx+1] + l_256[t] & 255]
        new_l_124[idx] = l_124[idx] ^ v_xor
    return new_l_124


def get_ts_transform(s16, s13):
    # s16: get_s16() 的值
    # s124 get_s124_original() 的值

    l_16 = transform_list(s16) * 16
    l_256 = list(range(255,-1,-1))

    flag = 0

    yrx = 0
    for idx in range(256):
        yrx = yrx + l_256[idx] + l_16[idx] & 255
        l_256[idx], l_256[yrx] = l_256[yrx], l_256[idx]

    # print(l_256)
    s13 = [s13[i:i+2] for i in range(0, len(s13), 2)]
    l_13 = []
    for hex_pair in s13:
        byte_value = int(hex_pair, 16)
        l_13.append(byte_value)
    # print(l_13)
    if len(l_13) < 13:
        l_13.append(0)
        flag = 1
    new_l_13 = [0] * 13
    t = 0
    for idx in range(13):
        t = t + l_256[idx+1] & 255
        l_256[idx+1], l_256[t] = l_256[t], l_256[idx+1]
        v_xor = l_256[l_256[idx+1] + l_256[t] & 255]
        new_l_13[idx] = l_13[idx] ^ v_xor
    # print("ts: ", new_l_13)
    if flag == 1:
        return bytearray(new_l_13)[:-1]
    return bytearray(new_l_13)



def deobfuscate_js_logic(number_list, suffix_string):
    """
    将一个数字列表转换为一个由两位十六进制表示的字符串，
    并在末尾拼接一个后缀字符串。
    Args:
        number_list (list or iterable): 包含数字的列表或可迭代对象。
        suffix_string (str): 要拼接到结果末尾的字符串。
    Returns:
        str: 转换并拼接后的十六进制字符串。
    """
    hex_parts = []
    for num in number_list:
        # 将数字转换为十六进制字符串，并去除 '0x' 前缀
        hex_str = hex(num)[2:]
        # print(hex_parts)

        # 使用 zfill(2) 在前面补零，确保是两位
        # 16进制的数字范围是0-255，对应00-ff
        padded_hex_str = hex_str.zfill(2)

        hex_parts.append(padded_hex_str)

    # 将所有十六进制部分拼接起来
    concatenated_hex = "".join(hex_parts)

    # 拼接最终的后缀字符串
    final_result = concatenated_hex + suffix_string

    return final_result


def get_captcha(session):
    s16 = get_s16()
    s124 = get_124_transform(s16, get_124_original(session))
    mmc = deobfuscate_js_logic(s124, s16)

    url = "https://match2025.yuanrenxue.cn/match2025/topic/2_captcha_jpg"
    data = {
        "mmc": mmc
    }
    response = session.post(url, headers=get_headers(), data=data)
    print(response.text)

    # ts = transform_string(get_ts_transform(s16, response.json()["洋芋粑"]))
    ts = get_ts_transform(s16, response.json()["洋芋粑"]).decode('utf-8', errors='ignore')
    return response.json(), ts


def show_img(data):
    image_stream = BytesIO(data)
    # 使用 Pillow 从字节流加载图片
    image = Image.open(image_stream)
    # 显示图片
    image.show()


def recognize_captcha(ocr, data):
    data1 = base64.b64decode(data["data1"][22:])
    data2 = base64.b64decode(data["data2"][22:])
    distance = ocr.slide_match(data1, data2, simple_target=True)
    return distance


uint32 = [71273853, 2008715155, 2023534942, 4068148403, 4271297986, 3985097575, 4249877446, 3650934003, 86888268, 2377299641, 676152382, 1328846744, 2377008672, 2003526700, 1276278588, 3251650253, 2050718423, 855985561, 3406453630, 891402436, 1088422844, 2555710248, 2204722429, 285861725, 1858091327, 1152810995, 4045056524, 144737900, 1864177124, 3172438407, 2988070373, 1574635448]
uint8_256 = [1, 88, 132, 233, 162, 39, 185, 237, 238, 159, 164, 76, 59, 144, 97, 94, 214, 196, 213, 221, 65, 116, 49, 222, 224, 63, 51, 118, 157, 106, 53, 45, 191, 58, 253, 71, 148, 254, 131, 40, 43, 57, 13, 128, 178, 30, 46, 226, 183, 67, 243, 44, 6, 192, 172, 29, 32, 210, 82, 170, 142, 19, 231, 127, 161, 146, 168, 195, 105, 69, 249, 246, 26, 151, 215, 190, 92, 245, 86, 4, 112, 109, 11, 50, 99, 96, 176, 117, 95, 244, 198, 177, 87, 169, 68, 153, 229, 5, 110, 89, 218, 137, 12, 7, 104, 54, 119, 21, 101, 155, 28, 211, 123, 34, 93, 2, 166, 230, 108, 42, 209, 75, 187, 14, 78, 41, 251, 240, 189, 115, 135, 252, 236, 60, 202, 70, 134, 100, 174, 9, 38, 33, 22, 17, 121, 201, 8, 239, 182, 47, 167, 179, 147, 173, 98, 152, 216, 203, 73, 150, 165, 223, 206, 138, 188, 199, 31, 74, 205, 242, 27, 125, 248, 81, 20, 255, 114, 139, 36, 61, 56, 145, 48, 16, 225, 83, 219, 62, 85, 126, 208, 0, 160, 171, 181, 102, 184, 23, 3, 140, 15, 250, 133, 113, 241, 141, 52, 163, 156, 80, 111, 90, 220, 143, 120, 84, 175, 217, 18, 186, 25, 79, 37, 154, 207, 180, 136, 64, 204, 158, 24, 193, 234, 72, 35, 129, 55, 232, 228, 149, 91, 122, 77, 212, 200, 235, 103, 124, 130, 247, 66, 10, 107, 227, 194, 197]


def big_endian_calculation(l: list):
    if len(l) != 16:
        raise ValueError("输入数组必须包含 16 个元素。")

    result_big_endian_ints = []
    chunk_size = 4

    for i in range(0, len(l), chunk_size):
        # 提取当前 4 字节的块
        current_chunk_bytes = l[i: i + chunk_size]

        # 将列表转换为 bytes 对象
        bytes_object = bytes(current_chunk_bytes)

        # 使用 int.from_bytes() 以大端序将其转换为 32 位整数
        # 'big' 指定大端序
        big_endian_int = int.from_bytes(bytes_object, byteorder='big')

        result_big_endian_ints.append(big_endian_int)

    return result_big_endian_ints


def to_signed_32bit(n):
    """
    将 Python 整数（可以是任意大小）转换为其等效的 32 位有符号整数表示。
    这模拟了 JavaScript 的位运算行为。
    """
    # 使用位与 0xFFFFFFFF 来获取 32 位无符号表示
    n_32_bit_unsigned = n & 0xFFFFFFFF

    # 检查第 31 位（0x80000000）是否设置，表示负数
    if (n_32_bit_unsigned & 0x80000000) != 0:
        # 如果符号位设置，它在 32 位有符号上下文中是一个负数。
        # 减去 2^32 (0x100000000) 从无符号转换为有符号。
        return n_32_bit_unsigned - 0x100000000
    else:
        # 否则，它是正数（或零）
        return n_32_bit_unsigned


def p_calculation(r):
    p1 = to_signed_32bit(uint8_256[r >> 24 & 0xFFFFFFFF & 255] << 24)
    p2 = uint8_256[r >> 16 & 0xFFFFFFFF & 255] << 16
    p3 = uint8_256[r >> 8 & 0xFFFFFFFF & 255] << 8
    p4 = uint8_256[r & 0xFFFFFFFF & 255]
    return p1 ^ p2 ^ p3 ^ p4


def s_calculation(p, i):
    s1 = to_signed_32bit(p << 2)
    s2 = p >> 30 & 0xFFFFFFFF
    s3 = (s1 ^ s2) & 0xFFFFFFFF ^ p
    s4 = p >> 22 & 0xFFFFFFFF
    s5 = to_signed_32bit(p << 10)
    s6 = s4 ^ s5
    s7 = s3 ^ s6
    s8 = to_signed_32bit(p << 18)
    s9 = (p >> 14) & 0xFFFFFFFF
    s10 = (s8 ^ s9) & 0xFFFFFFFF
    s11 = to_signed_32bit(s10 ^ s7)
    s12 = to_signed_32bit(p << 24)
    s13 = (p >> 8) & 0xFFFFFFFF
    s14 = (s12 ^ s13) & 0xFFFFFFFF
    s15 = to_signed_32bit(s14 ^ s11)
    s16 = s15 ^ i
    return s16 & 0xFFFFFFFF


def get_liangfeifan_36(s_k):
    s_k = transform_list(s_k)
    # print(s_k)
    k_36 = big_endian_calculation(s_k)
    for _ in range(32):
        r = k_36[1+_] ^ k_36[2+_] ^ k_36[3+_] ^ uint32[_]
        p = p_calculation(r) & 0xFFFFFFFF
        s = s_calculation(p, k_36[_])
        k_36.append(s)
    return k_36


def get_liangfeifan_str(l36):
    l = l36[::-1][0:4]
    s_l = []
    for _ in l:
        s_l.append(_ >> 24 & 255)
        s_l.append(_ >> 16 & 255)
        s_l.append(_ >> 8 & 255)
        s_l.append(_ & 255)
    # print(s_l)
    return transform_hex(s_l)


def get_verify_params(s):
    a = get_liangfeifan_36(s)
    b = get_liangfeifan_str(a)
    return b


def get_p_str(x, ts):
    d = ts[10:]
    t = ts[:9]
    return (str(x) + "|" + d + str(int(t) + 1)).ljust(16, '\u0000')[:16]


def verify_captcha(s, session):
    data = {
        "yaseila梁非凡": get_verify_params(s)
    }

    print(data)
    url = "https://match2025.yuanrenxue.cn/match2025/topic/2_captcha_check"

    r = session.post(url, data=data, headers=get_headers(),)
    return r.text


def yuanrenxue_captcha_2(ocr, session):
    session.get("https://match2025.yuanrenxue.cn/match2025/topic/2", headers=get_headers())
    a, ts = get_captcha(session)
    x, y = recognize_captcha(ocr, a)["target"][0:2]
    print(ts)
    p = get_p_str(x, ts)
    print(p)
    res = verify_captcha(p, session)
    return res



if __name__ == '__main__':

    ocr = ddddocr.DdddOcr(det=True, ocr=False, show_ad=False)

    session = requests.Session()
    r1 = session.get("https://match2025.yuanrenxue.cn/match2025/topic/2", headers=get_headers())
    print(r1.cookies)


    for i in range(10):
        a = yuanrenxue_captcha_2(ocr, session)
        print(a)

