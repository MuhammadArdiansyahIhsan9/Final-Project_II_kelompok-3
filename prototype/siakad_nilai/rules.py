"""Aturan penilaian (satu-satunya modul yang berisi bobot/skala) - dasar QA-04."""
BOBOT = {"tugas": 0.2, "uts": 0.3, "uas": 0.5}
SKALA = [(85, "A", 4.0), (70, "B", 3.0), (55, "C", 2.0), (40, "D", 1.0), (0, "E", 0.0)]

def nilai_akhir(komponen):
    return sum(BOBOT[k] * komponen[k] for k in BOBOT)

def huruf_bobot(angka):
    for batas, huruf, bobot in SKALA:
        if angka >= batas:
            return huruf, bobot
