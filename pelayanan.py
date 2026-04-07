import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Menyiapkan himpunan Fuzzy
informasi = ctrl.Antecedent(np.arange(0,101,1), 'informasi')
persyaratan = ctrl.Antecedent(np.arange(0,101,1), 'persyaratan')
petugas = ctrl.Antecedent(np.arange(0,101,1), 'petugas')
sarpras = ctrl.Antecedent(np.arange(0,101,1), 'sarpras')
kepuasan = ctrl.Consequent(np.arange(0,401,1), 'kepuasan')

# Kejelasan Informasi
informasi['TidakMemuaskan'] = fuzz.trapmf(informasi.universe, [0, 0, 60, 75])
informasi['CukupMemuaskan'] = fuzz.trimf(informasi.universe, [60, 75, 90])
informasi['Memuaskan'] = fuzz.trapmf(informasi.universe, [75, 90, 100, 100])

# Kejelasan Persyaratan
persyaratan['TidakMemuaskan'] = fuzz.trapmf(persyaratan.universe, [0, 0, 60, 75])
persyaratan['CukupMemuaskan'] = fuzz.trimf(persyaratan.universe, [60, 75, 90])
persyaratan['Memuaskan'] = fuzz.trapmf(persyaratan.universe, [75, 90, 100, 100])

# Kemampuan Petugas
petugas['TidakMemuaskan'] = fuzz.trapmf(petugas.universe, [0, 0, 60, 75])
petugas['CukupMemuaskan'] = fuzz.trimf(petugas.universe, [60, 75, 90])
petugas['Memuaskan'] = fuzz.trapmf(petugas.universe, [75, 90, 100, 100])

# Ketersediaan Sarpras
sarpras['TidakMemuaskan'] = fuzz.trapmf(sarpras.universe, [0, 0, 60, 75])
sarpras['CukupMemuaskan'] = fuzz.trimf(sarpras.universe, [60, 75, 90])
sarpras['Memuaskan'] = fuzz.trapmf(sarpras.universe, [75, 90, 100, 100])

# Kepuasan Pelayanan
kepuasan['TidakMemuaskan'] = fuzz.trapmf(kepuasan.universe, [0, 0, 50, 75])
kepuasan['KurangMemuaskan'] = fuzz.trapmf(kepuasan.universe, [50, 75, 100, 150])
kepuasan['CukupMemuaskan'] = fuzz.trapmf(kepuasan.universe, [100, 150, 250, 275])
kepuasan['Memuaskan'] = fuzz.trapmf(kepuasan.universe, [250, 275, 325, 350])
kepuasan['SangatMemuaskan'] = fuzz.trapmf(kepuasan.universe, [325, 350, 400, 400])

# Aturan fuzzy
aturan1 = ctrl.Rule(informasi['TidakMemuaskan'] & persyaratan['TidakMemuaskan'] & petugas['TidakMemuaskan'] & sarpras['TidakMemuaskan'], kepuasan['TidakMemuaskan'])
aturan2 = ctrl.Rule(informasi['TidakMemuaskan'] & persyaratan['TidakMemuaskan'] & petugas['TidakMemuaskan'] & sarpras['CukupMemuaskan'], kepuasan['TidakMemuaskan'])
aturan3 = ctrl.Rule(informasi['TidakMemuaskan'] & persyaratan['TidakMemuaskan'] & petugas['TidakMemuaskan'] & sarpras['Memuaskan'], kepuasan['TidakMemuaskan'])
aturan4 = ctrl.Rule(informasi['TidakMemuaskan'] & persyaratan['TidakMemuaskan'] & petugas['CukupMemuaskan'] & sarpras['TidakMemuaskan'], kepuasan['TidakMemuaskan'])
aturan5 = ctrl.Rule(informasi['TidakMemuaskan'] & persyaratan['TidakMemuaskan'] & petugas['CukupMemuaskan'] & sarpras['CukupMemuaskan'], kepuasan['TidakMemuaskan'])
aturan6 = ctrl.Rule(informasi['TidakMemuaskan'] & persyaratan['TidakMemuaskan'] & petugas['CukupMemuaskan'] & sarpras['Memuaskan'], kepuasan['CukupMemuaskan'])
aturan7 = ctrl.Rule(informasi['TidakMemuaskan'] & persyaratan['TidakMemuaskan'] & petugas['Memuaskan'] & sarpras['TidakMemuaskan'], kepuasan['TidakMemuaskan'])
aturan8 = ctrl.Rule(informasi['TidakMemuaskan'] & persyaratan['TidakMemuaskan'] & petugas['Memuaskan'] & sarpras['CukupMemuaskan'], kepuasan['CukupMemuaskan'])
aturan9 = ctrl.Rule(informasi['TidakMemuaskan'] & persyaratan['TidakMemuaskan'] & petugas['Memuaskan'] & sarpras['Memuaskan'], kepuasan['CukupMemuaskan'])
aturan10 = ctrl.Rule(informasi['CukupMemuaskan'] & persyaratan['CukupMemuaskan'] & petugas['CukupMemuaskan'] & sarpras['Memuaskan'], kepuasan['Memuaskan'])
aturan11 = ctrl.Rule(informasi['CukupMemuaskan'] & persyaratan['CukupMemuaskan'] & petugas['Memuaskan'] & sarpras['Memuaskan'], kepuasan['Memuaskan'])
aturan12 = ctrl.Rule(informasi['CukupMemuaskan'] & persyaratan['Memuaskan'] & petugas['Memuaskan'] & sarpras['Memuaskan'], kepuasan['SangatMemuaskan'])
aturan14 = ctrl.Rule(informasi['CukupMemuaskan'] & persyaratan['TidakMemuaskan'] & petugas['TidakMemuaskan'] & sarpras['Memuaskan'], kepuasan['CukupMemuaskan'])
aturan13 = ctrl.Rule(informasi['Memuaskan'] & persyaratan['Memuaskan'] & petugas['Memuaskan'] & sarpras['Memuaskan'], kepuasan['SangatMemuaskan'])


engine = ctrl.ControlSystem([
    aturan1, aturan2, aturan3, aturan4, aturan5, aturan6, aturan7,
    aturan8, aturan9, aturan10, aturan11, aturan12, aturan13, aturan14
])

system = ctrl.ControlSystemSimulation(engine)

# Input dari soal
system.input['informasi'] = 80
system.input['persyaratan'] = 60
system.input['petugas'] = 50
system.input['sarpras'] = 90

system.compute()

if 'kepuasan' in system.output:
    print("kepuasan:", system.output['kepuasan'])
    kepuasan.view(sim=system)
else:
    print("Tidak ada rule yang aktif, sehingga nilai kepuasan tidak dapat dihitung.")

input("Tekan ENTER untuk melanjutkan")