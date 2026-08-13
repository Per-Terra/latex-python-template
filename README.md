# latex-python-template

Visual Studio CodeのDev Containersを使用して日本語でLaTeX文書を執筆するためのテンプレート．\
textlint，Python環境を統合している．

## 前提条件

- Docker
- Visual Studio Code
- Dev Containers：VS Code拡張機能（[ms-vscode-remote.remote-containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)）

## 運用方法

### `src/`ディレクトリの使用例

#### パターン1：単一文書の場合

```
src/
├── main.tex             # メイン文書
├── sections/
│   ├── introduction.tex
│   ├── methodology.tex
│   └── conclusion.tex
├── figures/             # 図
├── tables/              # 表
├── scripts/             # Pythonスクリプト（グラフ生成など）
│   ├── generate_figures.py
│   └── generate_table.py
└── Makefile             # ビルド自動化
```

#### パターン2：複数文書の場合

```
src/
├── paper-a/
│   ├── main.tex
│   └── figures/
├── paper-b/
│   ├── main.tex
│   └── figures/
└── common/
    └── scripts/         # 共通のPythonスクリプト
        └── utils.py
```

### LaTeX文書のビルド

#### Makefileを使用したビルド（推奨）

Pythonスクリプトでの図表生成とLaTeX文書のコンパイルを一括で行う．

```bash
cd src/example  # または文書があるディレクトリ
make            # 図・表の生成後、PDFをビルド
```

個別のタスクを実行できる．

```bash
make figures  # 図のみ生成
make tables   # 表のみ生成
make pdf      # 図・表生成後にLaTeXをコンパイル
make clean    # 生成ファイルをクリーンアップ
```

#### VS Code内でのビルド

1. `.tex`ファイルを開く
2. `Ctrl+Alt+B`（Windows/Linux）または`Cmd+Alt+B`（Mac）でビルド
3. `Ctrl+Alt+V`（Windows/Linux）または`Cmd+Alt+V`（Mac）でPDFプレビュー

#### コマンドラインでのビルド

<!-- textlint-disable -->

VS Codeを使わずに直接ビルドする場合：

<!-- textlint-enable -->

```bash
cd src  # または文書があるディレクトリ
latexmk -synctex=1 -interaction=nonstopmode -file-line-error -lualatex main.tex
```

<!-- textlint-disable -->

オプションの説明：

<!-- textlint-enable -->

- `-synctex=1`: SyncTeX有効化（PDFとソースの相互ジャンプ）
- `-interaction=nonstopmode`: エラー時も停止せず最後まで実行
- `-file-line-error`: エラーメッセージにファイル名と行番号を表示
- `-lualatex`: LuaLaTeXエンジンを使用
- `-outdir=<dir>`: 出力ディレクトリ指定（オプション）

<!-- textlint-disable -->

クリーンアップ：

<!-- textlint-enable -->

```bash
latexmk -C  # 中間ファイルとPDFを削除
latexmk -c  # 中間ファイルのみ削除（PDFは残す）
```

### Python開発

#### パッケージのインストール

```bash
# パッケージを追加（例: matplotlib）
uv add matplotlib

# 開発用パッケージを追加
uv add --dev pytest

# パッケージを削除
uv remove matplotlib
```

#### Pythonスクリプトの実行

<!-- textlint-disable -->

VS Code内：

<!-- textlint-enable -->

- Code Runner拡張機能を使用：`Ctrl+Alt+N`
  - 自動的に`uv run`で実行される

<!-- textlint-disable -->

コマンドライン：

<!-- textlint-enable -->

```bash
# 個別に実行する場合
uv run scripts/generate_figures.py
uv run scripts/generate_table.py

# Makefileを使用する場合（推奨）
make figures
make tables
```

#### 依存関係の更新

```bash
# すべてのパッケージを最新版に更新
uv lock --upgrade

# 指定したパッケージを最新版に更新
uv lock --upgrade-package <package-name>

# 仮想環境を同期
uv sync
```

### Node.jsパッケージの管理

#### パッケージのインストール

```bash
# パッケージを追加
pnpm i -D <package-name>

# パッケージを削除
pnpm rm <package-name>
```

#### 依存関係の更新

```bash
# すべてのパッケージをバージョン識別子に基づいて更新
pnpm up

# すべてのパッケージを最新版に更新
pnpm up --latest

# 指定したパッケージを最新版に更新
pnpm up <package-name>@latest
```

#### pnpmの更新

```bash
corepack up
```

