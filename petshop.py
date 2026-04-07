import numpy as np                  # Mengimpor library numpy untuk membuat rentang nilai numerik
import skfuzzy as fuzz              # Mengimpor library skfuzzy untuk membuat himpunan fuzzy
from skfuzzy import control as ctrl # Mengimpor modul control untuk membangun sistem fuzzy

barang_terjual = ctrl.Antecedent(np.arange(0,101,1), 'barang_terjual')  # Membuat variabel input barang_terjual dengan rentang nilai 0 sampai 100
permintaan = ctrl.Antecedent(np.arange(0,301,1), 'permintaan')          # Membuat variabel input permintaan dengan rentang nilai 0 sampai 300
harga = ctrl.Antecedent(np.arange(0,100001,1), 'harga')                 # Membuat variabel input harga dengan rentang nilai 0 sampai 100000
profit = ctrl.Antecedent(np.arange(0,4000001,1), 'profit')              # Membuat variabel input profit dengan rentang nilai 0 sampai 4000000
stok_makanan = ctrl.Consequent(np.arange(0,1001,1), 'stok_makanan')     # Membuat variabel output stok_makanan dengan rentang nilai 0 sampai 1000

# barang terjual
barang_terjual['Rendah'] = fuzz.trimf(barang_terjual.universe, [0,0,40])     # Mendefinisikan himpunan fuzzy Rendah untuk barang_terjual dengan fungsi segitiga
barang_terjual['Sedang'] = fuzz.trimf(barang_terjual.universe, [30,50,70])   # Mendefinisikan himpunan fuzzy Sedang untuk barang_terjual
barang_terjual['Tinggi'] = fuzz.trimf(barang_terjual.universe, [60,100,100]) # Mendefinisikan himpunan fuzzy Tinggi untuk barang_terjual

# permintaan
permintaan['Rendah'] = fuzz.trimf(permintaan.universe, [0,0,100])            # Mendefinisikan himpunan fuzzy Rendah untuk permintaan
permintaan['Sedang'] = fuzz.trimf(permintaan.universe, [50,150,250])         # Mendefinisikan himpunan fuzzy Sedang untuk permintaan
permintaan['Tinggi'] = fuzz.trimf(permintaan.universe, [200,300,300])        # Mendefinisikan himpunan fuzzy Tinggi untuk permintaan

# harga per item
harga['Murah'] = fuzz.trimf(harga.universe, [0,0,40000])                     # Mendefinisikan himpunan fuzzy Murah untuk harga
harga['Sedang'] = fuzz.trimf(harga.universe, [30000,50000,80000])            # Mendefinisikan himpunan fuzzy Sedang untuk harga
harga['Mahal'] = fuzz.trimf(harga.universe, [60000,100000,100000])           # Mendefinisikan himpunan fuzzy Mahal untuk harga

# profit
profit['Rendah'] = fuzz.trimf(profit.universe, [0,0,1000000])                # Mendefinisikan himpunan fuzzy Rendah untuk profit
profit['Sedang'] = fuzz.trimf(profit.universe, [1000000,2000000,2500000])    # Mendefinisikan himpunan fuzzy Sedang untuk profit
profit['Tinggi'] = fuzz.trapmf(profit.universe, [1500000,2500000,4000000,4000000]) # Mendefinisikan himpunan fuzzy Tinggi untuk profit dengan fungsi trapesium

# stok
stok_makanan['Sedang'] = fuzz.trimf(stok_makanan.universe, [100,500,900])    # Mendefinisikan himpunan fuzzy Sedang untuk output stok_makanan
stok_makanan['Banyak'] = fuzz.trimf(stok_makanan.universe, [600,1000,1000])  # Mendefinisikan himpunan fuzzy Banyak untuk output stok_makanan

# aturan fuzzy
aturan1 = ctrl.Rule(barang_terjual['Tinggi'] & permintaan['Tinggi'] & harga['Murah'] & profit['Tinggi'], stok_makanan['Banyak'])  # Jika barang terjual tinggi, permintaan tinggi, harga murah, dan profit tinggi maka stok makanan banyak
aturan2 = ctrl.Rule(barang_terjual['Tinggi'] & permintaan['Tinggi'] & harga['Murah'] & profit['Sedang'], stok_makanan['Sedang'])  # Jika barang terjual tinggi, permintaan tinggi, harga murah, dan profit sedang maka stok makanan sedang
aturan3 = ctrl.Rule(barang_terjual['Tinggi'] & permintaan['Sedang'] & harga['Murah'] & profit['Sedang'], stok_makanan['Sedang'])  # Jika barang terjual tinggi, permintaan sedang, harga murah, dan profit sedang maka stok makanan sedang
aturan4 = ctrl.Rule(barang_terjual['Sedang'] & permintaan['Tinggi'] & harga['Murah'] & profit['Sedang'], stok_makanan['Sedang'])  # Jika barang terjual sedang, permintaan tinggi, harga murah, dan profit sedang maka stok makanan sedang
aturan5 = ctrl.Rule(barang_terjual['Sedang'] & permintaan['Tinggi'] & harga['Murah'] & profit['Tinggi'], stok_makanan['Banyak'])  # Jika barang terjual sedang, permintaan tinggi, harga murah, dan profit tinggi maka stok makanan banyak
aturan6 = ctrl.Rule(barang_terjual['Rendah'] & permintaan['Rendah'] & harga['Sedang'] & profit['Sedang'], stok_makanan['Sedang'])  # Jika barang terjual rendah, permintaan rendah, harga sedang, dan profit sedang maka stok makanan sedang

engine = ctrl.ControlSystem([aturan1, aturan2, aturan3, aturan4, aturan5, aturan6])  # Menggabungkan semua aturan fuzzy ke dalam satu sistem kontrol
system = ctrl.ControlSystemSimulation(engine)                                        # Membuat simulasi dari sistem fuzzy agar bisa diproses

# input
system.input['barang_terjual'] = 80      # Memasukkan nilai barang terjual sesuai soal
system.input['permintaan'] = 255         # Memasukkan nilai permintaan sesuai soal
system.input['harga'] = 25000            # Memasukkan nilai harga sesuai soal
system.input['profit'] = 3500000         # Memasukkan nilai profit sesuai soal

system.compute()                                        # Menjalankan proses fuzzifikasi, inferensi aturan, dan defuzzifikasi
print("Stok_makanan:", system.output['stok_makanan'])  # Menampilkan hasil akhir berupa jumlah stok makanan yang direkomendasikan

stok_makanan.view(sim=system)                           # Menampilkan grafik output hasil fuzzy
input('Tekan ENTER untuk melanjutkan')                  # Menahan tampilan program agar tidak langsung tertutup

