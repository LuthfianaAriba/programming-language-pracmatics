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

## Hitungan manual pembanding

| File | Method | Parameter | Statement | Cabang | Kompleksitas |
|---|---|---|---|---|---|
| `Sederhana.java` | `tambah` | 2 | 2 | 0 | 1 |
| `Sederhana.java` | `cetak` | 1 | 1 | 0 | 1 |
| `BanyakCabang.java` | `nilai` | 2 | 9 | 8 | 9 |
| `SwitchTernary.java` | `f` | 2 | 12 | 6 | 7 |

Rincian `BanyakCabang.nilai`: cabang = `if`, `&&`, `else if`, `else if`, `||`, `else if`, `for`, `if` (8). Statement = 3 di body method, 4 di block `if` dan `else if`, 1 di block `for`, 1 di block `if` dalam `for` (9).

Rincian `SwitchTernary.f`: cabang = 3 `case` gaya lama, 2 `case` gaya panah, 1 `? :` (6). Statement = 4 di body, 5 di bawah `case` gaya lama, 3 di `switch` gaya panah, termasuk satu `yield` (12).

Semua angka di atas dicocokkan dengan hasil `python main.py` dan `python test_cases/run_tests.py`.
