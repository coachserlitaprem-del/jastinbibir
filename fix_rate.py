import pathlib
p = pathlib.Path('server.py')
t = p.read_text()

# 1. Tambah endpoint /rate sama /ratings di atas /lyrics
if "/rate" not in t:
    block = '''
        elif self.path.startswith('/rate'):
            try:
                length = int(self.headers.get('Content-Length', 0))
                body = self.rfile.read(length).decode() if length else "{}"
                data = json.loads(body)
                stars = int(data.get('stars', 0))
                komen = str(data.get('komen', ''))[:200]
                if stars < 1 or stars > 5:
                    self.send_json({"error":"Bintang 1-5 aja"})
                    return
                import os
                f = "ratings.json"
                arr = []
                if os.path.exists(f):
                    try: arr = json.load(open(f))
                    except: arr = []
                arr.append({"stars": stars, "komen": komen})
                json.dump(arr, open(f, "w"))
                avg = sum(x["stars"] for x in arr) / len(arr) if arr else 0
                self.send_json({"ok": True, "avg": round(avg,1), "total": len(arr)})
                return
            except Exception as e:
                self.send_json({"error": str(e)})
                return
        elif self.path.startswith('/ratings'):
            import os
            arr = []
            if os.path.exists("ratings.json"):
                try: arr = json.load(open("ratings.json"))
                except: arr = []
            avg = sum(x["stars"] for x in arr) / len(arr) if arr else 0
            self.send_json({"avg": round(avg,1), "total": len(arr), "list": arr[-5:]})
            return
'''
    # taro sebelum /lyrics
    if "/lyrics" in t:
        t = t.replace("elif self.path.startswith('/lyrics')", block + "\n        elif self.path.startswith('/lyrics')", 1)
    else:
        # kalau gak ada lyrics, taro sebelum else:
        t = t.replace("        else:", block + "\n        else:", 1)
    p.write_text(t)
    print("rate endpoint OK")
else:
    print("udah ada rate")
