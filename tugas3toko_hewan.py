import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# 1. Definisi Variabel Input (Antecedent) dan Output (Consequent)
# Semesta pembicaraan berdasarkan tabel di modul 
terjual = ctrl.Antecedent(np.arange(0, 101, 1), 'terjual')
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
harga = ctrl.Antecedent(np.arange(0, 100001, 1), 'harga')
profit = ctrl.Antecedent(np.arange(0, 4000001, 1), 'profit')
stok = ctrl.Consequent(np.arange(0, 1001, 1), 'stok')

# 2. Definisi Fungsi Keanggotaan (Membership Function) 
terjual['rendah'] = fuzz.trapmf(terjual.universe, [0, 0, 20, 40])
terjual['sedang'] = fuzz.trimf(terjual.universe, [30, 50, 70])
terjual['tinggi'] = fuzz.trapmf(terjual.universe, [60, 80, 100, 100])

permintaan['rendah'] = fuzz.trapmf(permintaan.universe, [0, 0, 50, 100])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['tinggi'] = fuzz.trapmf(permintaan.universe, [200, 250, 300, 300])

harga['murah'] = fuzz.trapmf(harga.universe, [0, 0, 20000, 40000])
harga['sedang'] = fuzz.trimf(harga.universe, [30000, 50000, 70000])
harga['mahal'] = fuzz.trapmf(harga.universe, [60000, 80000, 100000, 100000])

profit['rendah'] = fuzz.trapmf(profit.universe, [0, 0, 1000000, 2000000])
profit['sedang'] = fuzz.trimf(profit.universe, [1500000, 2500000, 3500000])
profit['tinggi'] = fuzz.trapmf(profit.universe, [3000000, 3500000, 4000000, 4000000])

stok['sedang'] = fuzz.trimf(stok.universe, [0, 500, 1000])
stok['banyak'] = fuzz.trapmf(stok.universe, [600, 900, 1000, 1000])

# 3. Aturan Fuzzy (Rules) [cite: 16, 17, 18, 19, 20, 21]
rule1 = ctrl.Rule(terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule2 = ctrl.Rule(terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule3 = ctrl.Rule(terjual['tinggi'] & permintaan['sedang'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule4 = ctrl.Rule(terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule5 = ctrl.Rule(terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule6 = ctrl.Rule(terjual['rendah'] & permintaan['rendah'] & harga['sedang'] & profit['sedang'], stok['sedang'])

# 4. Sistem Kontrol & Simulasi
stok_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
stok_sim = ctrl.ControlSystemSimulation(stok_ctrl)

# 5. Input Nilai Sesuai Kasus 
# Barang Terjual = 80, Permintaan = 255, Harga = 25.000, Profit = 3.500.000
stok_sim.input['terjual'] = 80
stok_sim.input['permintaan'] = 255
stok_sim.input['harga'] = 25000
stok_sim.input['profit'] = 3500000

# 6. Perhitungan (Defuzzifikasi)
stok_sim.compute()

# Output Hasil
print(f"Hasil Perhitungan Stok Makanan: {stok_sim.output['stok']:.2f} unit")

# 7. Visualisasi
stok.view(sim=stok_sim)

plt.show()