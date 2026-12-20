import json, os, subprocess, urllib.request, urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

class H(BaseHTTPRequestHandler):
    def send_json(self, obj):
        data = json.dumps(obj).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_GET(self):
        # === RATING GLOBAL - GET ===
        if self.path.startswith('/ratings'):
            arr = []
            if os.path.exists("ratings.json"):
                try: arr = json.load(open("ratings.json"))
                except: arr = []
            avg = sum(x.get("stars",0) for x in arr) / len(arr) if arr else 0
            arr_sorted = sorted(arr, key=lambda x: x.get("stars",0), reverse=True)
            self.send_json({"avg": round(avg,1), "total": len(arr), "list": arr_sorted[:20]})
            return

        # === SEARCH iTunes ===
        if self.path.startswith('/search'):
            q = parse_qs(urlparse(self.path).query).get('q',[''])[0]
            url = "https://itunes.apple.com/search?term=" + urllib.parse.quote(q) + "&media=music&limit=20"
            try:
                with urllib.request.urlopen(url, timeout=10) as r:
                    d = json.loads(r.read().decode())
                self.send_json({"results": d.get("results", [])})
            except Exception as e:
                self.send_json({"results": [], "error": str(e)})
            return

        # === LIRIK ===
        if self.path.startswith('/lyrics'):
            qs = parse_qs(urlparse(self.path).query)
            artist = qs.get('artist',[''])[0]
            track = qs.get('track',[''])[0]
            url = "https://lrclib.net/api/get?artist_name=" + urllib.parse.quote(artist) + "&track_name=" + urllib.parse.quote(track)
            try:
                req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=10) as r:
                    d = json.loads(r.read().decode())
                self.send_json(d)
            except Exception as e:
                self.send_json({"plainLyrics": "", "error": str(e)})
            return

        # === FULL via yt-dlp ===
        if self.path.startswith('/full'):
            q = parse_qs(urlparse(self.path).query).get('q',[''])[0]
            print(f"FULL: {q}", flush=True)
            try:
                cmd = ["yt-dlp", "--no-playlist", "-g", "-f", "bestaudio/best", "--no-warnings", f"ytsearch1:{q} audio"]
                out = subprocess.run(cmd, capture_output=True, text=True, timeout=25)
                url = out.stdout.strip().splitlines()[0] if out.stdout.strip() else ""
                if not url:
                    self.send_json({"error":"Gagal cari full, coba lagi"})
                    return
                self.send_response(302)
                self.send_header('Location', url)
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                return
            except Exception as e:
                self.send_json({"error": str(e)})
                return

        # === FILE BIASA (index.html dll) ===
        path = self.path.split('?')[0]
        if path == '/': path = '/index.html'
        fpath = '.' + path
        if os.path.exists(fpath) and os.path.isfile(fpath):
            with open(fpath, 'rb') as f: data = f.read()
            self.send_response(200)
            if fpath.endswith('.html'): self.send_header('Content-Type','text/html')
            elif fpath.endswith('.js'): self.send_header('Content-Type','application/javascript')
            elif fpath.endswith('.css'): self.send_header('Content-Type','text/css')
            elif fpath.endswith('.json'): self.send_header('Content-Type','application/json')
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'Not found')

    def do_POST(self):
        # === RATING GLOBAL - POST ===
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
                arr = []
                if os.path.exists("ratings.json"):
                    try: arr = json.load(open("ratings.json"))
                    except: arr = []
                arr.append({"stars": stars, "komen": komen, "nama": nama})
                json.dump(arr, open("ratings.json","w"))
                avg = sum(x["stars"] for x in arr) / len(arr) if arr else 0
                self.send_json({"ok": True, "avg": round(avg,1), "total": len(arr)})
                return
            except Exception as e:
                self.send_json({"error": str(e)})
                return
        self.send_response(404)
        self.end_headers()

    def log_message(self, *a): pass

print("Jalan di http://localhost:8000 - RATING GLOBAL AKTIF")
import os
port = int(os.environ.get('PORT', 8000))
print(f'Jalan di port {port}')
ThreadingHTTPServer(('0.0.0.0', port), H).serve_forever()
