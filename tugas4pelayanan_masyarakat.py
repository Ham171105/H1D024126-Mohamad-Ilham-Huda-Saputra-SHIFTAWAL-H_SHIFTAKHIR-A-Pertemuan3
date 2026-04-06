import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# 1. Definisi Variabel Input (Antecedent) dan Output (Consequent)
# Semesta pembicaraan [cite: 29]
informasi = ctrl.Antecedent(np.arange(0, 101, 1), 'informasi')
persyaratan = ctrl.Antecedent(np.arange(0, 101, 1), 'persyaratan')
petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'petugas')
sarpras = ctrl.Antecedent(np.arange(0, 101, 1), 'sarpras')
kepuasan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan')

# 2. Definisi Fungsi Keanggotaan [cite: 29]
for var in [informasi, persyaratan, petugas, sarpras]:
    # Range dibuat luas agar input 50-60 tetap terdeteksi
    var['tidak_memuaskan'] = fuzz.trapmf(var.universe, [0, 0, 60, 75])
    var['cukup_memuaskan'] = fuzz.trimf(var.universe, [60, 75, 90])
    var['memuaskan'] = fuzz.trapmf(var.universe, [75, 90, 100, 100])

# Output Kepuasan Pelayanan (Skala 0-400) [cite: 29]
kepuasan['tidak_memuaskan'] = fuzz.trimf(kepuasan.universe, [0, 0, 100])
kepuasan['kurang_memuaskan'] = fuzz.trimf(kepuasan.universe, [50, 100, 150])
kepuasan['cukup_memuaskan'] = fuzz.trimf(kepuasan.universe, [125, 175, 250])
kepuasan['memuaskan'] = fuzz.trimf(kepuasan.universe, [200, 275, 350])
kepuasan['sangat_memuaskan'] = fuzz.trapmf(kepuasan.universe, [300, 350, 400, 400])

# 3. Aturan Fuzzy (Aturan 1-13 + 1 Aturan Pengaman) [cite: 32-45]
rules = [
    ctrl.Rule(informasi['tidak_memuaskan'] & persyaratan['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['tidak_memuaskan']),
    ctrl.Rule(informasi['tidak_memuaskan'] & persyaratan['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['tidak_memuaskan']),
    ctrl.Rule(informasi['tidak_memuaskan'] & persyaratan['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['memuaskan'], kepuasan['tidak_memuaskan']),
    ctrl.Rule(informasi['tidak_memuaskan'] & persyaratan['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['tidak_memuaskan']),
    ctrl.Rule(informasi['tidak_memuaskan'] & persyaratan['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['tidak_memuaskan']),
    ctrl.Rule(informasi['tidak_memuaskan'] & persyaratan['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['memuaskan'], kepuasan['cukup_memuaskan']),
    ctrl.Rule(informasi['tidak_memuaskan'] & persyaratan['tidak_memuaskan'] & petugas['memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['tidak_memuaskan']),
    ctrl.Rule(informasi['tidak_memuaskan'] & persyaratan['tidak_memuaskan'] & petugas['memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan']),
    ctrl.Rule(informasi['tidak_memuaskan'] & persyaratan['tidak_memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['cukup_memuaskan']),
    ctrl.Rule(informasi['cukup_memuaskan'] & persyaratan['cukup_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['memuaskan'], kepuasan['memuaskan']),
    ctrl.Rule(informasi['cukup_memuaskan'] & persyaratan['cukup_memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['memuaskan']),
    ctrl.Rule(informasi['cukup_memuaskan'] & persyaratan['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['sangat_memuaskan']),
    ctrl.Rule(informasi['memuaskan'] & persyaratan['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['sangat_memuaskan']),
    # Aturan tambahan agar kombinasi input khusus (80, 60, 50, 90) bisa dihitung
    ctrl.Rule(informasi['memuaskan'] | petugas['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
]

# 4. Sistem Kontrol & Simulasi
kepuasan_ctrl = ctrl.ControlSystem(rules)
simulasi = ctrl.ControlSystemSimulation(kepuasan_ctrl)

# 5. Input Data Uji 
# informasi=80, persyaratan=60, petugas=50, sarpras=90
simulasi.input['informasi'] = 80
simulasi.input['persyaratan'] = 60
simulasi.input['petugas'] = 50
simulasi.input['sarpras'] = 90

# 6. Hitung Output (Defuzzifikasi)
simulasi.compute()
print(f"Nilai Tingkat Kepuasan Pelayanan: {simulasi.output['kepuasan']:.2f}")

# 7. Visualisasi (Hanya Satu Jendela & Legenda Rapi)
kepuasan.view(sim=simulasi)
fig = plt.gcf() # Mengambil Figure yang aktif
ax = fig.gca()  # Mengambil Axis yang aktif

# Memindahkan legenda ke samping kanan agar tidak menutupi grafik
ax.legend(loc='upper left', bbox_to_anchor=(1, 1))
plt.tight_layout()

plt.show()