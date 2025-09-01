import re
import random
import string


def generate_random_name(length=6):
    """生成一个随机的纯字母字符串。"""
    chars = string.ascii_letters
    return ''.join(random.choice(chars) for _ in range(length))


def replace_non_alphanumeric_vars(js_code):
    """
    替换 JavaScript 代码中包含非字母数字字符（_或$或特殊字符）的变量名。

    Args:
        js_code: 包含 JavaScript 代码的字符串。

    Returns:
        替换后的 JavaScript 代码字符串。
    """
    # JavaScript 保留关键字列表，避免替换
    js_keywords = {
        'break', 'case', 'catch', 'class', 'const', 'continue', 'debugger', 'default',
        'delete', 'do', 'else', 'export', 'extends', 'false', 'finally', 'for',
        'function', 'if', 'import', 'in', 'instanceof', 'new', 'null', 'return',
        'super', 'switch', 'this', 'throw', 'true', 'try', 'typeof', 'var', 'void',
        'while', 'with', 'yield', 'enum', 'implements', 'interface', 'let', 'package',
        'private', 'protected', 'public', 'static', 'await', 'abstract', 'boolean',
        'byte', 'char', 'double', 'final', 'float', 'goto', 'int', 'long', 'native',
        'short', 'synchronized', 'throws', 'transient', 'volatile', '$'
    }

    # 用于存储已替换的变量名映射
    replaced_names = {}

    # 正则表达式匹配 JavaScript 变量名：
    # 以字母、_、$或Unicode字符开头，后面跟着字母、数字、_、$或Unicode字符
    # 使用 \b 确保匹配的是整个单词
    # [^\W\d_] 匹配所有非单词字符、非数字、非下划线的字符 (即字母和大部分Unicode标识符字符)
    # \w 匹配字母、数字、下划线
    # 这里的匹配模式需要稍微调整，以捕获您的代码中的特殊Unicode字符变量名。
    # 更通用的JavaScript标识符匹配通常是 `[\p{L}\p{Nl}_$][\p{L}\p{Nl}\p{Nd}\p{Pc}\u200C\u200D]*`
    # 但re模块默认不支持\p{}，所以使用一个更简单的，并检测是否含有非字母数字的字符。
    # 这里我们直接匹配看起来像变量的序列，然后检查是否包含特殊字符。
    # 由于原始代码的变量名包含了大量非标准英文字母的Unicode字符，
    # 我们需要一个能够捕获这些字符的正则表达式。
    # \b(\p{L}|\p{Nl}|_|\$)(?:\p{L}|\p{Nl}|\p{Nd}|_|\$)*\b 如果支持unicode属性会更精准
    # 但考虑到re模块的限制，我们将使用一个稍微宽泛的匹配，然后进行字符检查。
    # variable_pattern = re.compile(r'\b(?:[a-zA-Z_$]|[^\x00-\x7F])(?:[a-zA-Z0-9_$]|[^\x00-\x7F])*\b')
    variable_pattern = re.compile(r'\byrx(?:[a-zA-Z0-9_$]|[^\x00-\x7F])*\b', re.UNICODE)

    def replacer(match):
        original_name = match.group(0)

        # 检查是否是 JavaScript 关键字
        if original_name in js_keywords:
            return original_name

        # 检查变量名是否包含下划线、美元符号或任何非字母数字的Unicode字符（除了下划线和美元符号本身）
        # 这里我们遍历字符，只要有非字母（a-zA-Z）的字符就认为它符合替换条件
        needs_replacement = False
        for char in original_name:
            if not char.isalpha():  # 检查是否是字母
                needs_replacement = True
                break

        # 确保不会替换纯数字开头的字符串，虽然JS变量名不能以数字开头，但正则可能匹配到
        if original_name and original_name[0].isdigit():
            return original_name

        if needs_replacement:
            if original_name not in replaced_names:
                new_name = generate_random_name()
                # 确保新生成的名称不会与现有的名称冲突，并尽量不与关键字冲突
                while new_name in js_keywords or new_name in replaced_names.values():
                    new_name = generate_random_name()
                replaced_names[original_name] = new_name
            return replaced_names[original_name]
        else:
            # 不包含非字母数字字符的变量名保持不变 (例如 'normalVar')
            return original_name

    # 执行替换
    modified_js_code = variable_pattern.sub(replacer, js_code)
    return modified_js_code


# 从文件中获取内容
with open("0.js", "r", encoding="utf-8") as f:
    js_code_content = f.read()

modified_code = replace_non_alphanumeric_vars(js_code_content)

# print("--- 原始 JavaScript 代码 ---")
# print(js_code_content)

print("\n--- 替换后的 JavaScript 代码 ---")
print(modified_code)