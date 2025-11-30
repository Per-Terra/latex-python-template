import os

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

# matplotlib を PGF 出力向けに設定
matplotlib.use("pgf")
matplotlib.rcParams.update(
    {
        "pgf.texsystem": "lualatex",
        "text.usetex": True,
        "pgf.rcfonts": False,
        "font.family": "serif",
        "font.size": 10,
    }
)

# スクリプトファイルがあるディレクトリを基準にパスを組み立てる
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.normpath(os.path.join(script_dir, ".."))

figures_dir = os.path.join(project_root, "figures")

os.makedirs(figures_dir, exist_ok=True)


# LaTeX文書の幅とポイント数の定義
LATEX_LINEWIDTH_PT = 440  # LaTeXで \the\linewidth を実行して取得した値
LATEX_PTS_PER_INCH = 72.27

# 正弦関数のグラフを作成
x = np.linspace(0, 2 * np.pi, 200)
y = np.sin(x)

fig, ax = plt.subplots()
ax.plot(x, y, linewidth=2)
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$\sin(x)$")
ax.set_title("Sine Wave")
ax.grid(alpha=0.3)
ax.axhline(y=0, color="k", linewidth=0.5)
ax.axvline(x=0, color="k", linewidth=0.5)

# 図のサイズ設定 (LaTeXの \linewidth に合わせる)
fig_width = LATEX_LINEWIDTH_PT * 0.75 / LATEX_PTS_PER_INCH  # 幅の75%を使用
fig.set_size_inches(fig_width, 2.5)
fig.tight_layout(pad=0.1)

fig.savefig(os.path.join(figures_dir, "sine_wave.pgf"))
