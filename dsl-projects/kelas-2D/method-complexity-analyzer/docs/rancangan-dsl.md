# Rancangan DSL: Method Complexity Analyzer

## 1. Tujuan
DSL untuk menuliskan batas ukuran method pada kode Java sebagai aturan, lalu memeriksa
source Java terhadap aturan itu secara otomatis. Tujuannya menandai method yang terlalu
panjang atau terlalu rumit.

## 2. Pengguna dan ruang lingkup
- Pengguna: developer dan reviewer yang ingin menegakkan batas ukuran method di tim.
- Cakupan: empat metrik per method (jumlah parameter, statement, cabang, kompleksitas siklomatik).
- Di luar cakupan: metrik tingkat kelas atau file, deteksi duplikasi kode, saran perbaikan otomatis.

## 3. Praktik atau standar acuan
Lihat bagian 3 pada `README.md`. Ringkasnya: batas kompleksitas 10 (McCabe, NIST SP 500-235,
Checkstyle `CyclomaticComplexity`), parameter 7 (Checkstyle `ParameterNumber`), statement 30
(Checkstyle `ExecutableStatementCount`).

## 4. Karakteristik DSL
- Deklaratif: aturan hanya menyatakan batas, bukan cara menghitungnya.
- Terpisah dari kode: aturan disimpan di file `.dsl`, mengubah batas tidak mengubah program.
- Dibangun dari parse tree: nilai metrik dihitung dari node parse tree Tree-sitter (`tree-sitter-java`),
  bukan dari teks mentah. Aturan DSL sendiri dibaca sebagai parse tree oleh Lark.

## 5. Contoh program DSL
    // Batas acuan
    CHECK METHOD
        MAX PARAMETERS 7
        MAX STATEMENTS 30
        MAX COMPLEXITY 10
    END

    // Batas khusus untuk satu method
    CHECK METHOD nilai
        MAX BRANCHES 8
    END

## 6. Sintaks (EBNF)
    program   = check, { check } ;
    check     = "CHECK", "METHOD", [ NAME ], rule, { rule }, "END" ;
    rule      = "MAX", METRIK, NUMBER ;
    METRIK    = "PARAMETERS" | "STATEMENTS" | "BRANCHES" | "COMPLEXITY" ;
    NAME      = (letter | "_"), { letter | digit | "_" } ;
    NUMBER    = digit, { digit } ;
    (* spasi dan komentar "// ..." diabaikan *)

Versi Lark ada di `grammar.lark`.

## 7. Semantik
| Konstruksi | Arti |
|---|---|
| `CHECK METHOD ... END` | Aturan berlaku untuk semua method di source |
| `CHECK METHOD nama ... END` | Aturan hanya untuk method bernama `nama` |
| `MAX metrik n` | Nilai metrik method harus kurang dari atau sama dengan `n` |

Hasil per aturan: PASS (nilai <= batas), FAIL (nilai > batas), ERROR (method yang diminta tidak ada, atau file Java rusak).

## 8. Metrik
Definisi lengkap dan node parse tree yang dipakai ada di `docs/definisi-metrik.md`.