## テンプレートの構成要素

### LaTeX環境

- [paperist/texlive-ja:latest](https://hub.docker.com/r/paperist/texlive-ja/)：ベースイメージ
- システムパッケージ
  - `python3-pygments`：[minted](https://github.com/gpoore/minted)でのシンタックスハイライトに必要
- TeX Liveパッケージ
  - [ChkTeX](https://www.nongnu.org/chktex/)：リンター
    - 日本語文書で誤検出されやすいルールを無効化済み
  - [latexindent](https://github.com/cmhughes/latexindent.pl)：フォーマッター
  - [pgf](https://github.com/pgf-tikz/pgf)：PGFグラフィックを扱うために必要
- LaTeX Workshop：VS Code拡張機能（[James-Yu.latex-workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop)）

### textlint環境

文書の校正などのためにtextlintを採用している．\
初期状態では全部入りかつカンマとピリオドを強制するため，文書に合わせて設定を変更する必要がある．

#### VS Code拡張機能

[3w36zj6.textlint](https://marketplace.visualstudio.com/items?itemName=3w36zj6.textlint)

#### インストール済みのパッケージ

##### プリセット

- [preset-ja-engineering-paper](https://github.com/kn1cht/textlint-rule-preset-ja-engineering-paper)：日本語の工学系論文のためのtextlintルールプリセット
  - [ja-hiragana-keishikimeishi](https://github.com/lostandfound/textlint-rule-ja-hiragana-keishikimeishi)：<!-- textlint-disable -->漢字よりもひらがなで表記したほうが読みやすい形式名詞を指摘<!-- textlint-enable -->
  - [ja-hiragana-fukushi](https://github.com/lostandfound/textlint-rule-ja-hiragana-fukushi)：<!-- textlint-disable -->漢字よりもひらがなで表記したほうが読みやすい副詞を指摘<!-- textlint-enable -->
    - デフォルトの辞書（fukushi.yml）をコピーし，「正しく」→「まさしく」をコメントアウト済み
  - [ja-hiragana-hojodoushi](https://github.com/lostandfound/textlint-rule-ja-hiragana-hojodoushi)：<!-- textlint-disable -->漢字よりもひらがなで表記したほうが読みやすい補助動詞を指摘<!-- textlint-enable -->
  - [no-synonyms](https://github.com/textlint-ja/textlint-rule-no-synonyms)：同義語を表記ゆれをチェック
  - [prh](https://github.com/textlint-rule/textlint-rule-prh)：[prh](https://github.com/prh/prh)による辞書ベースのチェック
    - 辞書には論文にそぐわない表現をチェックするための設定が収録済み
  - [unify-kuten-and-touten](https://github.com/kn1cht/textlint-rule-preset-ja-engineering-paper/blob/master/src/unify-kuten-and-touten.js)：句読点を統一
  - [use-si-units](https://github.com/kn1cht/textlint-rule-use-si-units)：SI単位系の単位以外の使用を禁止
- [preset-ja-technical-writing](https://github.com/textlint-ja/textlint-rule-preset-ja-technical-writing)：技術文書向けのtextlintルールプリセット
  - [sentence-length](https://github.com/textlint-rule/textlint-rule-sentence-length)：1文の長さは100文字以下
  - [max-comma](https://github.com/textlint-rule/textlint-rule-max-comma)：カンマは1文中に3つまで
  - [max-kanji-continuous-len](https://github.com/textlint-ja/textlint-rule-max-kanji-continuous-len)：連続できる最大の漢字長は6文字まで
  - [max-ten](https://github.com/textlint-ja/textlint-rule-max-ten)：読点は1文中に3つまで
  - [arabic-kanji-numbers](https://github.com/textlint-ja/textlint-rule-preset-JTF-style)：漢数字と算用数字を使い分ける
  - [no-mix-dearu-desumasu](https://github.com/textlint-ja/textlint-rule-no-mix-dearu-desumasu)：<!-- textlint-disable -->~~「ですます調」、「である調」を統一~~<!-- textlint-enable -->
    - 「である調」に統一するように変更済み
  - [ja-no-mixed-period](https://github.com/textlint-ja/textlint-rule-ja-no-mixed-period)：~~文末の句点記号として「。」を使う~~
    - preset-ja-engineering-paperに合わせて「．」に変更済み
  - [no-double-negative-ja](https://github.com/textlint-ja/textlint-rule-no-double-negative-ja)：二重否定は使用しない
  - [no-dropping-the-ra](https://github.com/textlint-ja/textlint-rule-no-dropping-the-ra)：ら抜き言葉を使用しない
  - [no-doubled-conjunctive-particle-ga](https://github.com/textlint-ja/textlint-rule-no-doubled-conjunctive-particle-ga)：逆接の接続助詞「が」を連続して使用しない
  - [no-doubled-conjunction](https://github.com/textlint-ja/textlint-rule-no-doubled-conjunction)：同じ接続詞を連続して使用しない
  - [no-doubled-joshi](https://github.com/textlint-ja/textlint-rule-no-doubled-joshi)：同じ助詞を連続して使用しない
  - [no-nfd](https://github.com/textlint-ja/textlint-rule-no-nfd)：UTF8-MAC濁点を使用しない
  - [no-invalid-control-character](https://github.com/textlint-rule/textlint-rule-no-invalid-control-character)：不必要な制御文字を使用しない
  - [no-zero-width-spaces](https://github.com/textlint-rule/textlint-rule-no-zero-width-spaces)：不必要なゼロ幅スペースを使用しない
  - [no-exclamation-question-mark](https://github.com/textlint-rule/textlint-rule-no-exclamation-question-mark)：<!-- textlint-disable -->感嘆符!！、疑問符?？を使用しない<!-- textlint-enable -->
  - [no-hankaku-kana](https://github.com/textlint-ja/textlint-rule-no-hankaku-kana)：半角カナを使用しない
  - [no-weak-phrase](https://github.com/textlint-ja/textlint-rule-ja-no-weak-phrase)：弱い日本語表現を使用しない
  - [no-successive-word](https://github.com/textlint-ja/textlint-rule-ja-no-successive-word)：同一の単語を間違えて連続しているのをチェック
  - [no-abusage](https://github.com/textlint-ja/textlint-rule-ja-no-abusage)：よくある日本語の誤用をチェック
  - [no-redundant-expression](https://github.com/textlint-ja/textlint-rule-ja-no-redundant-expression)：冗長な表現をチェック
  - [ja-unnatural-alphabet](https://github.com/textlint-ja/textlint-rule-ja-unnatural-alphabet)：入力ミスで発生する不自然なアルファベットをチェック
  - [no-unmatched-pair](https://github.com/textlint-rule/textlint-rule-no-unmatched-pair)：対になっていない括弧をチェック
- [preset-JTF-style](https://github.com/textlint-ja/textlint-rule-preset-JTF-style)：JTF日本語標準スタイルガイド
  - preset-ja-engineering-paperに合わせて句読点に関するルールを無効化済み
- [preset-ja-spacing](https://github.com/textlint-ja/textlint-rule-preset-ja-spacing)：スペース周りのスタイルを扱うtextlintルールプリセット
  - [ja-space-between-half-and-full-width](https://github.com/textlint-ja/textlint-rule-preset-ja-spacing/blob/master/packages/textlint-rule-ja-space-between-half-and-full-width)：半角文字と全角文字の間にスペースを入れるかどうか
  - [ja-no-space-between-full-width](https://github.com/textlint-ja/textlint-rule-preset-ja-spacing/blob/master/packages/textlint-rule-ja-no-space-between-full-width)：全角文字どうしの間のスペースについて
  - [ja-nakaguro-or-halfwidth-space-between-katakana](https://github.com/textlint-ja/textlint-rule-preset-ja-spacing/blob/master/packages/textlint-rule-ja-nakaguro-or-halfwidth-space-between-katakana)：カタカナ語間は中黒または半角スペースを用いてカタカナ語を区切る
  - [ja-no-space-around-parentheses](https://github.com/textlint-ja/textlint-rule-preset-ja-spacing/blob/master/packages/textlint-rule-ja-no-space-around-parentheses)：かっこの外側，内側ともにスペースを入れないようにする
  - [ja-space-after-exclamation](https://github.com/textlint-ja/textlint-rule-preset-ja-spacing/blob/master/packages/textlint-rule-ja-space-after-exclamation)：文末に感嘆符を使用し，後に別の文が続く場合は，直後に全角スペースを挿入する．文中に感嘆符を使用する場合はスペースを挿入しない
  - [ja-space-after-question](https://github.com/textlint-ja/textlint-rule-preset-ja-spacing/blob/master/packages/textlint-rule-ja-space-after-question)：文末に疑問符を使用し，後に別の文が続く場合は，直後に全角スペースを挿入する．文中に疑問符を使用する場合はスペースを挿入しない
  - [ja-space-around-code](https://github.com/textlint-ja/textlint-rule-preset-ja-spacing/blob/master/packages/textlint-rule-ja-space-around-code)：インラインコードの周りをスペースで囲むかどうか
  - [ja-space-around-link](https://github.com/textlint-ja/textlint-rule-preset-ja-spacing/blob/master/packages/textlint-rule-ja-space-around-link)：リンクの周りをスペースで囲むかどうか
- [preset-ai-writing](https://github.com/textlint-ja/textlint-rule-preset-ai-writing)：AIっぽい記述パターンを検出し，より自然な日本語表現を促す

##### ルール

- Rules：Global
  - [terminology](https://github.com/sapegin/textlint-rule-terminology)：用語のチェック
  - [doubled-spaces](https://github.com/iwamatsu0430/textlint-rule-doubled-spaces)：スペースを連続して使用しない
- Rules：Japanese
  - [ja-no-orthographic-variants](https://github.com/hata6502/textlint-rule-ja-no-orthographic-variants)：表記ゆれをチェック
  - [ja-overlooked-typo](https://github.com/GunseiKPaseri/textlint-rule-ja-overlooked-typo)：見逃しがちなタイプミスを検出
  - [no-mixed-zenkaku-and-hankaku-alphabet](https://github.com/textlint-ja/textlint-rule-no-mixed-zenkaku-and-hankaku-alphabet)：全角と半角アルファベットの混在をチェック
  - [no-insert-dropping-sa](https://github.com/textlint-ja/textlint-rule-no-insert-dropping-sa)：サ抜き，サ入れ表現の誤用をチェック
  - [prefer-tari-tari](https://github.com/textlint-ja/textlint-rule-prefer-tari-tari)：例示・並列・対表現の「〜たり〜たりする」をチェック
- その他
  - [no-kangxi-radicals](https://github.com/xl1/textlint-rule-no-kangxi-radicals)：康煕部首を検出
  - [no-dropping-i](https://github.com/textlint-ja/textlint-rule-no-dropping-i)：い抜き言葉を検出
  - [no-insert-re](https://github.com/textlint-ja/textlint-rule-no-insert-re)：れ足す言葉を検出

##### フィルター

- [comments](https://github.com/textlint/textlint-filter-rule-comments)：ディレクティブコメントを使用してエラーを無視

### Python環境

図表の作成等に使用することを想定してPython環境を構築している．

- [uv](https://github.com/astral-sh/uv)：パッケージマネージャー
- [Ruff](https://github.com/astral-sh/ruff)：リンター・フォーマッター
  - [charliermarsh.ruff](https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff)：VS Code拡張機能
- Code Runner：VS Code拡張機能（[formulahendry.code-runner](https://marketplace.visualstudio.com/items?itemName=formulahendry.code-runner)）
  - `uv run`を使用してPythonスクリプトを実行するように設定済み

### 補助ツール

- [dprint](https://dprint.dev/)：フォーマッター
  - npmパッケージとしてインストール済み
  - [dprint.dprint-vscode](https://marketplace.visualstudio.com/items?itemName=dprint.dprint-vscode)：VS Code拡張機能
- [EditorConfig](https://editorconfig.org/)：コーディングスタイル設定ファイル
  - [EditorConfig.EditorConfig](https://marketplace.visualstudio.com/items?itemName=EditorConfig.EditorConfig)：VS Code拡張機能
- [Git](https://git-scm.com/)：バージョン管理ツール
  - GitLens：VS Code拡張機能（[eamodio.gitlens](https://marketplace.visualstudio.com/items?itemName=eamodio.gitlens)）

## CI

GitHub Actionsでlintとビルドを自動化している（`.github/workflows/ci.yml`）．\
`main`ブランチへのpushとPull Requestの両方でワークフローが実行される．

### lintジョブ

`pnpm install`後，以下を検証する．

- textlintによる`.tex`ファイルの校正
- dprintによるフォーマットチェック
- Ruffによる`.py`ファイルのリント

### buildジョブ

`paperist/texlive-ja:latest`コンテナ上で，`src/`直下の各ディレクトリのうちMakefileがあるものをすべて`make`でビルドする．\
生成されたPDFはアーティファクト（`pdfs`）として保存される．

## ライセンス

このテンプレートは [Unlicense](https://unlicense.org/) の下で公開されている．\
自由に使用・改変・配布してよい．

各種ツールやパッケージは，それぞれのライセンスに従うものとする．
