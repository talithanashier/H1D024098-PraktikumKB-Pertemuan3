import numpy as np                          # Mengimpor numpy
import skfuzzy as fuzz                      # Mengimpor library fuzzy
from skfuzzy import control as ctrl         # Mengimpor modul kontrol fuzzy

# 1. Definisi Antecedent (Input) dan Consequent (Output)
kejelasan_informasi = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_informasi')       # Membuat variabel input informasi rentang 0-100
kejelasan_persyaratan = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_persyaratan')   # Membuat variabel input persyaratan rentang 0-100
kemampuan_petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'kemampuan_petugas')           # Membuat variabel input petugas rentang 0-100
ketersediaan_sarpas = ctrl.Antecedent(np.arange(0, 101, 1), 'ketersediaan_sarpas')       # Membuat variabel input sarpas rentang 0-100
kepuasan_pelayanan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan_pelayanan')         # Membuat variabel output kepuasan rentang 0-400

# 2. Membership Function
# Kejelasan Informasi
kejelasan_informasi['TidakMemuaskan'] = fuzz.trapmf(kejelasan_informasi.universe, [0, 0, 60, 75])    # Himpunan tidak memuaskan
kejelasan_informasi['CukupMemuaskan'] = fuzz.trimf(kejelasan_informasi.universe, [60, 75, 90])       # Himpunan cukup memuaskan
kejelasan_informasi['Memuaskan'] = fuzz.trapmf(kejelasan_informasi.universe, [75, 90, 100, 100])     # Himpunan memuaskan

# Kejelasan Persyaratan
kejelasan_persyaratan['TidakMemuaskan'] = fuzz.trapmf(kejelasan_persyaratan.universe, [0, 0, 60, 75]) # Himpunan tidak memuaskan
kejelasan_persyaratan['CukupMemuaskan'] = fuzz.trimf(kejelasan_persyaratan.universe, [60, 75, 90])    # Himpunan cukup memuaskan
kejelasan_persyaratan['Memuaskan'] = fuzz.trapmf(kejelasan_persyaratan.universe, [75, 90, 100, 100])  # Himpunan memuaskan

# Kemampuan Petugas
kemampuan_petugas['TidakMemuaskan'] = fuzz.trapmf(kemampuan_petugas.universe, [0, 0, 60, 75])         # Himpunan tidak memuaskan
kemampuan_petugas['CukupMemuaskan'] = fuzz.trimf(kemampuan_petugas.universe, [60, 75, 90])            # Himpunan cukup memuaskan
kemampuan_petugas['Memuaskan'] = fuzz.trapmf(kemampuan_petugas.universe, [75, 90, 100, 100])          # Himpunan memuaskan

# Ketersediaan Sarpas
ketersediaan_sarpas['TidakMemuaskan'] = fuzz.trapmf(ketersediaan_sarpas.universe, [0, 0, 60, 75])     # Himpunan tidak memuaskan
ketersediaan_sarpas['CukupMemuaskan'] = fuzz.trimf(ketersediaan_sarpas.universe, [60, 75, 90])        # Himpunan cukup memuaskan
ketersediaan_sarpas['Memuaskan'] = fuzz.trapmf(ketersediaan_sarpas.universe, [75, 90, 100, 100])      # Himpunan memuaskan

