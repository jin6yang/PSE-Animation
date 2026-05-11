from manim import config
import os

def apply_aspect_ratio_config(base_filename="Output"):
    """
    根据环境变量 BOOT_ASPECT 自动配置 Manim 的分辨率、长宽比和输出文件名。
    :param base_filename: 输出文件的前缀名
    """
    variants = {
        "16_9": (1920, 1080, 16, 9),
        "16_10": (1920, 1200, 16, 10),
        "21_9": (3440, 1440, 21, 9),
    }

    variant = os.getenv("BOOT_ASPECT", "16_9")

    # 获取对应的配置参数，如果环境变量设置了不支持的值，默认回退到 16_9
    pixel_width, pixel_height, frame_width, frame_height = variants.get(variant, variants["16_9"])

    # 应用到全局 config 对象
    config.pixel_width = pixel_width
    config.pixel_height = pixel_height
    config.frame_width = frame_width
    config.frame_height = frame_height
    config.output_file = f"{base_filename}_{variant}"