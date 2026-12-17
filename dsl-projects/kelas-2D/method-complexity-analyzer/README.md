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
[method yang terlalu panjang atau terlalu banyak percabangan sulit dipahami dan diuji.
DSL ini menuliskan batas ukuran method sebagai aturan, lalu memeriksa source Java secara otomatis.]

## 3. Praktik atau Standar Acuan

### 3.1 Acuan yang digunakan

| Metrik di DSL | Praktik / standar | Ketentuan yang diacu | Nilai acuan |
|---|---|---|---|
| COMPLEXITY | McCabe (1976) dan NIST SP 500-235 (1996) | Batas kompleksitas siklomatik per method | 10 (batas atas 15) |
| COMPLEXITY | Checkstyle CyclomaticComplexity | Titik keputusan: while, do, for, if, switch, case, catch, ?, &&, \|\| | default 10 |
| PARAMETERS | Checkstyle ParameterNumber | Jumlah parameter method | default 7 |
| PARAMETERS | Clean Code (R. C. Martin) | Sebaiknya kurang dari 3 parameter | 3 (ketat) |
| STATEMENTS | Checkstyle ExecutableStatementCount | Jumlah executable statement | default 30 |

### 3.2 Alasan pemilihan acuan standar akademik (McCabe, NIST) dipadukan dengan tool yang dipakai di industri (Checkstyle)
agar batasnya dapat dipertanggungjawabkan.

### 3.3 Keterkaitan acuan dengan rules DSL

| Ketentuan acuan | Rule DSL |
|---|---|
| Kompleksitas maksimal 10 | MAX COMPLEXITY 10 |
| Parameter maksimal 7 | MAX PARAMETERS 7 |
| Statement maksimal 30 | MAX STATEMENTS 30 |

## 4. Rancangan DSL
[TODO]

## 5. Grammar DSL
[TODO]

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
5. Checkstyle, Size Violations (ExecutableStatementCount). https://checkstyle.sourceforge.io/version/8.0/config_sizes.html
6. R. C. Martin, Clean Code, Prentice Hall, 2008.