# Kepuasan Pelayanan
kepuasan_pelayanan['TidakMemuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [0, 0, 50, 75])       # Output tidak memuaskan
kepuasan_pelayanan['KurangMemuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [50, 75, 100, 150])  # Output kurang memuaskan
kepuasan_pelayanan['CukupMemuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [100, 150, 250, 275]) # Output cukup memuaskan
kepuasan_pelayanan['Memuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [250, 275, 325, 350])      # Output memuaskan
kepuasan_pelayanan['SangatMemuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [325, 350, 400, 400]) # Output sangat memuaskan

# 3. Aturan Fuzzy
aturan1 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['KurangMemuaskan']) # Rule 1
aturan2 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 2
aturan3 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 3
aturan4 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 4
aturan5 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 5
aturan6 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 6
aturan7 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 7
aturan8 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 8
aturan9 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 9
aturan10 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 10
aturan11 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 11
aturan12 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 12
aturan13 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 13
aturan14 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 14
aturan15 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 15
aturan16 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 16
aturan17 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 17
aturan18 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 18
aturan19 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 19
aturan20 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 20
aturan21 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 21
aturan22 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 22
aturan23 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 23
aturan24 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 24
aturan25 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 25
aturan26 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 26
aturan27 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 27
aturan28 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 28
aturan29 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 29
aturan30 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 30
aturan31 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 31
aturan32 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 32
aturan33 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 33
aturan34 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 34
aturan35 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 35
aturan36 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 36
aturan37 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 37
aturan38 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 38
aturan39 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 39
aturan40 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 40
aturan41 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 41
aturan42 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 42
aturan43 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 43
aturan44 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 44
aturan45 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 45
aturan46 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 46
aturan47 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 47
aturan48 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 48
aturan49 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 49
aturan50 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 50
aturan51 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 51
aturan52 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 52
aturan53 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 53
aturan54 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 54
aturan55 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 55
aturan56 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 56
aturan57 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 57
aturan58 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 58
aturan59 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 59
aturan60 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 60
aturan61 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 61
aturan62 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 62
aturan63 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 63
aturan64 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan']) # Rule 64
aturan65 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 65
aturan66 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 66
aturan67 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 67
aturan68 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 68
aturan69 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 69
aturan70 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 70
aturan71 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 71
aturan72 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 72
aturan73 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 73
aturan74 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 74
aturan75 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 75
aturan76 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan']) # Rule 76
aturan77 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 77
aturan78 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 78
aturan79 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 79
aturan80 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 80
aturan81 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan']) # Rule 81

# 4. Sistem Kontrol dan Simulasi
sistem_kepuasan = ctrl.ControlSystem([                                                                   # Menggabungkan semua rule
    aturan1, aturan2, aturan3, aturan4, aturan5, aturan6, aturan7, aturan8, aturan9,
    aturan10, aturan11, aturan12, aturan13, aturan14, aturan15, aturan16, aturan17, aturan18,
    aturan19, aturan20, aturan21, aturan22, aturan23, aturan24, aturan25, aturan26, aturan27,
    aturan28, aturan29, aturan30, aturan31, aturan32, aturan33, aturan34, aturan35, aturan36,
    aturan37, aturan38, aturan39, aturan40, aturan41, aturan42, aturan43, aturan44, aturan45,
    aturan46, aturan47, aturan48, aturan49, aturan50, aturan51, aturan52, aturan53, aturan54,
    aturan55, aturan56, aturan57, aturan58, aturan59, aturan60, aturan61, aturan62, aturan63,
    aturan64, aturan65, aturan66, aturan67, aturan68, aturan69, aturan70, aturan71, aturan72,
    aturan73, aturan74, aturan75, aturan76, aturan77, aturan78, aturan79, aturan80, aturan81
])

simulasi_kepuasan = ctrl.ControlSystemSimulation(sistem_kepuasan)                                        # Membuat simulasi

# 5. Input sesuai soal
simulasi_kepuasan.input['kejelasan_informasi'] = 80                                                      # Input informasi
simulasi_kepuasan.input['kejelasan_persyaratan'] = 60                                                    # Input persyaratan
simulasi_kepuasan.input['kemampuan_petugas'] = 50                                                        # Input petugas
simulasi_kepuasan.input['ketersediaan_sarpas'] = 90                                                      # Input sarpas

# 6. Proses Perhitungan
simulasi_kepuasan.compute()                                                                              # Menjalankan perhitungan

# 7. Output Hasil
hasil_kepuasan = simulasi_kepuasan.output['kepuasan_pelayanan']                                          # Mengambil hasil output

print('--- HASIL PERHITUNGAN LOGIKA FUZZY ---')                                                           # Judul hasil
print('Kejelasan Informasi       : 80')                                                                   # Tampil input informasi
print('Kejelasan Persyaratan     : 60')                                                                   # Tampil input persyaratan
print('Kemampuan Petugas         : 50')                                                                   # Tampil input petugas
print('Ketersediaan Sarpas       : 90')                                                                   # Tampil input sarpas
print('--------------------------------------')                                                           # Garis pemisah
print(f'Hasil Kepuasan Masyarakat : {hasil_kepuasan:.2f}')                                                # Tampil hasil akhir

# 8. Visualisasi
kejelasan_informasi.view()                                                                                # Grafik informasi
kejelasan_persyaratan.view()                                                                              # Grafik persyaratan
kemampuan_petugas.view()                                                                                  # Grafik petugas
ketersediaan_sarpas.view()                                                                                # Grafik sarpas
kepuasan_pelayanan.view()                                                                                 # Grafik output
kepuasan_pelayanan.view(sim=simulasi_kepuasan)                                                           # Grafik hasil simulasi
input('Tekan ENTER untuk melanjutkan') 
