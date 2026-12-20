import pathlib
p = pathlib.Path('index.html')
t = p.read_text()

# Ganti div stars yang lama jadi 5 tombol
old_div = '<div id="stars" style="font-size:32px;cursor:pointer;letter-spacing:4px">☆☆☆☆☆</div>'
new_div = '''<div id="stars" style="display:flex;gap:6px;margin:10px 0">
<button type="button" onclick="setStar(1)" id="s1" style="font-size:32px;background:none;border:0;padding:4px">☆</button>
<button type="button" onclick="setStar(2)" id="s2" style="font-size:32px;background:none;border:0;padding:4px">☆</button>
<button type="button" onclick="setStar(3)" id="s3" style="font-size:32px;background:none;border:0;padding:4px">☆</button>
<button type="button" onclick="setStar(4)" id="s4" style="font-size:32px;background:none;border:0;padding:4px">☆</button>
<button type="button" onclick="setStar(5)" id="s5" style="font-size:32px;background:none;border:0;padding:4px">☆</button>
<span id="starLabel" style="font-size:14px;align-self:center;color:#666"></span>
</div>'''
if old_div in t:
    t = t.replace(old_div, new_div)
    print("div bintang diganti")
else:
    print("div lama gak ketemu, cek manual")

# Hapus listener lama yang bikin mentok 3
import re
t = re.sub(r"let _starEl.*?loadRating\(\);", "loadRating();", t, flags=re.DOTALL)
# Kalau masih ada sisa _starEl, hapus
t = t.replace("let _starEl=document.getElementById('stars');", "")
# Tambah fungsi setStar yang baru + perbaiki kirimRating biar ada alert error
if "function setStar" not in t:
    t = t.replace(
        "async function loadRating()",
        """function setStar(n){_stars=n;for(let i=1;i<=5;i++){document.getElementById('s'+i).innerText=i<=n?'★':'☆'}document.getElementById('starLabel').innerText=n+'/5';}
async function loadRating()"""
    )
    print("setStar ditambah")

# Perbaiki kirimRating biar ketauan errornya apa
t = t.replace(
    "let r=await fetch('/rate'",
    "console.log('kirim', _stars); let r=await fetch('/rate'"
)
# Tambah debug kalau gagal
if "Gagal kirim:" not in t:
    t = t.replace(
        "}else{alert(d.error||'Gagal')}",
        "}else{alert('Gagal kirim: '+(d.error||'unknown'))}"
    )

p.write_text(t)
print("FIX BINTANG SELESAI")
