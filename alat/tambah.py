"""Tambahkan satu update ke data/semua.json. Pakai: python3 alat/tambah.py update.json"""
import json, sys, pathlib
from datetime import datetime
MEDIA = {"cnn", "detik", "kompas", "katadata"}
SIMPAN = 42  # 14 hari x 3 update
tujuan = pathlib.Path(__file__).resolve().parent.parent / "data" / "semua.json"
baru = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
baru = baru.get("data", baru)  # hasil db_get as_file membungkus dokumen di "data"
waktu = lambda d: datetime.fromisoformat(d["diperbarui"])
assert waktu(baru).tzinfo, "diperbarui harus punya zona waktu"
assert baru["tanggal"] and baru["isu"], "tanggal dan isu wajib ada"
for i in baru["isu"]:
    assert all(i.get(k) for k in ("id", "judul", "kategori", "ringkas", "artikel")), i.get("id")
    for a in i["artikel"]:
        assert a["media"] in MEDIA and a["judul"], a
        assert a.get("url") is None or a["url"].startswith("https://"), a
        if a.get("waktu"):
            datetime.fromisoformat(a["waktu"])
lama = json.loads(tujuan.read_text(encoding="utf-8"))
semua = [baru] + [d for d in lama if d["diperbarui"] != baru["diperbarui"]]
semua = sorted(semua, key=waktu, reverse=True)[:SIMPAN]
tujuan.write_text(json.dumps(semua, ensure_ascii=False), encoding="utf-8")
print("tersimpan:", len(semua), "update; terbaru", semua[0]["diperbarui"])
