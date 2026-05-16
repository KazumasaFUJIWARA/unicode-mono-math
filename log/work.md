
## 2026-05-16T20:43:35+09:00

unicode-mono-math: JuliaMono 導入と曖昧幅問題の切り分け

目的: 端末で Unicode 数式記号を桁ずれ・豆腐なく表示。方針 = 既製 JuliaMono 採用 + Windows Terminal(WSL)。フォント自作(path B)は不採用。

実施:
- JuliaMono v0.062 TTF 14ウェイトを juliamono/ に取得(無改変)。
- Windows 現ユーザに登録: %LOCALAPPDATA%\Microsoft\Windows\Fonts + HKCU\...\Fonts。スクリプト juliamono/install-windows.ps1。DirectWrite ファミリ名 = "JuliaMono"。
- WT settings.json 編集: profiles.defaults.font.face=JuliaMono / 既定 Debian(WSL) profile の face を Cascadia Mono→JuliaMono。バックアップ: LocalState/settings.json.bak.20260516-153511。
- README.md / sample.txt / gen_sample.py / LICENSE.JuliaMono を配置。

ライセンス: OFL-1.1, Reserved Font Name "JuliaMono"。無改変ゆえ改名不要・利用/再配布OK。将来マージ自作する場合のみ改名必須。

切り分け結果:
- .venv に fonttools。実測で JuliaMono は崩れて見えた記号を全部保有(欠落0)→フォントは無罪。
- 崩れる記号 = East Asian Width=Ambiguous の集合と完全一致。tmux/screen 無し、vim ambiwidth=single、locale ja_JP.UTF-8。
- WT 版 1.24.11321.0(曖昧幅=1セル化の修正済み版)。
- 重要な訂正: 初版 sample.txt は手詰めパディング+境界に曖昧幅 │ を使っており誤検出していた。gen_sample.py で全構造 ASCII・1記号=2桁固定の厳密格子に再生成、sample.txt 上書き。inspect_widths.py は削除。

結論: 曖昧幅のセル数はフォントでは直せない(端末+ロケール所管)。

次アクション(ユーザ待ち): WT を完全再起動 → `cat sample.txt` で末尾 | の整列を目視。全行揃えば font/端末とも正常(初期の崩れは検証ファイル不備)。特定行のみ右ずれなら端末が曖昧幅を2セル描画→端末側対処へ進む。
