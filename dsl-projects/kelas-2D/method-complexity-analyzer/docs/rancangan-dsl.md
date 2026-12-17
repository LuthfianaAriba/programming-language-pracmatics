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

## 9. Aturan validasi dan semantic analysis
Setelah parsing (bentuk sah) dan sebelum evaluasi, `analyzer/semantic.py` memeriksa makna aturan:

| Kode | Jenis | Kondisi |
|---|---|---|
| `DUPLIKAT_METRIK` | Error | Metrik yang sama ditulis dua kali dalam satu blok |
| `DUPLIKAT_BLOK` | Error | Dua blok `CHECK` untuk target yang sama |
| `BATAS_TIDAK_VALID` | Error | `MAX COMPLEXITY` kurang dari 1 (kompleksitas minimal 1) |
| `ATURAN_REDUNDAN` | Peringatan | `MAX BRANCHES` dan `MAX COMPLEXITY` saling menutupi, karena kompleksitas = 1 + cabang |

Pada tahap evaluasi, method yang disebut aturan tetapi tidak ada di source dilaporkan ERROR.

## 10. Arsitektur
    Java  --Tree-sitter--> parse tree --extractor--> metrik per method ----\
                                                                            evaluator --> report
    DSL   --Lark--> parse tree DSL --interpreter--> objek aturan --semantic analysis--/

| Tahap | File |
|---|---|
| Parse Java dan hitung metrik | `analyzer/extractor.py` |
| Parse DSL | `analyzer/dsl_parser.py`, `grammar.lark` |
| Interpreter | `analyzer/interpreter.py` |
| Semantic analysis | `analyzer/semantic.py` |
| Evaluator | `analyzer/evaluator.py` |
| Laporan | `analyzer/report.py` |
| Orkestrasi | `main.py` |

## 11. Kode keluar
0 semua aturan lulus, 1 ada FAIL atau ERROR, 2 file tidak ditemukan, 3 sintaks Java salah,
4 sintaks DSL salah, 5 kesalahan semantik pada aturan DSL.

## 12. Keterbatasan
- Lambda belum diperlakukan khusus.
- Batas pada contoh adalah acuan, bukan kebenaran mutlak; tim dapat mengubahnya di file `.dsl`.
- Hanya Java yang didukung.
