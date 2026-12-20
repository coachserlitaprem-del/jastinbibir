import pathlib
p = pathlib.Path('index.html')
t = p.read_text()
# Ganti getRatings local jadi fetch server
t = t.replace(
    "function getRatings(){\n  try{ return JSON.parse(localStorage.getItem('ratings') || '[]'); }catch(e){ return []; }\n}",
    "async function getRatings(){ try{ let r=await fetch('/ratings'); let d=await r.json(); return d; }catch(e){ return {list:[], total:0, avg:0}; } }"
)
# Ganti loadRating jadi async fetch
t = t.replace(
    "function loadRating(){\n  let arr = getRatings();",
    "async function loadRating(){\n  let _d = await getRatings(); let arr = _d.list || [];"
)
t = t.replace(
    "let avg = arr.length ? (arr.reduce((a,b)=>a+b.stars,0)/arr.length).toFixed(1) : 0;",
    "let avg = _d.avg || 0;"
)
# Ganti kirimRating jadi fetch POST
old_kirim = t[t.find("function kirimRating()"):t.find("loadRating();", t.find("function kirimRating()"))]
new_kirim = """function kirimRating(){
  if(!_stars){ alert('Pencet bintangnya dulu!'); return; }
  let nama = document.getElementById('namaUser').value.trim();
  if(!nama){ alert('Isi nama lu dulu!'); return; }
  let komen = document.getElementById('komen').value;
  fetch('/rate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({stars:_stars,komen:kommen,nama:nama})}).then(r=>r.json()).then(d=>{
    if(d.ok){ alert('Makasih ratingnya! ⭐ ' + _stars); document.getElementById('komen').value=''; loadRating(); }
    else{ alert('Gagal kirim: ' + (d.error||'unknown')); }
  }).catch(e=>alert('Gagal kirim: '+e.message));
}
"""
if old_kirim:
    t = t.replace(old_kirim, new_kirim)
    print("kirimRating global OK")
p.write_text(t)
print("HTML GLOBAL OK")
