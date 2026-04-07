import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

barang_terjual=ctrl.Antecedent(np.arange(0,101,1),'barang_terjual')
permintaan=ctrl.Antecedent(np.arange(0,301,1),'permintaan')
harga=ctrl.Antecedent(np.arange(0,100001,1),'harga')
profit=ctrl.Antecedent(np.arange(0,4000001,1),'profit')
stok_makanan=ctrl.Consequent(np.arange(0,1001,1),'stok_makanan')

#barang terjual
barang_terjual['Rendah']=fuzz.trimf(barang_terjual.universe,[0,0,40])
barang_terjual['Sedang']=fuzz.trimf(barang_terjual.universe,[30,50,70])
barang_terjual['Tinggi']=fuzz.trimf(barang_terjual.universe,[60,100,100])

#permintaan
permintaan['Rendah']=fuzz.trimf(permintaan.universe,[0,0,100])
permintaan['Sedang']=fuzz.trimf(permintaan.universe,[50,150,250])
permintaan['Tinggi']=fuzz.trimf(permintaan.universe,[200,300,300])

#harga per item
harga['Murah']=fuzz.trimf(harga.universe,[0,0,40000])
harga['Sedang']=fuzz.trimf(harga.universe,[30000,50000,80000])
harga['Mahal']=fuzz.trimf(harga.universe,[60000,100000,100000])

#profit
profit['Rendah']=fuzz.trimf(profit.universe,[0,0,1000000])
profit['Sedang']=fuzz.trimf(profit.universe,[1000000,2000000,2500000])
profit['Tinggi']=fuzz.trapmf(profit.universe,[1500000,2500000,4000000,4000000])

#stok
stok_makanan['Sedang']=fuzz.trimf(stok_makanan.universe,[100,500,900])
stok_makanan['Banyak']=fuzz.trimf(stok_makanan.universe,[600,1000,1000])

#aturan fuzzy
aturan1=ctrl.Rule(barang_terjual['Tinggi']&permintaan['Tinggi']&harga['Murah']&profit['Tinggi'],stok_makanan['Banyak'])
aturan2=ctrl.Rule(barang_terjual['Tinggi']&permintaan['Tinggi']&harga['Murah']&profit['Sedang'],stok_makanan['Sedang'])
aturan3=ctrl.Rule(barang_terjual['Tinggi']&permintaan['Sedang']&harga['Murah']&profit['Sedang'],stok_makanan['Sedang'])
aturan4=ctrl.Rule(barang_terjual['Sedang']&permintaan['Tinggi']&harga['Murah']&profit['Sedang'],stok_makanan['Sedang'])
aturan5=ctrl.Rule(barang_terjual['Sedang']&permintaan['Tinggi']&harga['Murah']&profit['Tinggi'],stok_makanan['Banyak'])
aturan6=ctrl.Rule(barang_terjual['Rendah']&permintaan['Rendah']&harga['Sedang']&profit['Sedang'],stok_makanan['Sedang'])

engine=ctrl.ControlSystem([aturan1,aturan2,aturan3,aturan4,aturan5,aturan6])
system=ctrl.ControlSystemSimulation(engine)

#input
system.input['barang_terjual']=80
system.input['permintaan']=255
system.input['harga']=25000
system.input['profit']=3500000

system.compute()
print("Stok_makanan:",system.output['stok_makanan'])

stok_makanan.view(sim=system)
input('Tekan ENTER uuntuk melanjutkan')