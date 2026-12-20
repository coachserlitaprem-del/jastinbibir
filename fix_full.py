import pathlib
p = pathlib.Path('server.py')
t = p.read_text()

# Cari blok /full lama, ganti total
old_start = t.find("elif self.path.startswith('/full')")
old_end = t.find("elif self.path.startswith('/lyrics')")
if old_start == -1:
    print("Gak ketemu /full, kirim server.py lu ke gue")
else:
    new_block = '''elif self.path.startswith('/full'):
        q = parse_qs(urlparse(self.path).query).get('q',[''])[0]
        print(f"FULL REQUEST: {q}", flush=True)
        try:
            # Cari 1 video paling atas aja, format m4a paling enteng
            cmd = ["yt-dlp", "--no-playlist", "-g", "-f", "bestaudio[ext=m4a]/bestaudio/best", "--no-warnings", f"ytsearch1:{q} audio"]
            out = subprocess.run(cmd, capture_output=True, text=True, timeout=25)
            url = out.stdout.strip().splitlines()[0] if out.stdout.strip() else ""
            if not url:
                print(f"FULL GAGAL: {out.stderr[:500]}", flush=True)
                self.send_json({"error":"Gagal cari full, coba lagu lain / pencet lagi", "detail": out.stderr[:300]})
                return
            print(f"FULL OK: {url[:80]}", flush=True)
            # Redirect langsung ke audio YouTube, biar gak download dulu
            self.send_response(302)
            self.send_header('Location', url)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            return
        except subprocess.TimeoutExpired:
            print("FULL TIMEOUT 25 detik", flush=True)
            self.send_json({"error":"Timeout - YouTube lemot, pencet Full lagi"})
            return
        except Exception as e:
            print(f"FULL ERROR: {e}", flush=True)
            self.send_json({"error": str(e)})
            return
'''
    if old_end == -1:
        old_end = t.find("else:", old_start)
    t = t[:old_start] + new_block + t[old_end:]
    p.write_text(t)
    print("fix_full OK")
