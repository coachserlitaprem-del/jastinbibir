import pathlib
p = pathlib.Path('server.py')
t = p.read_text()
# Tambah nama di /rate
if '"nama"' not in t and "'nama'" not in t:
    t = t.replace(
        "komen = str(data.get('komen', ''))[:200]",
        "komen = str(data.get('komen', ''))[:200]\n                nama = str(data.get('nama', 'Anonim'))[:20].strip() or 'Anonim'"
    )
    t = t.replace(
        'arr.append({"stars": stars, "komen": komen})',
        'arr.append({"stars": stars, "komen": komen, "nama": nama})'
    )
    # Urutin papan nama dari bintang gede ke kecil
    t = t.replace(
        'self.send_json({"avg": round(avg,1), "total": len(arr), "list": arr[-5:]})',
        'arr_sorted = sorted(arr, key=lambda x: x.get("stars",0), reverse=True)\n            self.send_json({"avg": round(avg,1), "total": len(arr), "list": arr_sorted[:20

