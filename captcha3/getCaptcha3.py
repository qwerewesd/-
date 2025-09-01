import base64
import random
import struct
from curl_cffi import requests
import collections
from paddleocr import PaddleOCR

from recognize_captcha import recognize_captcha


def array_to_big_endian_array(arr_16bit):

    big_endian_array = []
    # 每次处理4个16位整数，共4组
    for i in range(0, 16, 4):
        val1 = arr_16bit[i]
        val2 = arr_16bit[i + 1]
        val3 = arr_16bit[i + 2]
        val4 = arr_16bit[i + 3]

        # 使用位运算组合成一个64位整数
        combined_val = (val1 << 24) | (val2 << 16) | (val3 << 8) | val4
        big_endian_array.append(combined_val)

    return big_endian_array


def array_to_big_endian_array2(arr_16bit):

    big_endian_array = []
    l = len(arr_16bit)
    # 每次处理4个16位整数，共4组
    for i in range(0, l, 4):
        val1 = arr_16bit[i]
        val2 = arr_16bit[i + 1]
        val3 = arr_16bit[i + 2]
        val4 = arr_16bit[i + 3]

        # 使用位运算组合成一个64位整数
        combined_val = (val4 << 24) | (val3 << 16) | (val2 << 8) | val1
        big_endian_array.append(combined_val)

    return big_endian_array


def big_endian_array_to_array(arr_big_endian):

    array_16bit = []
    for val in arr_big_endian:
        # 使用位移和按位与操作提取每个16位整数
        # 注意：Python的 `>>` 是逻辑右移，所以不需要考虑符号位
        # `& 0xFFFF` 用于保留16位，丢弃高位
        v1 = urshift(val, 24) & 255
        v2 = urshift(val ,16) & 255
        v3 = urshift(val ,8) & 255
        v4 = urshift(val ,0) & 255

        array_16bit.extend([v1, v2, v3, v4])

    return array_16bit


def urshift(val: int, n: int) -> int:
    """
    模拟 JavaScript 的 32 位无符号右移 (>>>) 操作。
    将一个整数视为 32 位无符号整数，然后向右移动 n 位，左侧填充 0。

    Args:
        val (int): 要进行操作的整数。
        n (int): 移动的位数。

    Returns:
        int: 32 位无符号右移后的结果。
    """
    # 确保值在 32 位无符号整数范围内 (0 到 2^32 - 1)
    # Python 的整数是任意精度的，所以需要手动限制位宽
    return (val & 0xFFFFFFFF) >> n


def lshift_32bit(val: int, n: int) -> int:
    """
    模拟 32 位左移 (<<) 操作。
    在 Python 中，标准的 << 操作符已经模拟了 32 位有符号整数的左移行为，
    但为了明确表示我们关注的是 32 位上下文，这里提供一个辅助函数，
    并确保结果在 32 位有符号整数范围内。

    Args:
        val (int): 要进行操作的整数。
        n (int): 移动的位数。

    Returns:
        int: 32 位左移后的结果（有符号）。
    """
    # 执行标准的左移操作
    result = val << n
    # 确保结果在 32 位有符号整数范围内
    # 这将处理可能发生的溢出，使其行为类似于 32 位有符号整数
    return to_signed_32bit(result)


def to_signed_32bit(n: int) -> int:
    """
    辅助函数：将一个可能超出 32 位有符号范围的整数
    转换为 32 位有符号整数。
    例如，JavaScript 中 0xFFFFFFFF (4294967295) 经过位运算后会被视为 -1。

    Args:
        n (int): 要转换的整数。

    Returns:
        int: 32 位有符号整数表示。
    """
    # 确保值在 32 位无符号整数范围内 (0 到 2^32 - 1)
    n = n & 0xFFFFFFFF
    # 如果最高位（第 31 位，从 0 开始计数）是 1，则表示负数
    if n >= 0x80000000:  # 0x80000000 是 2^31
        # 减去 2^32 来得到其对应的负数表示
        return n - 0x100000000  # 0x100000000 是 2^32
    return n


