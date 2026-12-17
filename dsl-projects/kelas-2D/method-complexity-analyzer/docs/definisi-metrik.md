# Definisi Metrik

Semua metrik dihitung dari parse tree Tree-sitter (grammar `tree-sitter-java`), bukan dari teks mentah.

| Metrik | Definisi | Node CST yang dipakai |
|---|---|---|
| `PARAMETERS` | Jumlah parameter method, termasuk parameter varargs | `formal_parameters` → `formal_parameter`, `spread_parameter` |
| `STATEMENTS` | Jumlah statement di dalam method, termasuk yang bersarang | anak bernama dari `block`; isi `switch_block_statement_group`; isi `switch_rule` yang bukan `block` |
| `BRANCHES` | Jumlah titik keputusan | `if_statement`, `for_statement`, `enhanced_for_statement`, `while_statement`, `do_statement`, `catch_clause`, `ternary_expression`, `switch_label` bertipe `case`, serta operator `&&` dan `\|\|` pada `binary_expression` |
| `COMPLEXITY` | Kompleksitas siklomatik = 1 + `BRANCHES` | |

## Keputusan desain

- Komentar tidak dihitung sebagai statement.
- `int i = 0` di kepala `for` bukan statement tersendiri (bukan anak `block`).
- Satu rangkaian `if / else if` dan satu `try / catch` dihitung satu statement pada tingkatnya. `else if` dan `catch` tetap dihitung sebagai cabang.
- Tiap `case` dihitung satu cabang. `switch` sendiri dan `default` tidak dihitung. `case 2, 3 ->` dihitung satu cabang.
- `yield` di dalam block pada `case ... ->` dihitung satu statement.
- Method atau kelas bersarang di dalam method tidak ikut dihitung ke method induk.
- Lambda belum diperlakukan khusus: isinya ikut dihitung ke method yang membungkusnya.

## Cakupan dan keterbatasan

- Yang diperiksa hanya `method_declaration`. Konstruktor dan initializer belum diperiksa (Checkstyle memeriksa keduanya).
- Kesesuaian dengan Checkstyle `CyclomaticComplexity` (pengaturan bawaan): `switch` tidak dihitung, setiap `case` dihitung satu, sama dengan implementasi ini.
- Guard `when` pada label `case` belum dihitung sebagai cabang (Checkstyle menghitungnya).
