import pathlib
p = pathlib.Path('index.html')
t = p.read_text()
if 'Kasih Rating' not in t:
    html = '''
<div class="sec" style="background:#f5f5f5;padding:14px;border-radius:14px">
<h3>⭐ Kasih Rating Buat Web Ini</h3>
<p id="rateInfo" style="font-size:13px;color:#666">Loading rating...</p>
<div id="stars" style="font-size:32px;cursor:pointer;letter-spacing:4px">☆☆☆☆☆</div>
<input id="komen" placeholder="Komen lu (opsional)..." style="margin-top:8px">
<button onclick="kirimRating()" style="width:100%">Kirim Rating ⭐</button>
<div id="komenList" style="margin-top:10px;font-size:13px"></div>
</div>
<script>
let _stars=0;
let _starEl=document.getElementById('stars');
_starEl.addEventListener('click',e=>{
  let x=e.offsetX; let w=_starEl.offsetWidth; _stars=Math.max(1,Math.min(5,Math.ceil(x/w*5)));
  _starEl.innerText='★'.repeat(_stars)+'☆'.repeat(5-_stars);
});
async function loadRating(){try{let r=await fetch('/ratings');let d=await r.json();document.getElementById('rateInfo').innerText=d.total?`Rata-rata: ⭐ ${d.avg} / 5 dari ${d.total} orang`:'Belum ada yang rating, jadi yang pertama!';document.getElementById('komenList').innerHTML=(d.list||[]).reverse().map(c=>`<div style="background:#fff;padding:8px;border-radius:8px;margin-bottom:6px">⭐ ${c.stars} - ${c.komen||'(tanpa komen)'}</div>`).join('')}catch(e){document.getElementById('rateInfo').innerText='Gagal load rating'}}
async function kirimRating(){if(!_stars){alert('Pencet bintangnya dulu!');return}let komen=document.getElementById('komen').value;let r=await fetch('/rate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({stars:_stars,komen})});let d=await r.json();if(d.ok){alert('Makasih ratingnya! ⭐ '+_stars);document.getElementById('komen').value='';loadRating()}else{alert(d.error||'Gagal')}}
loadRating();
</script>
'''
    # taro sebelum </body>
    t = t.replace('</body>', html + '\n</body>')
    p.write_text(t)
    print("rating UI OK")
else:
    print("udah ada rating UI")
