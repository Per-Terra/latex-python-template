import os

import numpy as np
import pandas as pd

# スクリプトファイルがあるディレクトリを基準にパスを組み立てる
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.normpath(os.path.join(script_dir, ".."))

tables_dir = os.path.join(project_root, "tables")

os.makedirs(tables_dir, exist_ok=True)


# 三角関数の値の表を作成
angles_deg = np.array([0, 30, 45, 60, 90])
angles_rad = np.radians(angles_deg)

df = pd.DataFrame(
    {
        r"角度 (°)": angles_deg,
        r"$\sin$": np.sin(angles_rad),
        r"$\cos$": np.cos(angles_rad),
    }
)

df.to_latex(
    os.path.join(tables_dir, "data_table.tex"),
    index=False,
    float_format="%.4f",
    column_format="rrr",
)
