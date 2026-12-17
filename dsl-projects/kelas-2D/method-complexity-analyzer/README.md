# Method Complexity Analyzer DSL

## 1. Identitas Proyek
- Nama DSL: Method Complexity Analyzer DSL
- Nama Kelompok: NakBeres
- Anggota Kelompok:
  - Ghevira Alviani Kamila (251524103)
  - Luthfiana Ariba Kusna (251524110)
- Kelas: 2D (D4 Teknik Komputer dan Informatika)
- Topik DSL: Method Complexity Analyzer (topik 3)

## 2. Latar Belakang dan Tujuan

### 2.1 Latar Belakang
Method yang terlalu panjang, terlalu banyak parameter, atau terlalu banyak percabangan
sulit dipahami, sulit diuji, dan mudah menimbulkan bug. Karena itu banyak tim membuat
batas ukuran method, misalnya kompleksitas maksimal 10 atau parameter maksimal 7.

Masalahnya, batas seperti ini sering hanya tertulis sebagai kesepakatan tim dan dicek
manual saat code review. Cara ini memakan waktu dan hasilnya bisa berbeda antar
pemeriksa. Alat yang sudah ada, seperti Checkstyle, memang bisa memeriksa secara otomatis,
tetapi aturannya ditulis dalam konfigurasi XML yang tidak dirancang khusus untuk
membahas ukuran method.

Method Complexity Analyzer DSL dibuat agar batas tersebut dapat ditulis sebagai aturan
yang singkat dan mudah dibaca, misalnya:

    CHECK METHOD
        MAX PARAMETERS 7
        MAX COMPLEXITY 10
    END

Aturan ini disimpan terpisah dari program, sehingga batas bisa diubah tanpa mengubah kode.
Source Java dibaca dengan Tree-sitter, nilai metriknya dihitung dari parse tree, lalu
dibandingkan dengan aturan yang ditulis di DSL.

### 2.2 Tujuan
- Menyediakan DSL sederhana untuk menuliskan batas ukuran method Java.
- Memeriksa source Java terhadap aturan tersebut secara otomatis dan melaporkan hasilnya(PASS, FAIL, atau ERROR) untuk setiap method.
- Mengacu pada praktik dan standar yang dapat dipertanggungjawabkan (McCabe, NIST, Checkstyle) agar batas yang dipakai tidak asal.
- Memeriksa aturan DSL itu sendiri (semantic analysis) supaya aturan yang salah atau bertentangan terdeteksi sebelum dipakai.

## 3. Praktik atau Standar Acuan

### 3.1 Acuan yang digunakan

| Metrik di DSL | Praktik / standar | Ketentuan yang diacu | Nilai acuan |
|---|---|---|---|
| COMPLEXITY | McCabe (1976) dan NIST SP 500-235 (1996) | Batas kompleksitas siklomatik per method | 10 (batas atas 15) |
| COMPLEXITY | Checkstyle CyclomaticComplexity | Titik keputusan: while, do, for, if, switch, case, catch, ?, &&, \|\| | default 10 |
| PARAMETERS | Checkstyle ParameterNumber | Jumlah parameter method | default 7 |
| PARAMETERS | Clean Code (R. C. Martin) | Sebaiknya kurang dari 3 parameter | 3 (ketat) |
| STATEMENTS | Checkstyle ExecutableStatementCount | Jumlah executable statement | default 30 |

Catatan: pada pengaturan bawaan Checkstyle, token `switch` tidak menambah nilai kompleksitas
sedangkan setiap `case` menambah satu. Implementasi kami mengikuti perilaku yang sama.
Untuk `STATEMENTS`, angka 30 diambil dari batas bawaan Checkstyle, tetapi cara menghitung
statement mengikuti definisi kami sendiri (lihat `docs/definisi-metrik.md`).

### 3.2 Alasan Pemilihan Acuan
Standar akademik (McCabe, NIST) dipadukan dengan tool yang dipakai di industri (Checkstyle) agar batasnya dapat dipertanggungjawabkan.

### 3.3 Keterkaitan acuan dengan rules DSL

| Ketentuan acuan | Rule DSL |
|---|---|
| Kompleksitas maksimal 10 | MAX COMPLEXITY 10 |
| Parameter maksimal 7 | MAX PARAMETERS 7 |
| Statement maksimal 30 | MAX STATEMENTS 30 |

