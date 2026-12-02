# 记得安装所有库
# 同时把Moon‑Flower‑Bold‑2.ttf字体文件放到和代码相同文件夹中（可选）
import matplotlib
matplotlib.use('TkAgg')
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import to_rgba
import random
from matplotlib.font_manager import FontProperties
import os


# 换配色改这里的数字 1~13
CURRENT_STYLE_ID = "1"

# GIF保存配置
SAVE_GIF = False
GIF_FILENAME = "christmas_tree_to_my_dear_friend.gif"
GIF_FPS = 19
GIF_DURATION = 10

# 样式配置
STYLES = {
    "1": {  # 经典绿色
         "bg_col": "#050505",
        "tree_cols": ["#0f3d0f", "#144514", "#006400", "#2E8B57", "#228B22"],
        "trunk_col": "#3e2723",
        "decor_cols": ["#FFD700", "#FF0000", "#FFFFFF", "#FFA500"],
        "star_col": "#FFD700",
        "text_col": "#FFD700",
        "text_merry": "#FF6347",  # Merry
        "text_christmas": "#006400",  # Christmas
        "text_to": "#FFFF00",  # 下面文字
        "ribbon_col": "#D4AF37",
        "snow_col": "white",
        "has_ribbon": True,
        "ribbon_width": 2.2
    },
    "2": {  # 彩色装饰
        "bg_col": "#000000",
        "tree_cols": ["#006400", "#228B22"],
        "trunk_col": "#4E342E",
        "decor_cols": ["#FF0000", "#00FF00", "#0000FF", "#FFFF00"],
        "star_col": "#FFD700",
        "text_col": "#FF6347",
        "text_merry": "#FF6347",  # Merry
        "text_christmas": "#006400",  # Christmas
        "text_to": "#FFFF00",  # 下面文字
        "ribbon_col": "#C0C0C0",
        "snow_col": "white",
        "has_ribbon": True,
        "ribbon_width": 1.5
    },
    "3": {  # 粉色浪漫
        "bg_col": "#120508",
        "tree_cols": ["#D87093", "#FF69B4", "#C71585"],
        "trunk_col": "#5D4037",
        "decor_cols": ["#FFFFFF", "#FFD700", "#FF1493"],
        "star_col": "#FFD700",
        "text_col": "#FFC0CB",
        "text_merry": "#C71585",  # Merry
        "text_christmas": "#FF69B4",  # Christmas
        "text_to": "#FFFF00",  # 下面文字
        "ribbon_col": "#FFFFFF",
        "snow_col": "#FFF0F5",
        "has_ribbon": True,
        "ribbon_width": 1.5
    },
    "4": {  # 紫夜梦幻
        "bg_col": "#090512",
        "tree_cols": ["#3b2c4a", "#5a3f73", "#6d4c91"],
        "trunk_col": "#3E2723",
        "decor_cols": ["#E1BEE7", "#BA68C8", "#FFD700", "#FFFFFF"],
        "star_col": "#FFD700",
        "text_col": "#D1A6E0",
        "text_merry": "#BA68C8",  # Merry
        "text_christmas": "#FFFFFF",  # Christmas
        "text_to":  "#FFD700",  # 下面文字
        "ribbon_col": "#9575CD",
        "snow_col": "#F3E5F5",
        "has_ribbon": True,
        "ribbon_width": 1.6
    },
    "5": {  # 霓虹派对风
        "bg_col": "#0D0221",
        "tree_cols": ["#FF00FF", "#00FFFF", "#FF6B00"],
        "trunk_col": "#FFD700",
        "decor_cols": ["#FF0000", "#00FF00", "#FFFF00", "#0000FF"],
        "star_col": "#FFFFFF",
        "text_col": "#FF00FF",
        "text_merry": "#00FFFF",
        "text_christmas": "#FF6B00",
        "text_to": "#FFFFFF",
        "ribbon_col": "#FF00FF",
        "snow_col": "#E0FFFF",
        "has_ribbon": True,
        "ribbon_width": 2.0
    },
    "6": {  # 热带水果风
        "bg_col": "#050505",
        "tree_cols": ["#00FF00", "#39FF14", "#7FFF00"],
        "trunk_col": "#8B4513",
        "decor_cols": ["#FF4500", "#FF6347", "#FFFF00", "#FF1493"],
        "star_col": "#FFA500",
        "text_col": "#FF6347",
        "text_merry": "#FF1493",
        "text_christmas": "#7FFF00",
        "text_to": "#FFFF00",
        "ribbon_col": "#FF4500",
        "snow_col": "#F0F8FF",
        "has_ribbon": True,
        "ribbon_width": 1.8
    },
    "7": {  # 糖果撞色风
        "bg_col": "#000000",
        "tree_cols": ["#FF69B4", "#FFB6C1", "#C71585"],
        "trunk_col": "#DAA520",
        "decor_cols": ["#00FFFF", "#FFD700", "#FF0000", "#00FF00"],
        "star_col": "#FFFF00",
        "text_col": "#FFB6C1",
        "text_merry": "#00FFFF",
        "text_christmas": "#FF69B4",
        "text_to": "#FFD700",
        "ribbon_col": "#00FFFF",
        "snow_col": "#FFF0F5",
        "has_ribbon": True,
        "ribbon_width": 2.2
    },
    "8": {  # 日落火焰风
        "bg_col":  "#050505",
        "tree_cols": ["#FF4500", "#FF6347", "#FF8C00"],
        "trunk_col": "#2F4F4F",
        "decor_cols": ["#FFFF00", "#FFD700", "#FFFFFF", "#FFA500"],
        "star_col": "#FFFFFF",
        "text_col": "#FF6347",
        "text_merry": "#FFFF00",
        "text_christmas": "#FF4500",
        "text_to": "#FFD700",
        "ribbon_col": "#FFFF00",
        "snow_col": "#E6E6FA",  # 淡紫雪花
        "has_ribbon": True,
        "ribbon_width": 1.6
    },
    "9": {  # 赛博朋克·霓虹渐变
        "bg_col": "#0A001F",
        "tree_cols": ["#00F0FF", "#7928CA", "#FF0080"],
        "trunk_col": "#FFD700",
        "decor_cols": ["#FFFF00", "#00FF9C", "#FF4080", "#00FFFF"],
        "star_col": "#FFFFFF",
        "text_merry": "#00F0FF",
        "text_christmas": "#FF0080",
        "text_to": "#FFFF00",
        "ribbon_col": "#7928CA",
        "snow_col": "#00F0FF33",
        "has_ribbon": True,
        "ribbon_width": 2.0
    },
    "10": {  # 莫兰迪撞色·低饱和高级感
        "bg_col":  "#050505",
        "tree_cols": ["#9F86C0", "#BE95C4", "#E0B1CB"],
        "trunk_col": "#7F5539",
        "decor_cols": ["#F2CD5C", "#F2994A", "#588B8B", "#C8C2BC"],
        "star_col": "#F2CD5C",
        "text_merry": "#F2994A",
        "text_christmas": "#9F86C0",
        "text_to": "#F2CD5C",
        "ribbon_col":"#FFF0F5",
         "snow_col": "#FFF0F5",
        "has_ribbon": True,
        "ribbon_width": 1.8
    },
    "11": {  # 日落盐湖·暖冷撞色
        "bg_col": "#050505",
        "tree_cols": ["#FFC857", "#FF7A45", "#DB504A"],
        "trunk_col": "#3E2723",
        "decor_cols": ["#00A8E8", "#FDFCDC", "#FF9F1C", "#007EA7"],
        "star_col": "#FDFCDC",
        "text_merry": "#FF7A45",
        "text_christmas": "#00A8E8",
        "text_to":  "#FFFF00",
        "ribbon_col": "#007EA7",
        "snow_col": "#FDFCDC44",
        "has_ribbon": True,
        "ribbon_width": 1.7
    },
    "12": {  # 复古画报·焦糖奶油风
        "bg_col": "#050505",
        "tree_cols": ["#D8A777", "#E8C872", "#F1E9D2"],
        "trunk_col": "#8B4513",
        "decor_cols": ["#8B0000", "#CD853F", "#FFF8DC", "#5C4033"],
        "star_col": "#FFD700",
        "text_merry": "#8B0000",
        "text_christmas": "#D8A777",
        "text_to": "#FFF8DC",
        "ribbon_col": "#CD853F",
        "snow_col": "#F1E9D266",
        "has_ribbon": True,
        "ribbon_width": 2.1
    },
    "13": {  # 极光森林·冷调幻彩
        "bg_col": "#050505",
        "tree_cols": ["#007F73", "#00A896", "#70AE98"],
        "trunk_col": "#2B2B2B",
        "decor_cols": ["#7400B8", "#6930C3", "#5E60CE", "#5390D9"],
        "star_col": "#80FFDB",
        "text_merry": "#7400B8",
        "text_christmas": "#5390D9",
        "text_to":"#00A896" ,
        "ribbon_col": "#5390D9",
        "snow_col": "#80FFDB33",
        "has_ribbon": True,
        "ribbon_width": 1.9
    }
}

