from manim import *
from aspect_config import apply_aspect_ratio_config

config.background_color = "#1a1a1a"

apply_aspect_ratio_config(base_filename="SystemBoot")

# # 背景
# config.background_color = "#1a1a1a"
#
# # 比例和分辨率
# # 16:9
# config.pixel_width = 1920
# config.pixel_height = 1080
# config.frame_width = 16
# config.frame_height = 9
#
# # 16:10
# config.pixel_width = 1920
# config.pixel_height = 1200
# config.frame_width = 16
# config.frame_height = 10
#
# # 21:9
# config.pixel_width = 3440
# config.pixel_height = 1440
# config.frame_width = 21
# config.frame_height = 9

class SystemBoot(Scene):
    def construct(self):
        # ==========================================
        # 1. 元素构建阶段
        # ==========================================

        # --- 状态 1：层叠菱形与带点文本 ---
        def create_diamond():
            return Square(side_length=3).rotate(PI / 4).stretch(0.4, dim=1)

        # 获取单个菱形的高度，用于精确计算相对位置
        base_diamond = create_diamond()
        d_height = base_diamond.height

        # 以中间菱形作为基准
        layer2 = create_diamond().set_stroke(WHITE, 2)

        # 上方菱形向上移动高度的 2/3，使其下顶点精准落在中间菱形的上 1/3 处
        layer1 = create_diamond().set_stroke(WHITE, 2).shift(UP * (d_height * 2 / 3))

        # 下方菱形向下移动高度的 2/3，使其上顶点精准落在中间菱形的下 1/3 处
        layer3 = create_diamond().set_stroke(WHITE, 2).shift(DOWN * (d_height * 2 / 3))

        # 组合并统一调整整体位置
        logo_state_1 = VGroup(layer1, layer2, layer3).move_to(UP * 0.5)

        text_obsidian_dotted = Text("O.B.S.I.D.I.A.N.", font="Montserrat", weight=MEDIUM)
        text_obsidian_dotted.next_to(logo_state_1, DOWN, buff=1.0)

        # --- 状态 2：嵌套矩形与双行文本 ---
        outer_rect = Rectangle(width=3, height=4.5).set_stroke(WHITE, 2)
        inner_rect = Rectangle(width=2.2, height=3.7).set_stroke(WHITE, 2)
        core_rect = Rectangle(width=1.2, height=0.5).set_stroke(WHITE, 2)

        logo_state_2 = VGroup(outer_rect, inner_rect, core_rect).move_to(UP * 0.5)

        text_obsidian_clean = Text("OBSIDIAN", font="Montserrat", weight=MEDIUM)
        text_obsidian_clean.next_to(logo_state_2, DOWN, buff=0.8)

        text_industries = Text("INDUSTRIES", font="Montserrat", weight=MEDIUM)
        text_industries.next_to(text_obsidian_clean, DOWN, buff=0.3)

        # ==========================================
        # 2. 动画逻辑阶段
        # ==========================================

        # [分镜 1]: 绘制初始状态
        self.play(
            Create(logo_state_1, run_time=2),
            Write(text_obsidian_dotted, run_time=1.5)
        )
        self.wait(1)

        # [分镜 2 & 3]: Logo 顶点平滑过渡变形，文本消除点号
        self.play(
            ReplacementTransform(logo_state_1, logo_state_2),
            ReplacementTransform(text_obsidian_dotted, text_obsidian_clean),
            run_time=1.5,
            rate_func=smooth
        )

        # [分镜 4]: 笔画动画逐字写入 INDUSTRIES
        self.play(
            Write(text_industries, run_time=1.2)
        )

        self.wait(2)