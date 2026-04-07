import numpy as np
import matplotlib.pyplot as plt
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# 1. Definisi Antecedent (Input) dan Consequent (Output)
kejelasan_informasi = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_informasi')
kejelasan_persyaratan = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_persyaratan')
kemampuan_petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'kemampuan_petugas')
ketersediaan_sarpas = ctrl.Antecedent(np.arange(0, 101, 1), 'ketersediaan_sarpas')
kepuasan_pelayanan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan_pelayanan')

# 2. Membership Function
# Kejelasan Informasi
kejelasan_informasi['TidakMemuaskan'] = fuzz.trapmf(kejelasan_informasi.universe, [0, 0, 60, 75])
kejelasan_informasi['CukupMemuaskan'] = fuzz.trimf(kejelasan_informasi.universe, [60, 75, 90])
kejelasan_informasi['Memuaskan'] = fuzz.trapmf(kejelasan_informasi.universe, [75, 90, 100, 100])

# Kejelasan Persyaratan
kejelasan_persyaratan['TidakMemuaskan'] = fuzz.trapmf(kejelasan_persyaratan.universe, [0, 0, 60, 75])
kejelasan_persyaratan['CukupMemuaskan'] = fuzz.trimf(kejelasan_persyaratan.universe, [60, 75, 90])
kejelasan_persyaratan['Memuaskan'] = fuzz.trapmf(kejelasan_persyaratan.universe, [75, 90, 100, 100])

# Kemampuan Petugas
kemampuan_petugas['TidakMemuaskan'] = fuzz.trapmf(kemampuan_petugas.universe, [0, 0, 60, 75])
kemampuan_petugas['CukupMemuaskan'] = fuzz.trimf(kemampuan_petugas.universe, [60, 75, 90])
kemampuan_petugas['Memuaskan'] = fuzz.trapmf(kemampuan_petugas.universe, [75, 90, 100, 100])

# Ketersediaan Sarpas
ketersediaan_sarpas['TidakMemuaskan'] = fuzz.trapmf(ketersediaan_sarpas.universe, [0, 0, 60, 75])
ketersediaan_sarpas['CukupMemuaskan'] = fuzz.trimf(ketersediaan_sarpas.universe, [60, 75, 90])
ketersediaan_sarpas['Memuaskan'] = fuzz.trapmf(ketersediaan_sarpas.universe, [75, 90, 100, 100])

# Kepuasan Pelayanan
kepuasan_pelayanan['TidakMemuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [0, 0, 50, 75])
kepuasan_pelayanan['KurangMemuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [50, 75, 100, 150])
kepuasan_pelayanan['CukupMemuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [100, 150, 250, 275])
kepuasan_pelayanan['Memuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [250, 275, 325, 350])
kepuasan_pelayanan['SangatMemuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [325, 350, 400, 400])

# 3. Aturan Fuzzy
aturan1 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['KurangMemuaskan'])
aturan2 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan3 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan4 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan5 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan6 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan7 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan8 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan9 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan10 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan11 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan12 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan13 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan14 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan15 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan16 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan17 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan18 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan19 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan20 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan21 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan22 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan23 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan24 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan25 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan26 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan27 = ctrl.Rule(kejelasan_informasi['TidakMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan28 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan29 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan30 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan31 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan32 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan33 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan34 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan35 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan36 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan37 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan38 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan39 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan40 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan41 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan42 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan43 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan44 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan45 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan46 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan47 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan48 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan49 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan50 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan51 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan52 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan53 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan54 = ctrl.Rule(kejelasan_informasi['CukupMemuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan55 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan56 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan57 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan58 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan59 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan60 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan61 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan62 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan63 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['TidakMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan64 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['CukupMemuaskan'])
aturan65 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan66 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan67 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan68 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan69 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan70 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan71 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan72 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['CukupMemuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan73 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan74 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan75 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['TidakMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan76 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['Memuaskan'])
aturan77 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan78 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['CukupMemuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan79 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['TidakMemuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan80 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['CukupMemuaskan'], kepuasan_pelayanan['SangatMemuaskan'])
aturan81 = ctrl.Rule(kejelasan_informasi['Memuaskan'] & kejelasan_persyaratan['Memuaskan'] & kemampuan_petugas['Memuaskan'] & ketersediaan_sarpas['Memuaskan'], kepuasan_pelayanan['SangatMemuaskan'])

# 4. Sistem Kontrol dan Simulasi
sistem_kepuasan = ctrl.ControlSystem([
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

simulasi_kepuasan = ctrl.ControlSystemSimulation(sistem_kepuasan)

# 5. Input sesuai soal
simulasi_kepuasan.input['kejelasan_informasi'] = 80
simulasi_kepuasan.input['kejelasan_persyaratan'] = 60
simulasi_kepuasan.input['kemampuan_petugas'] = 50
simulasi_kepuasan.input['ketersediaan_sarpas'] = 90

# 6. Proses Perhitungan
simulasi_kepuasan.compute()

# 7. Output Hasil
hasil_kepuasan = simulasi_kepuasan.output['kepuasan_pelayanan']

print('--- HASIL PERHITUNGAN LOGIKA FUZZY ---')
print('Kejelasan Informasi       : 80')
print('Kejelasan Persyaratan     : 60')
print('Kemampuan Petugas         : 50')
print('Ketersediaan Sarpas       : 90')
print('--------------------------------------')
print(f'Hasil Kepuasan Masyarakat : {hasil_kepuasan:.2f}')

# 8. Visualisasi
kejelasan_informasi.view()
kejelasan_persyaratan.view()
kemampuan_petugas.view()
ketersediaan_sarpas.view()
kepuasan_pelayanan.view()
kepuasan_pelayanan.view(sim=simulasi_kepuasan)

plt.show()