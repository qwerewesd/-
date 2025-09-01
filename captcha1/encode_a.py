import base64
import random
import string
import requests

def get_TextEncoder():
    def random_base36(length=11):
        chars = string.digits + string.ascii_lowercase
        return "0." + ''.join(random.choice(chars) for _ in range(length))

    # 示例用法
    random_string_part = random_base36()
    # print(random_string_part)


    # 组合最终的字符串
    # 注意：JavaScript 中的 1749219885063 作为一个数字，在拼接时会被转换为字符串
    fixed_middle_part = "咦~，可带劲~。"

    headers = {
        "accept": "*/*",
        "accept-language": "zh-CN,zh;q=0.9",
        "cache-control": "no-cache",
        "pragma": "no-cache",
        "priority": "u=0, i",
        "referer": "https://match2025.yuanrenxue.cn/match2025/topic/1",
        "sec-ch-ua": "\"Google Chrome\";v=\"137\", \"Chromium\";v=\"137\", \"Not/A)Brand\";v=\"24\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
    }
    cookies = {
        "sessionid": "xdk0c6svg4rcrbrhs0sj608kblsnmfk6",
    }
    session = requests.Session()
    # r1 = session.get("https://match2025.yuanrenxue.cn/match2025/topic/2", headers=headers, cookies=cookies)
    url = "https://match2025.yuanrenxue.cn/match2025/logo"
    response = session.get(url, headers=headers, cookies=cookies)

    number_part = response.text
    print("number_part: ", number_part)
    fixed_end_part = "俺不中嘞~"

    random_string_part = random_string_part+"0000000000000000"
    combined_string = (
        random_string_part[2:18]
        + fixed_middle_part
        + str(number_part)  # 将数字转换为字符串
        + fixed_end_part
    )

    # 使用 UTF-8 编码字符串，这相当于 TextEncoder().encode()
    encoded_bytes = combined_string.encode('utf-8')
    return list(encoded_bytes)


xn = [[103,69,80,115,122,78,50,84,66,67,112,97,70,112,66,87],[
    55,
    105,
    11,
    41,
    77,
    39,
    57,
    125,
    15,
    100,
    73,
    28,
    73,
    20,
    11,
    75
],[
    207,
    66,
    184,
    18,
    130,
    101,
    129,
    111,
    141,
    1,
    200,
    115,
    196,
    21,
    195,
    56
],[
    146,
    108,
    191,
    14,
    16,
    9,
    62,
    97,
    157,
    8,
    246,
    18,
    89,
    29,
    53,
    42
],[
    62,
    250,
    90,
    197,
    46,
    243,
    100,
    164,
    179,
    251,
    146,
    182,
    234,
    230,
    167,
    156
],[
    160,
    166,
    132,
    66,
    142,
    85,
    224,
    230,
    61,
    174,
    114,
    80,
    215,
    72,
    213,
    204
],[
    210,
    165,
    207,
    76,
    92,
    240,
    47,
    170,
    97,
    94,
    93,
    250,
    182,
    22,
    136,
    54
],[
    213,
    97,
    202,
    2,
    137,
    145,
    229,
    168,
    232,
    207,
    184,
    82,
    94,
    217,
    48,
    100
],[
    96,
    101,
    137,
    90,
    233,
    244,
    108,
    242,
    1,
    59,
    212,
    160,
    95,
    226,
    228,
    196
],[
    227,
    12,
    149,
    149,
    10,
    248,
    249,
    103,
    11,
    195,
    45,
    199,
    84,
    33,
    201,
    3
],[
    40,
    209,
    238,
    181,
    34,
    41,
    23,
    210,
    41,
    234,
    58,
    21,
    125,
    203,
    243,
    22
],[
    91,
    220,
    169,
    74,
    121,
    245,
    190,
    152,
    80,
    31,
    132,
    141,
    45,
    212,
    119,
    155
],[
    203,
    41,
    189,
    146,
    178,
    220,
    3,
    10,
    226,
    195,
    135,
    135,
    207,
    23,
    240,
    28
]]
p1 = [103,69,80,115,122,78,50,84,66,67,112,97,70,112,66,87]
p2 = [72,111,72,106,78,106,87,79,54,97,106,75,107,70,101,113]
qr = [99,124,119,123,242,107,111,197,48,1,103,43,254,215,171,118,202,130,201,125,250,89,71,240,173,212,162,175,156,164,114,192,183,253,147,38,54,63,247,204,52,165,229,241,113,216,49,21,4,199,35,195,24,150,5,154,7,18,128,226,235,39,178,117,9,131,44,26,27,110,90,160,82,59,214,179,41,227,47,132,83,209,0,237,32,252,177,91,106,203,190,57,74,76,88,207,208,239,170,251,67,77,51,133,69,249,2,127,80,60,159,168,81,163,64,143,146,157,56,245,188,182,218,33,16,255,243,210,205,12,19,236,95,151,68,23,196,167,126,61,100,93,25,115,96,129,79,220,34,42,144,136,70,238,184,20,222,94,11,219,224,50,58,10,73,6,36,92,194,211,172,98,145,149,228,121,231,200,55,109,141,213,78,169,108,86,244,234,101,122,174,8,186,120,37,46,28,166,180,198,232,221,116,31,75,189,139,138,112,62,181,102,72,3,246,14,97,53,87,185,134,193,29,158,225,248,152,17,105,217,142,148,155,30,135,233,206,85,40,223,140,161,137,13,191,230,66,104,65,153,45,15,176,84,187,22]


