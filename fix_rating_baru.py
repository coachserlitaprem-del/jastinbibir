import pathlib, re
p = pathlib.Path('index.html')
t = p.read_text()

# Buang semua blok rating lama (dari Kasih Rating sampe </script> terakhirnya)
# Cari dari <div class="sec" yang ada Kasih Rating
start = t.find('Kasih Rating')
if start != -1:
    # mundur ke <div class="sec"
    div_start = t.rfind('<div class="sec"', 0, start)
    # cari </script> setelahnya
    end_script = t.find('</script>', start)
    if end_script != -1:
        end = end_script + len('</script>')
        t = t[:div_start] + t[end:]
        print("rating lama dibuang")
    else:
        print("script akhir gak ketemu")

# Tambah rating baru yang bersih, sebelum </body>
baru = '''
<div class="sec" style="background:#f5f5f5;padding:14px;border-radius:14px">
<h3>⭐ Kasih Rating Buat Web Ini</h3>
<p id="rateInfo" style="font-size:13px;color:#666">Loading rating...</p>
<div style="display:flex;gap:6px;margin:10px 0;align-items:center">
<button type="button" onclick="setStar(1)" id="s1" style="font-size:34px;background:#fff;border:1px solid #ddd;border-radius:10px;padding:6px 10px">☆</button>
<button type="button" onclick="setStar(2)" id="s2" style="font-size:34px;background:#fff;border:1px solid #ddd;border-radius:10px;padding:6px 10px">☆</button>
<button type="button" onclick="setStar(3)" id="s3" style="font-size:34px;background:#fff;border:1px solid #ddd;border-radius:10px;padding:6px 10px">☆</button>
<button type="button" onclick="setStar(4)" id="s4" style="font-size:34px;background:#fff;border:1px solid #ddd;border-radius:10px;padding:6px 10px">☆</button>
<button type="button" onclick="setStar(5)" id="s5" style="font-size:34px;background:#fff;border:1px solid #ddd;border-radius:10px;padding:6px 10px">☆</button>
<span id="starLabel" style="font-size:14px;color:#666"></span>
</div>
<input id="namaUser" placeholder="Nama lu..." style="margin-top:8px">
<input id="komen" placeholder="Komen lu (opsional)..." style="margin-top:8px">
<button type="button" onclick="kirimRating()" style="width:100%">Kirim Rating ⭐</button>
<h4 style="margin-top:14px">🏆 Papan Nama Yang Udah Ngerating</h4>
<div id="komenList" style="margin-top:10px;font-size:13px"></div>
</div>
<script>
var _stars = 0;
function setStar(n){
  _stars = n;
  for(var i=1;i<=5;i++){
    var b = document.getElementById('s'+i);
    if(b) b.innerText = i<=n ? '★' : '☆';
  }
  var lab = document.getElementById('starLabel');
  if(lab) lab.innerText = n + '/5 - Kepilih!';
  console.log('bintang kepilih', n);
}
async function loadRating(){
  try{
    let r = await fetch('/ratings');
    let d = await r.json();
    document.getElementById('rateInfo').innerText = d.total ? ('Rata-rata: ⭐ ' + d.avg + ' / 5 dari ' + d.total + ' orang') : 'Belum ada yang rating, jadi yang pertama!';
    let list = d.list || [];
    document.getElementById('komenList').innerHTML = list.map((c,i)=>{
      let med = i==0?'🥇':i==1?'🥈':i==2?'🥉':'#'+(i+1);
      return '<div style="background:#fff;padding:10px;border-radius:10px;margin-bottom:6px;display:flex;gap:8px;align-items:center"><b style="font-size:18px">'+med+'</b><div><b>'+(c.nama||'Anonim')+'</b> - '+('⭐'.repeat(c.stars))+'<br><small style="color:#666">'+(c.komen||'(tanpa komen)')+'</small></div></div>';
    }).join('') || '<p style="color:#888">Belum ada yang rating, jadi yang pertama!</p>';
  }catch(e){ document.getElementById('rateInfo').innerText = 'Gagal load rating: ' + e.message; }
}
async function kirimRating(){
  if(!_stars){ alert('Pencet bintangnya dulu!'); return; }
  let nama = document.getElementById('namaUser').value.trim();
  if(!nama){ alert('Isi nama lu dulu!'); return; }
  let komen = document.getElementById('komen').value;
  try{
    let r = await fetch('/rate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({stars:_stars,komen:kommen,nama:nama})});
    let d = await r.json();
    if(d.ok){ alert('Makasih ratingnya! ⭐ ' + _stars); document.getElementById('komen').value=''; loadRating(); }
    else{ alert('Gagal kirim: ' + (d.error||'unknown')); }
  }catch(e){ alert('Gagal kirim: ' + e.message); }
}
loadRating();
</script>
'''
t = t.replace('</body>', baru + '\n</body>')
p.write_text(t)
print("RATING BARU DIPASANG")
