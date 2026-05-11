from manim import *
import numpy as np
from aspect_config import apply_aspect_ratio_config

apply_aspect_ratio_config(base_filename="MainMenuBackground")

class MainMenuBackground(Scene):
    def construct(self):
        # 1. 极致深邃的高级暗夜背景色（无明显的蓝灰倾向，更纯粹、高冷）
        self.camera.background_color = "#0B0C10"

        # 2. 动画循环的核心参数（放慢到12秒，高级UI的动画通常非常缓慢而从容）
        LOOP_TIME = 12.0
        time_tracker = ValueTracker(0)

        # 减少层数，强调“呼吸感”和“留白”
        num_contours = 11
        contours = VGroup()

        for i in range(num_contours):
            # 平滑且带有呼吸感的间距递增，内圈紧凑，外圈舒展
            base_radius = 0.6 + i * 0.35 + (i ** 1.5) * 0.08

            # 3. 网页级 UI 色彩策略：主打极简、干练、锐利
            if i in [3, 8]:
                line_color = "#EAB308"  # 优雅的琥珀黄（现代感）
                base_stroke = 1.5
                is_glowing = True
                opacity = 1.0
            elif i in [5]:
                line_color = "#FFFFFF"  # 穿插一根纯白高亮，提升整体通透度
                base_stroke = 1.0
                is_glowing = True
                opacity = 0.8
            else:
                line_color = "#3A3A3A"  # 纯粹的暗灰底线，绝对不带蓝色
                base_stroke = 0.8  # 极细的线条，凸显精致感
                is_glowing = False
                opacity = 0.3  # 降低存在感，只作为背景纹理

            # 闭包函数
            def get_contour_curve(r_base=base_radius, color=line_color, stroke=base_stroke, glow=is_glowing,
                                  opac=opacity):
                t = time_tracker.get_value()
                phase = (t / LOOP_TIME) * TAU

                def parametric_shape(theta):
                    # 【核心优化】：所有等高线使用完全相同的相位基准 (不加 index 偏移)。
                    # 这从数学上【绝对保证】了线条之间不会互相交叉，只会完美平行地起伏扩张！
                    # 这是消除“脏污填充感”的终极解法。

                    # 舒缓的主地形起伏 (修改相位的系数为整数 1，确保 2pi 后完美闭合)
                    macro = 0.18 * np.sin(2 * theta + phase) + \
                            0.12 * np.cos(3 * theta - phase)

                    # 微小的岩石崎岖细节 (修改相位的系数为整数 2)
                    micro = 0.03 * np.sin(6 * theta + phase * 2)

                    # 半径 = 基础半径 * (1 + 统一形变系数)
                    r = r_base * (1 + macro + micro)

                    # 定位到屏幕右侧（X: 4.0），给左侧留出巨大的干净空间放 UI
                    center_x = 4.0
                    center_y = -0.5

                    # 适度的椭圆拉伸，制造高级的平面排版感
                    x = r * np.cos(theta) * 0.95 + center_x
                    y = r * np.sin(theta) * 1.25 + center_y

                    return np.array([x, y, 0])

                # 构建曲线（强制关闭可能导致填充错觉的属性）
                curve = ParametricFunction(
                    parametric_shape,
                    t_range=[0, TAU],
                    color=color,
                    stroke_width=stroke,
                    fill_opacity=0,  # 强制确保无任何填充
                    stroke_opacity=opac
                )

                if glow:
                    # 极微弱、清透的辉光层，绝不会显得浑浊
                    glow_curve = ParametricFunction(
                        parametric_shape,
                        t_range=[0, TAU],
                        color=color,
                        stroke_width=stroke * 6,
                        fill_opacity=0,
                        stroke_opacity=0.06
                    )
                    return VGroup(glow_curve, curve)
                else:
                    return curve

            # 动态重绘
            dynamic_contour = always_redraw(
                lambda r=base_radius, c=line_color, s=base_stroke, g=is_glowing, o=opacity: get_contour_curve(r, c, s,
                                                                                                              g, o))
            contours.add(dynamic_contour)

        self.add(contours)

        # 执行匀速完美循环动画
        self.play(time_tracker.animate.set_value(LOOP_TIME), run_time=LOOP_TIME, rate_func=linear)