def get_Dn(kn, u):
    "kn是16长度，由生成的TextEncoder数组+2切割得到"
    if not u:
        u = p2
    for i in range(len(kn)):
        kn[i] = kn[i] ^ u[i]
    return kn


def mo(G, t):
    for i in range(len(G)):
        G[i] = t[i] ^ G[i]
    return G


def To(G):
    for i in range(len(G)):
        G[i] = qr[G[i]]
    return G


def xo(G):
    G = [G[i] for i in [0,5,10,15,4,9,14,3,8,13,2,7,12,1,6,11]]
    return G


def transform_value(input_i):

    # 1. 计算 $ 的值
    dollar_sign = 27 if input_i >= 128 else 0

    # 2. 计算 k 的值
    # k 是输入的 i 值 * 2，然后对 256 取模。
    k_val = (input_i * 2) % 256

    # 3. 计算最终结果 F
    final_F = k_val ^ dollar_sign

    return final_F


def get_Kn(Dn):
    output_array = []
    for val in Dn:
        output_array.append(transform_value(val))
    return output_array


def yo(G):
    r = []
    for i in range(4):
        Dn = G[i * 4:(i + 1) * 4]
        Kn = get_Kn(Dn)
        for _ in range(4):
            r.append(Kn[_ % 4] ^ Dn[(_ + 3) % 4] ^ Dn[(_ + 2) % 4] ^ Kn[(_ + 1) % 4] ^ Dn[(_ + 1) % 4])
    return r


def vo(Dn, xn):
    G = Dn
    for n in range(len(xn)):
        G = mo(G, xn[n])
        # print("mo: ",G, "n: ",n)
        if n < 12:
            G = To(G)
            # print("To: ",G)
            G = xo(G)
            # print("xo: ",G)
        if n < 11:
            G = yo(G)
            # print("yo: ",G)
    return G


def final_list(N):
    N.append(2)
    N.append(2)
    print(N)
    Un = []
    Kn = None
    for i in range(4):
        Dn = get_Dn(N[i*16: (i+1)*16], Kn)
        Kn = vo(Dn, xn)
        Un.extend(Kn)
    return Un


def base64encode(arr):
    # 将列表中的每个整数转换为 1 字节
    byte_data = bytes(arr)
    # 进行 Base64 编码
    encoded = base64.b64encode(byte_data)
    # 转换为字符串
    encoded_str = encoded.decode('utf-8')
    return encoded_str


