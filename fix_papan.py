import pathlib
p = pathlib.Path('index.html')
t = p.read_text()

# 1. Ganti input komen jadi ada input nama dulu
if 'id="namaUser"' not in t:
    t = t.replace(
        '<input id="komen"',
        '<input id="namaUser" placeholder="Nama lu..." style="margin-top:8px"><input id="komen"'
    )
    print("input nama OK")

# 2. Ganti judul komenList jadi papan nama
if 'Papan Nama' not in t:
    t = t.replace(
        '<div id="komenList"',
        '<h4 style="margin-top:14px">🏆 Papan Nama Yang Udah Ngerating</h4><div id="komenList"'
    )

# 3. Ganti cara nampilin list, biar ada nama + ranking
old = "document.getElementById('komenList').innerHTML=(d.list||[]).reverse().map(c=>`<div style=\"background:#fff;padding:8px;border-radius:8px;margin-bottom:6px\">⭐ ${c.stars} - ${c.komen||'(tanpa komen)'}</div>`).join('')"
new = "document.getElementById('komenList').innerHTML=(d.list||[]).map((c,i)=>`<div style=\"background:#fff;padding:10px;border-radius:10px;margin-bottom:6px;display:flex;gap:8px;align-items:center\"><b style=\"font-size:18px\">${i==0?'🥇':i==1?'🥈':i==2?'🥉':'#'+(i+1)}</b><div><b>${c.nama||'Anonim'}</b> - ${'⭐'.repeat(c.stars)}<br><small style=\"color:#666\">${c.komen||'(tanpa komen)'}</small></div></div>`).join('')||'<p style=\"color:#888\">Belum ada yang rating, jadi yang pertama!</p>'"
if old in t:
    t = t.replace(old, new)
    print("papan OK")
else:
    print("cari manual list, kirim screenshot index.html bagian komenList ke gue")

# 4. Ganti kirimRating biar kirim nama juga
if "namaUser" in t and "nama:document" not in t:
    t = t.replace(
        "body:JSON.stringify({stars:_stars,komen})",
        "body:JSON.stringify({stars:_stars,komen,nama:document.getElementById('namaUser').value||'Anonim'})"
    )
    # Validasi nama wajib
    t = t.replace(
        "if(!_stars){alert('Pencet bintangnya dulu!');return}",
        "if(!_stars){alert('Pencet bintangnya dulu!');return}if(!document.getElementById('namaUser').value.trim()){alert('Isi nama lu dulu!');return}"
    )
    print("kirim nama OK")

p.write_text(t)
