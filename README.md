# IF3070-Dasar-Intelegensi-Artifisial-Tubes-1-G35
Pengepakan Barang (Bin Packing Problem) merupakan sebuah masalah optimasi yang bertujuan untuk menempatkan sekumpulan barang dengan ukuran yang berbeda-beda ke dalam sejumlah kontainer. Setiap kontainer yang digunakan dalam masalah ini memiliki kapasitas yang sama dan seragam.

Sebuah solusi pengepakan barang harus memenuhi syarat-syarat sebagai berikut:
- Tujuan utama adalah meminimalkan jumlah kontainer yang digunakan
- Total ukuran seluruh barang yang ditempatkan di dalam satu kontainer tidak boleh melebihi kapasitas kontainer tersebut. Solusi yang melanggar aturan ini dianggap tidak valid (invalid)

Melalui tugas besar ini, kami akan melakukan implementasi dari algoritma local search untuk menemukan solusi optimal dari Bin Packing Problem (menggunakan jumlah kontainer sesedikit mungkin). Kami juga akan melakukan eksperimen dan analisis terhadap performa dari setiap algoritma local search yang diimplementasikan.

Pada tugas besar ini kami akam mengimplementasikan beberapa algoritma local search, yakni
- Algoritma Steepest Ascent Hill-climbing (hc)
- Algoritma Random Restart Hill-climbing (rr)
- Algoritma Stochastic Hill-climbing (st)
- Algoritma Hill-climbing with Sideways Move (sw)
- Algoritma Simulated Annealing	(sa)
- Algoritma Genetic (ga)

# Cara Setup Program
- Clone repository ke perangkat yang ingin digunakan
- Lakukan instalasi untuk semua depedensi yang diperlukan seperti numpy dan matplotlib

# Cara Run Program
- Buka directory src project
- Jalankan file main.py dan file input JSON yang ingin di tes dengan algoritma yang ingin digunakan
- Contoh command : python main.py input.json -a all

# Pembagian Tugas Tiap Anggota Kelompok
| No. | Nama                  | NIM       | Kegiatan                                                                                                           |
|-----|------------------------|-----------|---------------------------------------------------------------------------------------------------------------------|
| 1.  | Raka Adhitya Nugraha  | 18223013  | - Mengerjakan implementasi simulated annealing algorithm<br>- Membuat main.py dan mengintegrasikan local search algorithm ke main<br>- Mengerjakan hasil eksperimen dan analisis simulated annealing algorithm pada Laporan Tugas Besar<br>- Melakukan integrasi pada algoritma-algoritma Local Search yang digunakan                 |                 |
| 2.  | Daniel A. M. Sipayung | 18223031  | - Mengerjakan implementasi steepest ascent, random restart, dan stochastic hill-climbing beserta hill-climbing with sideways move <br>- Mengerjakan hasil eksperimen dan analisis hill-climbing pada Laporan Tugas Besar |
| 3.  | Muhammad Naufal Fathan | 18223059  | - Mengerjakan implementasi genetic algorithm <br>- Mengerjakan hasil eksperimen dan analisis genetic algorithm pada Laporan Tugas Besar |