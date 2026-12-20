import pathlib
p = pathlib.Path('index.html')
t = p.read_text()
# Ganti isi awal tombol dari ☆ jadi 🤍
t = t.replace('>☆</button>', '>🤍</button>')
# Ganti fungsi setStar biar pake emoji
t = t.replace(
    "if(b) b.innerText = i<=n ? '★' : '☆';",
    "if(b) b.innerText = i<=n ? '⭐' : '🤍';"
)
# Kalau versi lama beda, ganti juga yang ini
t = t.replace(
    "b.innerText = i<=n?'★':'☆'",
    "b.innerText = i<=n?'⭐':'🤍'"
)
t = t.replace(
    "b.innerText=i<=n?'★':'☆'",
    "b.innerText=i<=n?'⭐':'🤍'"
)
p.write_text(t)
print("bintang emoji OK")
