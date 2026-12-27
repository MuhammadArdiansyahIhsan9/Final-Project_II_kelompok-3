import unittest
from siakad_nilai.core import *
from siakad_nilai import rules
def sistem(ttl=60):
    db, au, bus, ca = DatabaseAkademik(), LogAudit(), EventBus(), Cache(ttl)
    pasang(db, au, bus, ca); return db, au, ca, ModulNilai(db, au, bus), Penyaji(db, ca)
K = {"tugas": 80, "uts": 80, "uas": 90}
class T(unittest.TestCase):
    def test_alur_normal(self):
        db, au, ca, m, p = sistem()
        m.input_nilai("d1", "dosen", "N1", "BD", K); m.aksi("d1", "dosen", "N1", "BD", "ajukan"); m.aksi("k1", "kaprodi", "N1", "BD", "sahkan")
        self.assertEqual(p.khs("N1")["BD"][0], "A"); self.assertEqual(len(au), 3)
    def test_nilai_terkunci(self):
        db, au, ca, m, p = sistem()
        m.input_nilai("d1", "dosen", "N1", "BD", K); m.aksi("d1", "dosen", "N1", "BD", "ajukan"); m.aksi("k1", "kaprodi", "N1", "BD", "sahkan")
        with self.assertRaises(Ditolak): m.input_nilai("d1", "dosen", "N1", "BD", {"tugas": 0, "uts": 0, "uas": 0})
    def test_peran_salah(self):
        db, au, ca, m, p = sistem()
        m.input_nilai("d1", "dosen", "N1", "BD", K); m.aksi("d1", "dosen", "N1", "BD", "ajukan")
        with self.assertRaises(Ditolak): m.aksi("d1", "dosen", "N1", "BD", "sahkan")
    def test_audit_deteksi_ubah(self):
        db, au, ca, m, p = sistem(); m.input_nilai("d1", "dosen", "N1", "BD", K)
        self.assertTrue(au.verifikasi()); au._e[0]["aktor"] = "x"; self.assertFalse(au.verifikasi())
    def test_regresi_aturan(self):
        self.assertEqual(rules.huruf_bobot(rules.nilai_akhir(K)), ("A", 4.0))
if __name__ == "__main__": unittest.main()