def sign_a():
    a = get_TextEncoder()
    final = final_list(a)
    return base64encode(final)


# 提交部分了
r = [
    52,
    51,
    110,
    111,
    87,
    117,
    82,
    65,
    71,
    117,
    48,
    102,
    101,
    109,
    122,
    117
]
u = [
    77,
    57,
    98,
    90,
    68,
    118,
    109,
    101,
    75,
    82,
    107,
    87,
    70,
    81,
    117,
    111
]
an2 = [
    [
        77,
        57,
        98,
        90,
        68,
        118,
        109,
        101,
        75,
        82,
        107,
        87,
        70,
        81,
        117,
        111
    ],
    [
        157,
        164,
        202,
        0,
        217,
        210,
        167,
        101,
        146,
        128,
        204,
        50,
        212,
        209,
        185,
        93
    ],
    [
        161,
        242,
        134,
        72,
        120,
        32,
        33,
        45,
        234,
        160,
        237,
        31,
        62,
        113,
        84,
        66
    ],
    [
        6,
        210,
        170,
        250,
        126,
        242,
        139,
        215,
        148,
        82,
        102,
        200,
        170,
        35,
        50,
        138
    ],
    [
        40,
        241,
        212,
        86,
        86,
        3,
        95,
        129,
        194,
        81,
        57,
        73,
        104,
        114,
        11,
        195
    ],
    [
        120,
        218,
        250,
        19,
        46,
        217,
        165,
        146,
        236,
        136,
        156,
        219,
        132,
        250,
        151,
        24
    ],
    [
        117,
        82,
        87,
        76,
        91,
        139,
        242,
        222,
        183,
        3,
        110,
        5,
        51,
        249,
        249,
        29
    ],
    [
        172,
        203,
        243,
        143,
        247,
        64,
        1,
        81,
        64,
        67,
        111,
        84,
        115,
        186,
        150,
        73
    ],
    [
        216,
        91,
        200,
        0,
        47,
        27,
        201,
        81,
        111,
        88,
        166,
        5,
        28,
        226,
        48,
        76
    ],
    [
        91,
        95,
        225,
        156,
        116,
        68,
        40,
        205,
        27,
        28,
        142,
        200,
        7,
        254,
        190,
        132
    ],
    [
        214,
        241,
        190,
        89,
        162,
        181,
        150,
        148,
        185,
        169,
        24,
        92,
        190,
        87,
        166,
        216
    ],
    [
        225,
        213,
        223,
        247,
        67,
        96,
        73,
        99,
        250,
        201,
        81,
        63,
        68,
        158,
        247,
        231
    ],
    [
        50,
        189,
        75,
        236,
        113,
        221,
        2,
        143,
        139,
        20,
        83,
        176,
        207,
        138,
        164,
        87
    ]
]

def So(N):
    Dn = get_Dn(N, r)
    Kn = vo(Dn, an2)
    return Kn


def fill_arr(arr):
    l = len(arr)
    for i in range(16-l):
        arr.append(16-l)


def check(s, l):
    arr = [ord(i) for i in s+"_"+str(l)]
    fill_arr(arr)
    print("len: ", len(arr))
    return base64encode(So(arr))


if __name__ == "__main__":
    # a = get_TextEncoder()
    # final_list = final_list(a)
    # print(final_list)
    # print(base64encode(final_list))
    # print(check("SY8c", 30030))
    a = [
    57,
    120,
    100,
    103,
    95,
    51,
    48,
    53,
    55,
    50,
    6,
    6,
    6,
    6,
    6,
    6
]
    # print(get_Dn(a, r))
    b = [
    13,
    75,
    10,
    8,
    8,
    70,
    98,
    116,
    112,
    71,
    54,
    96,
    99,
    107,
    124,
    115
]
    print(vo(b, an2))
    print(check("ustk", 41442))
