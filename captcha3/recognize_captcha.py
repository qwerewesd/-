import base64
import io

import numpy as np
from PIL import Image
import re
import math


a = ["Ig", "cos", "sin", "tan", "x", "!", "+", "-", "*", "V"]


def f1(s):
    "一元一次方程"
    f = re.search(r"(\d*)x([\+\-])(\d+)=(\d+)x=", s)    # noqa
    # print(f.groups())
    r = "(" + f.group(4) + f.group(2) + "(" + "0" + "-" + f.group(3) + ")" + ")" + "/" + f.group(1)
    # print(r)
    return int(eval(r))


def f2(s):
    "以10 为底的 对数"
    f = re.search(".*?(\d+).*?", s).group(1)
    return int(math.log10(int(f)))


def f3(s):
    "开根号"
    f = re.search(".*?(\d+).*?", s).group(1)
    return int(math.sqrt(int(f)))


def f4(s):
    "加减乘除"
    f = re.search(r".*?(\d*)([\+\-\*\\])(\d+).*?", s)        # noqa
    print(f.groups())
    return int(eval(f.group(1) + f.group(2) + f.group(3)))


def f5(s):
    "阶乘"
    f = re.search(r".*?(\d+).*?", s).group(1)
    return int(math.factorial(int(f)))


def f6(s):
    "三角函数"
    f = re.search(r"(\w+).*?(\d+).*?", s)
    # print(":::::::", f.groups())
    r = math.radians(int(f.group(2)))
    if f.group(1) == "sin":
        rounded_result = round(math.sin(r), 1)
        return int(rounded_result) if rounded_result.is_integer() else rounded_result
    if f.group(1) == "cos":
        rounded_result = round(math.cos(r), 1)
        return int(rounded_result) if rounded_result.is_integer() else rounded_result
    if f.group(1) == "tan":
        rounded_result = round(math.tan(r), 1)
        return int(rounded_result) if rounded_result.is_integer() else rounded_result


def f7(s):
    "mod"
    f = re.search(r"(\d+).*?(\d+).*?", s)
    return int(f.group(1)) % int(f.group(2))


def recognize_captcha(ocr, img):
    try:
        image_binary_data = base64.b64decode(img)
        image_stream = io.BytesIO(image_binary_data)
        pil_image = Image.open(image_stream)
        image_np = np.array(pil_image)
        result = ocr.ocr(image_np, cls=False)
        if result is None or result[0] is None:
            # print(result)
            return
        result = result[0][0][1][0].replace(" ", "")
        print(result)
        if "Ig" in result:
            return f2(result)
        if "cos" in result or "sin" in result or "tan" in result:
            return f6(result)
        if "x" in result:
            return f1(result)
        if "!" in result:
            return f5(result)
        if "+" in result or "-" in result or "*" in result or "/" in result:
            return f4(result)
        if "V" in result:
            return f3(result)
        if "mod" in result:
            return f7(result)
    except Exception as e:
        print(e)
        return