CFG = STYLES.get(str(CURRENT_STYLE_ID), STYLES["1"])


class ChristmasTree:
    def __init__(self, cfg):
        self.cfg = cfg
        self.particles = []
        self.snow = []
        self.build_scene()
        self.init_snow()

    def build_scene(self):
        data = []
        n_layers = 8
        layer_gap = 0.04

        n_trunk = 2500
        for _ in range(n_trunk):
            # 树干
            h = np.random.uniform(-1.0, -0.25)
            r = np.random.uniform(0, 0.28)
            theta = np.random.uniform(0, 2 * np.pi)
            data.append({
                "x": r * np.cos(theta), "y": h, "z": r * np.sin(theta),
                "color": self.cfg["trunk_col"], "size": 18, "alpha": 1.0
            })

        total_leaves = 8000

        layer_heights = np.linspace(-0.8, 2.0, n_layers + 1)

        for layer_idx in range(n_layers):
            h_min_raw = layer_heights[layer_idx]
            h_max_raw = layer_heights[layer_idx + 1]

            if layer_idx == n_layers - 1:
                h_min = h_min_raw + layer_gap * 0.3
                star_target_h = layer_heights[-1] + 0.3
                h_max = star_target_h - 0.02
            else:
                h_min = h_min_raw + layer_gap
                h_max = h_max_raw - layer_gap

            layer_center_h = (h_min + h_max) / 2.0

            rel_h_layer = layer_idx / (n_layers - 1)

            if layer_idx == n_layers - 1:
                layer_type = "cone"
                layer_below_idx = layer_idx - 1
                rel_h_below = layer_below_idx / (n_layers - 1)
                max_radius_below = 1.6 * (1.0 - rel_h_below * 0.8)
                radius_at_top_below = max_radius_below * 0.7
                max_layer_radius = radius_at_top_below
                leaves_in_this_layer = int(total_leaves // n_layers * 1.2)
            else:
                layer_type = "cylinder"
                max_layer_radius = 1.6 * (1.0 - rel_h_layer * 0.8)
                leaves_in_this_layer = total_leaves // n_layers

            for _ in range(leaves_in_this_layer):
                h = np.random.uniform(h_min, h_max)
                rel_h_in_layer = (h - h_min) / (h_max - h_min) if (h_max - h_min) > 0 else 0

                if layer_type == "cone":
                    base_r = max_layer_radius * (1.0 - rel_h_in_layer)
                    r = base_r * np.sqrt(np.random.uniform(0.05, 1.0))
                    if rel_h_in_layer > 0.85:
                        blend_factor = (rel_h_in_layer - 0.85) / 0.15
                        if np.random.random() < blend_factor * 0.3:
                            particle_color = self.cfg["star_col"]
                        else:
                            particle_color = random.choice(self.cfg["tree_cols"])
                    else:
                        particle_color = random.choice(self.cfg["tree_cols"])
                else:
                    dist_to_center = abs(h - layer_center_h) / (h_max - h_min) * 2.0 if (h_max - h_min) > 0 else 0
                    base_r = max_layer_radius * (1.0 - dist_to_center ** 2 * 0.3)
                    r = base_r * np.sqrt(np.random.uniform(0.1, 1.0))
                    particle_color = random.choice(self.cfg["tree_cols"])

                theta = np.random.uniform(0, 2 * np.pi)

                data.append({
                    "x": r * np.cos(theta), "y": h, "z": r * np.sin(theta),
                    "color": particle_color,
                    "size": np.random.uniform(5, 15), "alpha": 0.9
                })

        total_decor = 600
        decor_per_layer = total_decor // n_layers

        for layer_idx in range(n_layers):
            h_min_raw = layer_heights[layer_idx]
            h_max_raw = layer_heights[layer_idx + 1]

            if layer_idx == n_layers - 1:
                h_min = h_min_raw + layer_gap * 0.3 + 0.01
                star_target_h = layer_heights[-1] + 0.28
                h_max = star_target_h - 0.02 - 0.01
            else:
                h_min = h_min_raw + layer_gap + 0.01
                h_max = h_max_raw - layer_gap - 0.01

            layer_center_h = (h_min + h_max) / 2.0
            rel_h_layer = layer_idx / (n_layers - 1)

            if layer_idx == n_layers - 1:
                layer_type = "cone"
                layer_below_idx = layer_idx - 1
                rel_h_below = layer_below_idx / (n_layers - 1)
                max_radius_below = 1.6 * (1.0 - rel_h_below * 0.8)
                radius_at_top_below = max_radius_below * 0.7
                max_layer_radius = radius_at_top_below
            else:
                layer_type = "cylinder"
                max_layer_radius = 1.6 * (1.0 - rel_h_layer * 0.8)

            for _ in range(decor_per_layer):
                h = np.random.uniform(h_min, h_max)
                rel_h_in_layer = (h - h_min) / (h_max - h_min) if (h_max - h_min) > 0 else 0

                if layer_type == "cone":
                    base_r = max_layer_radius * (1.0 - rel_h_in_layer)
                else:
                    dist_to_center = abs(h - layer_center_h) / (h_max - h_min) * 2.0 if (h_max - h_min) > 0 else 0
                    base_r = max_layer_radius * (1.0 - dist_to_center ** 2 * 0.3)

                r = base_r * 0.98
                theta = np.random.uniform(0, 2 * np.pi)
                data.append({
                    "x": r * np.cos(theta), "y": h, "z": r * np.sin(theta),
                    "color": random.choice(self.cfg["decor_cols"]),
                    "size": np.random.uniform(22, 45), "alpha": 1.0
                })

        if self.cfg["has_ribbon"]:
            total_ribbon_pts = 1200
            pts_per_layer = total_ribbon_pts // n_layers

            for layer_idx in range(n_layers):
                h_min_raw = layer_heights[layer_idx]
                h_max_raw = layer_heights[layer_idx + 1]

                if layer_idx == n_layers - 1:
                    h_min = h_min_raw + layer_gap * 0.3
                    h_max = h_max_raw - 0.01
                else:
                    h_min = h_min_raw + layer_gap
                    h_max = h_max_raw - layer_gap

                layer_center_h = (h_min + h_max) / 2.0
                rel_h_layer = layer_idx / (n_layers - 1)

                if layer_idx == n_layers - 1:
                    layer_type = "cone"
                    layer_below_idx = layer_idx - 1
                    rel_h_below = layer_below_idx / (n_layers - 1)
                    max_radius_below = 1.6 * (1.0 - rel_h_below * 0.8)
                    radius_at_top_below = max_radius_below * 0.7
                    max_layer_radius = radius_at_top_below
                else:
                    layer_type = "cylinder"
                    max_layer_radius = 1.6 * (1.0 - rel_h_layer * 0.8)

                h_vals = np.linspace(h_max, h_min, pts_per_layer)
                t_vals = np.linspace(0, 1.5 * np.pi, pts_per_layer) + (layer_idx * np.pi * 0.7)

                for i, t in enumerate(t_vals):
                    h = h_vals[i]
                    rel_h_in_layer = (h - h_min) / (h_max - h_min) if (h_max - h_min) > 0 else 0

                    if layer_type == "cone":
                        base_r = max_layer_radius * (1.0 - rel_h_in_layer)
                    else:
                        dist_to_center = abs(h - layer_center_h) / (h_max - h_min) * 2.0 if (h_max - h_min) > 0 else 0
                        base_r = max_layer_radius * (1.0 - dist_to_center ** 2 * 0.3)

                    r = base_r + 0.08
                    data.append({
                        "x": r * np.cos(t), "y": h, "z": r * np.sin(t),
                        "color": self.cfg["ribbon_col"],
                        "size": 8 * self.cfg["ribbon_width"], "alpha": 0.6
                    })

        star_h = layer_heights[-1] + 0.28

        n_transition = 50
        transition_h_range = (star_h - 0.02, star_h - 0.005)
        for _ in range(n_transition):
            h_trans = np.random.uniform(transition_h_range[0], transition_h_range[1])
            rel_trans = (h_trans - transition_h_range[0]) / (transition_h_range[1] - transition_h_range[0])
            r_trans = 0.02 * (1.0 - rel_trans) * np.sqrt(np.random.uniform(0.1, 1.0))
            theta_trans = np.random.uniform(0, 2 * np.pi)
            blend_ratio = rel_trans
            if np.random.random() < blend_ratio:
                trans_color = self.cfg["star_col"]
            else:
                trans_color = random.choice(self.cfg["tree_cols"])
            data.append({
                "x": r_trans * np.cos(theta_trans), "y": h_trans, "z": r_trans * np.sin(theta_trans),
                "color": trans_color,
                "size": np.random.uniform(3, 8), "alpha": 0.7 + rel_trans * 0.3
            })

        data.append({
            "x": 0, "y": star_h, "z": 0,
            "color": self.cfg["star_col"], "size": 500, "alpha": 1.0, "marker": "*"
        })
        for size, alpha in [(800, 0.2), (500, 0.3), (300, 0.4)]:
            data.append({
                "x": 0, "y": star_h, "z": 0,
                "color": self.cfg["star_col"], "size": size, "alpha": alpha
            })

        self.particles = self._process_data(data)

    def init_snow(self):
        n_snow = 500
        data = []
        for _ in range(n_snow):
            data.append({
                "x": np.random.uniform(-2.5, 2.5),
                "y": np.random.uniform(-1.0, 1.5),
                "z": np.random.uniform(-2.5, 2.5),
                "vx": 0, "vy": np.random.uniform(0.02, 0.05), "vz": 0,
                "color": self.cfg["snow_col"],
                "size": np.random.uniform(4, 9), "alpha": np.random.uniform(0.4, 0.8)
            })
        self.snow = data

    def _process_data(self, data_list):
        processed = []
        for p in data_list:
            rgba = to_rgba(p["color"])
            marker_type = 1.0 if p.get("marker") == "*" else 0.0
            processed.append([
                p["x"], p["y"], p["z"],
                rgba[0], rgba[1], rgba[2], p["alpha"],
                p["size"], marker_type
            ])
        return np.array(processed)


def update(frame, tree, ax, custom_font_prop):
    ax.clear()
    ax.set_facecolor(tree.cfg["bg_col"])
    ax.set_axis_off()

    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.2, 2.0)

    camera_dist = 2.4

    angle = frame * 0.08
    cos_a, sin_a = np.cos(angle), np.sin(angle)

    P = tree.particles.copy()
    x, y, z = P[:, 0], P[:, 1], P[:, 2]

    x_rot = x * cos_a - z * sin_a
    z_rot = x * sin_a + z * cos_a

    depth_factor = 1.0 / (camera_dist - z_rot)
    x_2d = x_rot * depth_factor
    y_2d = y * depth_factor
    sizes = P[:, 7] * depth_factor * 1000 * 0.002

    snow_data = []
    for s in tree.snow:
        s["y"] -= s["vy"]
        if s["y"] < -1.2: s["y"] = 1.6

        sx_rot = s["x"] * cos_a - s["z"] * sin_a
        sz_rot = s["x"] * sin_a + s["z"] * cos_a

        s_depth = 1.0 / (camera_dist - sz_rot)
        rgba = to_rgba(s["color"])

        if s_depth > 0:
            snow_data.append([
                sx_rot * s_depth, s["y"] * s_depth, sz_rot,
                rgba[0], rgba[1], rgba[2], s["alpha"],
                s["size"] * s_depth * 1000 * 0.002, 0.0
            ])

    snow_arr = np.array(snow_data) if len(snow_data) > 0 else np.zeros((0, 9))

    tree_render_data = np.zeros((len(P), 9))
    tree_render_data[:, 0] = x_2d
    tree_render_data[:, 1] = y_2d
    tree_render_data[:, 2] = z_rot
    tree_render_data[:, 3:7] = P[:, 3:7]
    tree_render_data[:, 7] = sizes
    tree_render_data[:, 8] = P[:, 8]

    all_points = np.vstack((tree_render_data, snow_arr))
    sorted_points = all_points[np.argsort(all_points[:, 2])]

    is_star = sorted_points[:, 8] > 0.5
    normal_pts = sorted_points[~is_star]
    star_pts = sorted_points[is_star]

    if len(normal_pts) > 0:
        ax.scatter(normal_pts[:, 0], normal_pts[:, 1],
                   s=normal_pts[:, 7], c=normal_pts[:, 3:7],
                   marker='o', edgecolors='none', zorder=1)

    if len(star_pts) > 0:
        ax.scatter(star_pts[:, 0], star_pts[:, 1],
                   s=star_pts[:, 7], c=star_pts[:, 3:7],
                   marker='*', edgecolors='none', zorder=100)


    text_y_main = 1.3
    text_y_to = 1.1

    # 主标题
    if custom_font_prop:
        # Merry
        ax.text(-0.3, text_y_main, "Merry", color=tree.cfg["text_merry"],
                fontsize=45, ha='center', fontproperties=custom_font_prop, zorder=200)
        # Christmas
        ax.text(0.25, text_y_main, "Christmas", color=tree.cfg["text_christmas"],
                fontsize=45, ha='center', fontproperties=custom_font_prop, zorder=200)
        # 下面的文字（可在这里修改 “To My Dear Friend XXX”）
        ax.text(0, text_y_to, "To My Dear Friend", color=tree.cfg["text_to"],
                fontsize=20, ha='center', fontproperties=custom_font_prop, zorder=200)
    else:
        font_options = ['Brush Script MT', 'Comic Sans MS', 'Segoe Print', 'Ink Free']
        chosen_font = next((f for f in font_options if FontProperties(family=f).get_name() == f), 'serif')
        style = 'italic' if chosen_font == 'serif' else 'normal'
        weight = 'bold' if chosen_font == 'serif' else 'normal'

        # Merry
        ax.text(-0.35, text_y_main, "Merry", color=tree.cfg["text_merry"],
                fontsize=42, ha='center', fontname=chosen_font, style=style, fontweight=weight, zorder=200)
        # Christmas
        ax.text(0.35, text_y_main, "Christmas", color=tree.cfg["text_christmas"],
                fontsize=42, ha='center', fontname=chosen_font, style=style, fontweight=weight, zorder=200)

        # 下面的文字
        ax.text(0, text_y_to, "To My Dear Friend", color=tree.cfg["text_to"],
                fontsize=18, ha='center', fontname=chosen_font, style=style, fontweight=weight, zorder=200)


if __name__ == "__main__":
    tree = ChristmasTree(CFG)

    fig = plt.figure(figsize=(10, 8), facecolor=CFG["bg_col"])
    ax = fig.add_axes([0, 0, 1, 1])
    font_path = "Moon‑Flower‑Bold‑2.ttf"

    custom_font = None
    if os.path.exists(font_path):
        try:
            custom_font = FontProperties(fname=font_path)
        except:
            pass

    if GIF_DURATION is not None:
        total_frames = int(GIF_FPS * GIF_DURATION)
    else:
        total_frames = 300

    ani = animation.FuncAnimation(
        fig, update, fargs=(tree, ax, custom_font),
        frames=total_frames, interval=30, blit=False
    )

    if SAVE_GIF:
        ani.save(GIF_FILENAME, writer='pillow', fps=GIF_FPS)
        print(f"✓ GIF文件已成功保存: {GIF_FILENAME}")
        plt.show()
    else:
        plt.show()
