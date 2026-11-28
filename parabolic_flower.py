import os
import warnings

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

warnings.filterwarnings("ignore")

p, q = 1, 5
theta = p / q
multiplier = np.exp(2 * np.pi * 1j * theta)

width, height = 3840, 2160
export_dpi = 600

x_min, x_max = -np.pi / 1.5, np.pi / 1.5
y_min, y_max = -np.pi / 2.66, np.pi / 2.66

max_iter = 5000
escape_radius = 50.0

x = np.linspace(x_min, x_max, width)
y = np.linspace(y_min, y_max, height)
X, Y = np.meshgrid(x, y)
Z = X + 1j * Y

iterations = np.full(Z.shape, max_iter, dtype=np.float64)
active = np.ones(Z.shape, dtype=bool)

for i in range(max_iter):
    Z[active] = multiplier * np.sin(Z[active])
    escaped = np.abs(Z[active]) > escape_radius

    newly_escaped = np.zeros(Z.shape, dtype=bool)
    newly_escaped[active] = escaped

    iterations[newly_escaped] = i
    active[active] = ~escaped

shading = np.zeros_like(iterations)
escaped_mask = ~active
shading[escaped_mask] = 1.0 - np.log(iterations[escaped_mask] + 1) / np.log(max_iter + 1)

hsv_img = np.zeros((height, width, 3))
hsv_img[..., 0] = 0.0
hsv_img[..., 1] = 0.95
hsv_img[..., 2] = shading

rgb_img = mcolors.hsv_to_rgb(hsv_img)
rgb_img[active] = [0, 0, 0]

fig, ax = plt.subplots(figsize=(16, 9), dpi=300)
ax.imshow(rgb_img, extent=[x_min, x_max, y_min, y_max], interpolation="bicubic", origin="lower")
ax.axis("off")

os.makedirs("images", exist_ok=True)
file_name = os.path.join("images", f"parabolic_flower_{p}_{q}.png")
plt.savefig(file_name, dpi=export_dpi, bbox_inches="tight", pad_inches=0, facecolor="black")
print(f"Saved {file_name}")
