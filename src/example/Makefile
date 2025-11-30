.PHONY: all clean figures tables pdf

# デフォルトターゲット: すべてを実行
all: pdf

# 図を生成
figures:
	uv run scripts/generate_figures.py

# 表を生成
tables:
	uv run scripts/generate_table.py

# LaTeX文書をビルド (図と表の生成後)
pdf: figures tables
	latexmk -synctex=1 -interaction=nonstopmode -file-line-error -lualatex main.tex

# クリーンアップ
clean:
	latexmk -C
	rm -rf _minted
	rm -f *.aux *.fdb_latexmk *.fls *.log *.out *.synctex.gz
	rm -f figures/*.pgf tables/*.tex