def _encryptBlock(arr: list) -> list:
    x = [-427576346, -1801525873, -2098817616, -442851354, -1632178244, -1612212864, -457334555, -1330518619]
    arr = array_to_big_endian_array(arr)
    for i in range(len(arr)):
        arr[i] = arr[i] ^ x[i]

    def c(num):
        return urshift(lshift_32bit(num, 1), 0) + urshift(num, 31)

    for i in range(7):
        arr[2] = urshift(arr[2], 1) + lshift_32bit(arr[2], 31)
        arr[3] = c(arr[3])
        arr[0], arr[2] = arr[2], arr[0]
        arr[1], arr[3] = arr[3], arr[1]

    arr[2] = urshift(arr[2], 1)
    arr[3] = c(arr[3])

    for i in range(len(arr)):
        arr[i] = arr[i] ^ x[i+4]

    return big_endian_array_to_array(arr)


def transform_str_to_array(s: str) -> list:
    return [ord(_) for _ in s]


def e(s:str):
    s = transform_str_to_array(s)
    s.append(1)
    res = bytearray()
    for _ in range(len(s)//16):
        res.extend(_encryptBlock(s[_*16: (_+1)*16]))
    return base64.b64encode(res)


def get_ts():
    r = requests.get("https://match2025.yuanrenxue.cn/match2025/logo")
    return r.text


combined_str = "0123456789abcdef0123456789abcdef0123456789abcdef6789abcdef789abcdef6789abcdef"
def get_key():
    result = ''
    for i in range(16):
        # 计算随机索引范围
        random_index = random.randint(0, len(combined_str) - 1)
        # 获取随机字符
        result += combined_str[random_index]
    return result


def get_captcha(session):
    headers = {
        "accept": "application/json, text/javascript, */*; q=0.01",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
        "origin": "https://match2025.yuanrenxue.cn",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://match2025.yuanrenxue.cn/match2025/topic/3",
        "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Google Chrome\";v=\"138\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36",
        "x-requested-with": "XMLHttpRequest"
    }
    cookies = {
        "sessionid": "1guiw7om96cm17p1cnvmuvxv0a8ytzj3",
        "Hm_lvt_3e4ffd7a3b6387fe4632831f1230b518": "1754464574,1754475334,1754532390,1754561564",
        "HMACCOUNT": "F6BD8193289764F5",
        "Hm_lpvt_3e4ffd7a3b6387fe4632831f1230b518": "1754570698"
    }
    url = "https://match2025.yuanrenxue.cn/match2025/topic/3_captcha_jpg"
    ts = get_ts()
    key = get_key()
    s = f"{ts}/match2025/topic/3{key}"
    data = {
        "服咗你": e(s)
    }
    response = requests.post(url, headers=headers, cookies=cookies, data=data)
    print(response.text)
    return response.json(), key, ts


arr64 = [1196994392, 13003860128, 1647147177, 9790379700, 2131225408, 7717848938, 2663036175, 6248050004, 3261187612, 5134148986, 3952013480, 4246772224, 4774709330, 3511333650, 5790985364, 2881578134, 7104737837, 2327057990, 8906484383, 1826658787, 11588682385, 1365002853, 16111749421, 930320848, 25618199923, 513111377, 59798540815, 105235511, 189118745240, 300752134, 36505609794, 712159534, 20001404461, 1136691684, 13598376589, 1583048332, 10149046822, 2061687914, 7961067999, 2585910512, 6426453990, 3173518781, 5272725815, 3849536457, 4359294476, 4650940963, 3606043039, 5635469280, 2963738944, 6899344028, 2400223069, 8616679004, 1893348431, 11139505979, 1427093796, 15304861459, 989283194, 23712608218, 570162429, 50541148701, 161447611, 445919510443, 244368009, 41133322218]
barr = [[3, 11, 19, 27], [5, 9, 17, 23], [2, 10, 14, 22], [6, 12, 18, 24]]

def verify_params(val, key, ts):
    s = f"{val}{key}{ts}"
    s_len = len(s) * 8
    byte_len = list(struct.pack('!Q', s_len))[-1:3:-1] * 2
    padding_arr = transform_str_to_array(s) + [128] + [0] * (55-len(s)) + byte_len
    arr16 = array_to_big_endian_array2(padding_arr)
    c_arr = collections.deque([2596069104, 4275878552, 1985229328])
    r = [305419896, 2596069104, 4275878552, 1985229328]
    t = [305419896, 1985229328, 4275878552, 2596069104]

    for _ in range(len(arr64)):
        if _ < 16:
            a = c_arr[0] & c_arr[1]
            b = ~c_arr[0]
            c = c_arr[2] & b
            d = lshift_32bit(a + c, 0)
        elif _ < 32:
            a = c_arr[0] & c_arr[2]
            b = ~c_arr[2]
            c = c_arr[1] & b
            d = lshift_32bit(a + c, 0)
        elif _ < 48:
            a = c_arr[0] ^ c_arr[1]
            d = lshift_32bit(a ^ c_arr[2], 0)
        else:
            a = ~c_arr[2]
            b = a | c_arr[0]
            d = lshift_32bit(b ^ c_arr[1], 0)
        e = t[_ % 4] + d        # noqa
        if _ < 16:
            f = urshift(e + arr64[_] + arr16[_ % 16], 0)
        elif _ < 32:
            f = urshift(e + arr64[_] + arr16[(82 + (_ % 16) * 5) % 16], 0)
        elif _ < 48:
            f = urshift(e + arr64[_] + arr16[(103 + (_ % 16) * 3) % 16], 0)
        else:
            f = urshift(e + arr64[_] + arr16[(339 + (_ % 16) * 7) % 16], 0)
        # print("f: ", f, "_: ", _, "arr64[_]: ", arr64[_], "arr16[_]: ", arr16[_%16], "idx: ", (82 + (_ % 16) * 5))        # noqa
        barr_v = barr[_ // 16][_ % 4]
        g = lshift_32bit(f, barr_v)
        h = urshift(f, 32 - barr_v)
        i = g | h
        j = urshift(lshift_32bit(c_arr[0], 0) + i, 0)
        c_arr.pop()
        c_arr.appendleft(j)
        t[_ % 4] = j
    t[1], t[3] = t[3], t[1]
    res = "".join([format(urshift(t[_] + r[_], 0), '08x') for _ in range(4)])
    return res


def verify_captcha(ocr, img, key, ts, session):
    val = recognize_captcha(ocr, img)
    print("val: ", val, " key: ", key, " ts: ", ts)
    if val is None:
        return captcha3(session, ocr)
    params = verify_params(val, key, ts)
    url = "https://match2025.yuanrenxue.cn/match2025/topic/3_captcha_check"
    data = {
        "text": val,
        "第三题做埋饮茶": params
    }
    cookies = {
        "sessionid": "1guiw7om96cm17p1cnvmuvxv0a8ytzj3",
        "Hm_lvt_3e4ffd7a3b6387fe4632831f1230b518": "1754464574,1754475334,1754532390,1754561564",
        "HMACCOUNT": "F6BD8193289764F5",
        "Hm_lpvt_3e4ffd7a3b6387fe4632831f1230b518": "1754570698"
    }

    r = session.post(url, data=data, headers=get_headers(), cookies=cookies, impersonate="chrome110")
    return r.text


def captcha3(session, ocr):
    img, key, ts = get_captcha(session)
    res = verify_captcha(ocr, img["result"], key, ts, session)
    return res


def get_headers():
    return {
        "accept": "application/json, text/javascript, */*; q=0.01",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "content-type": "application/x-www-form-urlencoded; charset=UTF-8",
        "origin": "https://match2025.yuanrenxue.cn",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://match2025.yuanrenxue.cn/match2025/topic/3",
        "sec-ch-ua": "\"Not;A=Brand\";v=\"99\", \"Google Chrome\";v=\"139\", \"Chromium\";v=\"139\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
        "x-requested-with": "XMLHttpRequest"
    }


if __name__ == '__main__':
    ocr = PaddleOCR(lang="en", use_angle_cls=False, show_log=False)
    url = "https://match2025.yuanrenxue.cn/match2025/topic/3"
    session = requests.Session(http_version=2)
    session.get(url)
    session.headers.clear()
    session.headers.update(get_headers())

    for i in range(10):
        print(captcha3(session, ocr))


# 最后的请求部分 不是请求头顺序检测，不是每一次都要额外请求一个主页， 不是http2的检测, 是TLS

