import pathlib
p = pathlib.Path('server.py')
t = p.read_text()
# Cek urutan, kalau /ratings ada tapi dibawah, kita pindahin ke atas do_GET
# Cara gampang: tambahin handler paling atas di do_GET
if "CEK_RATING_AWAL" not in t:
    t = t.replace(
        "def do_GET(self):",
        """def do_GET(self):
        # CEK_RATING_AWAL - biar /ratings gak ketimpa HTML
        if self.path.startswith('/ratings'):
            import os, json
            arr = []
            if os.path.exists("ratings.json"):
                try: arr = json.load(open("ratings.json"))
                except: arr = []
            avg = sum(x.get("stars",0) for x in arr) / len(arr) if arr else 0
            arr_sorted = sorted(arr, key=lambda x: x.get("stars",0), reverse=True)
            self.send_json({"avg": round(avg,1), "total": len(arr), "list": arr_sorted[:20]})
            return
""",
        1
    )
    p.write_text(t)
    print("ratings di atas OK")
else:
    print("udah ada di atas")

# Cek juga /rate POST di atas
t = p.read_text()
if "CEK_RATE_POST" not in t:
    # Cari do_POST
    if "def do_POST" in t:
        t = t.replace(
            "def do_POST(self):",
            """def do_POST(self):
        # CEK_RATE_POST
        if self.path.startswith('/rate'):
            try:
                length = int(self.headers.get('Content-Length', 0))
                body = self.rfile.read(length).decode() if length else "{}"
                data = json.loads(body)
                stars = int(data.get('stars', 0))
                komen = str(data.get('komen', ''))[:200]
                nama = str(data.get('nama', 'Anonim'))[:20].strip() or 'Anonim'
                if stars < 1 or stars > 5:
                    self.send_json({"error":"Bintang 1-5 aja"})
                    return
                import os
                arr = []
                if os.path.exists("ratings.json"):
                    try: arr = json.load(open("ratings.json"))
                    except: arr = []
                arr.append({"stars": stars, "komen": komen, "nama": nama})
                json.dump(arr, open("ratings.json", "w"))
                avg = sum(x["stars"] for x in arr) / len(arr) if arr else 0
                self.send_json({"ok": True, "avg": round(avg,1), "total": len(arr)})
                return
            except Exception as e:
                self.send_json({"error": str(e)})
                return
""",
            1
        )
        p.write_text(t)
        print("rate POST di atas OK")
    else:
        print("do_POST gak ketemu, server.py lu beda, kirim server.py ke gue")
else:
    print("udah ada POST")
