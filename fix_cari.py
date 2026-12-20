import pathlib
p = pathlib.Path('index.html')
t = p.read_text()

# 1. Biar Enter gak nge-refresh halaman
if 'onkeydown' not in t:
    t = t.replace(
        '<input id="q"',
        '<input id="q" onkeydown="if(event.key===\'Enter\'){event.preventDefault();cari()}"'
    )
    print("enter fix OK")

# 2. Biar tombol Cari gak nge-submit form
t = t.replace(
    '<button onclick="cari()">Cari</button>',
    '<button type="button" onclick="cari()">Cari</button>'
)

# 3. Ganti fungsi cari jadi yang anti-ngebug, ada loading + error jelas
old = "async function cari(){let q=document.getElementById('q').value||'Justin Bieber';"
new = "async function cari(){let el=document.getElementById('q');let q=(el.value||'').trim()||'Justin Bieber';el.value=q;el.blur();"
if old in t:
    t = t.replace(old, new)
    print("cari fix OK")
else:
    print("fungsi cari beda, cek manual")

p.write_text(t)
print("SELESAI")
