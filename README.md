# unicode-mono-math

WSL（Debian 等）+ **Windows Terminal** で、Unicode 数式記号（黑板太字・フラクトゥール・関係演算子など）を
**桁ずれ・豆腐（□）なし**で等幅表示するための設定一式です。

- リモート: `git@github.com:KazumasaFUJIWARA/unicode-mono-math.git`
- 方針: フォントは**自作しない**。既製 **[JuliaMono](https://github.com/cormullion/JuliaMono) v0.062** を無改変で入れ、端末の既定フォントに指定するだけ。

---

## 何が起きていたか（背景）

等幅フォント（例: Cascadia Mono）だけを使うと、数式用 Unicode の多くが**グリフを持たない**。
端末は別フォントへフォールバックし、文字ごとにセル幅がばらつくため、表や式の列がずれる（豆腐が出る行もある）。

```
ベース等幅フォント → 数式グリフなし → 別フォントへフォールバック → 幅が不定 → 桁ずれ
```

## 何をしているか（解決の考え方）

数式グリフを**最初から全部入っている 1 本の等幅フォント**に切り替え、フォールバックをなくす。

| 層 | やること |
|----|----------|
| フォント | `juliamono/` の TTF 14 ウェイトを Windows に per-user インストール |
| 端末 | Windows Terminal の `font.face` を `JuliaMono` に変更（WSL プロファイル含む） |
| 検証 | `sample.txt` で「各記号が 1 セル幅か」を目視確認 |

フォント改変（path B: ベース等幅に数式をマージして自作）は**採用していない**。
OFL の Reserved Font Name 上、改変版は別名が必須になるため。

---

## リポジトリ構成

| パス | 内容 |
|------|------|
| `juliamono/*.ttf` | JuliaMono v0.062（14 ウェイト、**無改変**） |
| `juliamono/LICENSE` | フォント本体の SIL OFL 1.1 全文 |
| `juliamono/install-windows.ps1` | 現ユーザーの `%LOCALAPPDATA%\...\Fonts` へコピー + レジストリ登録 |
| `LICENSE.JuliaMono` | 本リポジトリ向けのライセンス要約 |
| `gen_sample.py` | 整列検証用 `sample.txt` を生成するスクリプト |
| `sample.txt` | 生成済みの検証出力（`cat` して目視） |
| `log/work.md` | 調査・切り分けの作業ログ |
| `.venv/` | 調査用（fonttools）。git 管理外 |

DirectWrite が認識するファミリ名は **`JuliaMono`**。

---

## セットアップ手順

### 1. フォントを Windows に入れる

PowerShell でリポジトリ内から実行（管理者権限不要）:

```powershell
cd path\to\unicode-mono-math\juliamono
.\install-windows.ps1
```

`%LOCALAPPDATA%\Microsoft\Windows\Fonts` に TTF がコピーされ、
`HKCU\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts` に登録されます。

### 2. Windows Terminal のフォントを変える

`%LOCALAPPDATA%\Packages\Microsoft.WindowsTerminal_8wekyb3d8bbwe\LocalState\settings.json` を編集:

- `profiles.defaults.font.face` → `"JuliaMono"`
- 使う WSL プロファイル（例: Debian）の `font.face` も `"JuliaMono"`

編集前にバックアップを取ること（例: `settings.json.bak.YYYYMMDD-HHMMSS`）。

### 3. 端末を再起動

Windows Terminal を**すべて閉じて**開き直す（per-user フォントの再読込のため）。

### 4. 検証

WSL の新しいタブで:

```bash
cd /mnt/c/Users/.../unicode-mono-math   # 実際の clone 先
cat sample.txt
```

**成功**: 各行の右端 `|`（ASCII）が `ruler` 行と一直線に揃う。  
**失敗**: 特定行だけ右にずれる → その行の記号のいずれかを端末が **2 セル**（全角）扱いしている。

`sample.txt` を作り直す場合:

```bash
python3 gen_sample.py > sample.txt
```

---

## 検証ファイルの設計（`gen_sample.py`）

初版の `sample.txt` は手詰めパディングと、境界に **East Asian Width = Ambiguous** の `│` を使っていたため、
端末が正常でも「ずれている」ように見える誤検出がありました。

現在の生成ルール:

- 罫線・境界・ラベルは**すべて ASCII**（末尾の区切りは `|`）
- 各記号は **2 桁固定**（記号 1 + 空白 1）
- 1 行 24 記号 × 11 グループ（黑板太字、ギリシャ、関係演算子など）

端末が各記号を 1 セルで描けば、全行末の `|` が揃います。ずれた行は「その行に 2 セル扱いの記号がある」サインです。

---

## 調査で分かったこと

fonttools で JuliaMono のグリフ有無を確認した結果、検証に使った記号は**すべてフォント内に存在**（欠落 0）。
桁ずれの主因はフォント欠落ではなく、次の組み合わせでした。

1. **フォールバック幅のばらつき**（上記）→ JuliaMono 一本化で解消
2. **曖昧幅（Ambiguous）** … `=` `+` `(` など。セル幅は**端末 + ロケール**が決める（フォントでは直せない）
3. **検証ファイルの不備**（上記）→ `gen_sample.py` で修正

参考環境: `locale` = `ja_JP.UTF-8`、`vim` の `ambiwidth=single`、tmux/screen なし、
Windows Terminal 1.24 系（曖昧幅を 1 セルに寄せる修正が入った版）。

---

## 開発用（任意）

グリフ調査用に fonttools を入れる場合:

```bash
python3 -m venv .venv
.venv/bin/pip install fonttools
```

`.venv/` は `.gitignore` 済みです。

---

## ライセンス

JuliaMono は **SIL Open Font License 1.1**（Copyright (c) 2020–2023 cormullion）、
**Reserved Font Name: "JuliaMono"**。

- 無改変での利用・インストール・再配布: 許諾範囲内（本リポジトリも同梱配布に準拠）
- 義務: `juliamono/LICENSE` および `LICENSE.JuliaMono` を同梱すること
- **改名は不要**（無改変のため）。改変版を作る場合のみ別名が必須

---

## 関連リンク

- 上流フォント: https://github.com/cormullion/JuliaMono
- JuliaMono リリース v0.062: https://github.com/cormullion/JuliaMono/releases/tag/v0.062
