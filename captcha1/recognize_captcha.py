import re
import ddddocr
from PIL import Image



def find_and_save_longest_frame(gif_path, output_png_path="longest_frame.png"):
    try:
        # 打开 GIF 文件
        with Image.open(gif_path) as img:
            # 检查是否为动画 GIF
            if not img.is_animated or img.n_frames <= 1:
                print("此 GIF 是静态图像，仅有一帧")
                # 保存单帧为 PNG
                img.convert("RGB").save(output_png_path, "PNG")
                print(f"静态 GIF 已保存为 {output_png_path}")
                return 0, img.info.get('duration', 0), img.n_frames

            # 初始化变量
            max_duration = -1
            max_duration_frame = None
            max_duration_index = -1

            # 遍历每一帧
            for i in range(img.n_frames):
                img.seek(i)  # 切换到第 i 帧
                duration = img.info.get('duration', 0)  # 获取帧延迟（毫秒）
                print(f"帧 {i}: 延迟 {duration} 毫秒")
                if duration > max_duration:
                    max_duration = duration
                    max_duration_frame = img.copy()  # 保存该帧副本
                    max_duration_index = i

            # 保存最长帧为 PNG
            if max_duration_index >= 0:
                max_duration_frame.convert("RGB").save(output_png_path, "PNG")
                print(f"\n最长帧: 帧 {max_duration_index}, 延迟: {max_duration} 毫秒")
                print(f"最长帧已保存为 {output_png_path}")
                return max_duration_index, max_duration, img.n_frames
            else:
                print("未找到有效帧")
                return None, 0, img.n_frames

    except Exception as e:
        print(f"无法打开或处理 GIF 文件: {e}")
        return None, 0, 0


def filter_english_letters(text):
    """过滤只保留英文大小写字母 (a-z, A-Z)"""
    if not text:
        return ""
    # 使用正则表达式，仅保留 a-z 和 A-Z
    return re.sub(r'[^a-zA-Z]', '', text)


def recognize(img_path):
    try:
        ocr = ddddocr.DdddOcr(show_ad=False)
        with open(img_path, 'rb') as f:
            img_bytes = f.read()
        result = ocr.classification(img_bytes)

        # 过滤只保留英文大小写字母
        # filtered_result = filter_english_letters(result)

        if result:
            print(f"识别结果（图片: {img_path}）：{result}")
        else:
            print(f"未识别到英文大小写字母（图片: {img_path}）")

        return result

    except Exception as e:
        print(f"OCR 识别失败（图片: {img_path}）：{e}")
        return ""


if __name__ == "__main__":
    # gif_path = "captcha.gif"  # GIF 文件路径
    # output_png_path = "longest_frame.png"  # 输出 PNG 文件路径
    # max_frame, max_duration, total_frames = find_and_save_longest_frame(gif_path, output_png_path)
    print(recognize("longest_frame.png"))