## 4. Rancangan DSL
### 4.1 Karakteristik
- Deklaratif: aturan hanya menyatakan batas, bukan cara menghitungnya.
- Terpisah dari kode: aturan disimpan di file `.dsl`, mengubah batas tidak mengubah program.
- Dibangun dari parse tree: nilai metrik dihitung dari node parse tree Tree-sitter
  (`tree-sitter-java`), sedangkan aturan DSL dibaca sebagai parse tree oleh Lark.
  
### 4.2 Pengguna dan ruang lingkup
Pengguna: developer dan reviewer yang ingin menegakkan batas ukuran method di tim.
Cakupan: empat metrik per method (`PARAMETERS`, `STATEMENTS`, `BRANCHES`, `COMPLEXITY`).
Di luar cakupan: metrik tingkat kelas atau file, dan deteksi duplikasi kode.

### 4.3 Contoh program DSL
    CHECK METHOD
        MAX PARAMETERS 7
        MAX STATEMENTS 30
        MAX COMPLEXITY 10
    END

    CHECK METHOD nilai
        MAX BRANCHES 8
    END

`CHECK METHOD` tanpa nama berlaku untuk semua method, dengan nama hanya untuk method itu.
`MAX metrik n` berarti nilai metrik harus kurang dari atau sama dengan `n`.
Hasil per aturan: PASS, FAIL, atau ERROR.

### 4.4 Metrik
Definisi tiap metrik dan node parse tree yang dipakai ada di `docs/definisi-metrik.md`.
Rancangan lengkap ada di `docs/rancangan-dsl.md`.

## 5. Grammar DSL
Grammar ada di `grammar.lark` (format Lark, parser LALR):

```lark
start: check+

check: "CHECK" "METHOD" NAME? rule+ "END"

rule: "MAX" METRIK NUMBER

METRIK: "PARAMETERS" | "STATEMENTS" | "BRANCHES" | "COMPLEXITY"
NAME: /[a-zA-Z_][a-zA-Z0-9_]*/
NUMBER: /[0-9]+/

COMMENT: /\/\/[^\n]*/

%import common.WS
%ignore WS
%ignore COMMENT
```

Padanan EBNF:

    program = check, { check } ;
    check   = "CHECK", "METHOD", [ NAME ], rule, { rule }, "END" ;
    rule    = "MAX", METRIK, NUMBER ;
    METRIK  = "PARAMETERS" | "STATEMENTS" | "BRANCHES" | "COMPLEXITY" ;

| Elemen grammar | Arti | Berasal dari acuan |
|---|---|---|
| `check+` | Satu file boleh berisi beberapa blok aturan | |
| `NAME?` | Nama method opsional: kosong berarti semua method | |
| `rule+` | Satu blok berisi satu atau lebih batas | |
| `METRIK` | Empat metrik yang dibatasi | Kompleksitas (McCabe, NIST), parameter dan statement (Checkstyle) |
| `%ignore COMMENT` | Komentar `// ...` diabaikan | |

Contoh parse tree DSL dari Lark untuk `CHECK METHOD MAX PARAMETERS 7 MAX COMPLEXITY 10 END`
dan `CHECK METHOD nilai MAX BRANCHES 8 END`:

    start
      check
        rule
          PARAMETERS
          7
        rule
          COMPLEXITY
          10
      check
        nilai
        rule
          BRANCHES
          8

Kata kunci seperti `CHECK` dan `END` tidak muncul sebagai node karena berupa string literal.

## 6. Rules dan Semantic Analysis
[TODO]

## 7. Implementasi
[TODO]

## 8. Pengujian
[TODO]

## 9. Kesimpulan
[TODO]

## 10. Referensi
1. T. J. McCabe, "A Complexity Measure", IEEE Transactions on Software Engineering, SE-2(4), 1976.
2. D. R. Wallace, A. H. Watson, T. J. McCabe, "Structured Testing: A Testing Methodology Using the Cyclomatic Complexity Metric", NIST SP 500-235, 1996. https://doi.org/10.6028/NIST.SP.500-235
3. Checkstyle, CyclomaticComplexity. https://checkstyle.sourceforge.io/checks/metrics/cyclomaticcomplexity.html
4. Checkstyle, ParameterNumber. https://checkstyle.org/checks/sizes/parameternumber.html
5. Checkstyle, Size Violations (ExecutableStatementCount). https://checkstyle.sourceforge.io/checks/sizes/executablestatementcount.html
6. R. C. Martin, Clean Code, Prentice Hall, 2008.
