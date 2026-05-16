"""厳密な整列テストを生成。各記号を「2桁固定フィールド(記号+空白1)」に置き、
構造(罫線/境界/ラベル)は全部 ASCII。端末が記号を1セルで描けば全行の '|' が
ルーラと一直線になる。ずれた行 = その行の記号を端末が2セル扱いしている。"""
GROUPS = {
    "blackbd": "ℝℤℚℕℂℍℙ𝔸𝔹𝔻𝔼𝕂𝕄𝕊𝕋𝕏𝕐𝟘𝟙𝟚𝟛𝟜𝟝",
    "fraktur": "𝔄𝔅ℭ𝔇𝔈𝔉𝔊ℌℑ𝔍𝔎ℜ𝔖𝔗𝔘𝔙𝔚𝔛𝔜ℨ𝔞𝔟𝔠𝔡",
    "script ": "𝒜ℬ𝒞𝒟ℰℱ𝒢ℋℐ𝒥𝒦ℒℳ𝒩𝒪𝒫𝒬ℛ𝒮𝒯𝒰𝒱𝒲𝒳",
    "greek-l": "αβγδεζηθικλμνξοπρςστυφχψω",
    "greek-U": "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ",
    "relatns": "=≠≈≃≅≡≢≤≥≪≫≦≧⩽⩾∼≜≝≐∝≺≻⊑⊒",
    "set-log": "∈∉∋∅⊂⊃⊆⊇⊊⊋∪∩⊌∖∀∃∄∧∨¬⊻⊼⊽⊥",
    "operatr": "+-±∓×÷⋅∘∗⊕⊖⊗⊘⊙⊚⊛⊞⊟⊠⊡⨁⨂⨄",
    "big-ops": "∑∏∐⋃⋂⨆⨅⋁⋀∫∬∭∮∯∰√∛∜∞∂∇ℵℶ",
    "arrows ": "→←↔⇒⇐⇔↦⟶⟵⟷⟼↪↩⇀⇌↑↓↕⤳⇉↠↣⊸⟜",
    "delims ": "()[]{}⟨⟩⌈⌉⌊⌋‖⟦⟧⦃⦄⟪⟫⌜⌝⌞⌟",
}
N = 24                       # 1行あたりの記号数
field = 2                    # 各記号フィールド幅 (記号1 + 空白1)
labelw = 8                   # "label| " の幅 (ASCII)
total = labelw + N * field   # '|' が来るべき桁

print("strict align test : すべて1セルなら各行末 '|' が ruler と一直線")
ruler = " " * labelw + ("|" + " " * (field - 1)) * N
print("ruler   " + "".join(str(i % 10) for i in range(N * field)) + "|")
print("-" * (total) + "+")
for name, s in GROUPS.items():
    cells = "".join((c + " ") for c in list(s)[:N])
    cells += " " * (N * field - len(cells))  # 念のため不足分パディング
    print(f"{name}| {cells}|")
print("-" * (total) + "+")
print("OK = 末尾 '|' が全行そろう / NG行 = その記号を端末が2セル描画")
