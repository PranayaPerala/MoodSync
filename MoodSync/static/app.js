
const list=document.getElementById('trackList'), search=document.getElementById('search'), language=document.getElementById('language'), count=document.getElementById('resultCount');
let mood='', filtered=[], current=0;
function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
function render(){
 const q=search.value.toLowerCase(), lang=language.value.toLowerCase();
 filtered=window.MOODSYNC_SONGS.filter(s=>(!mood||s.moods.includes(mood))&&(lang==='all'||s.language.toLowerCase()===lang)&&(!q||[s.title,s.artist,s.movie,s.language].join(' ').toLowerCase().includes(q)));
 count.textContent=`${filtered.length} tracks`;
 list.innerHTML=filtered.map((s,i)=>`<article class="track"><span class="track-num">${String(i+1).padStart(2,'0')}</span><div class="track-main"><div class="cover">${['♫','♪','♬','✦'][i%4]}</div><div style="min-width:0"><div class="track-title">${esc(s.title)}</div><div class="track-sub">${esc(s.artist)} · ${esc(s.movie)}</div></div></div><span class="track-language">${esc(s.language)}</span><div class="track-moods">${s.moods.slice(0,2).map(m=>`<span class="tag">${esc(m)}</span>`).join('')}</div><div class="track-actions"><a class="listen" target="_blank" rel="noopener" href="${s.listen_url}" onclick="chooseTrack(${s.id})">Listen ↗</a><a target="_blank" rel="noopener" href="${s.lyrics_url}">Lyrics ↗</a></div></article>`).join('');
 if(!filtered.length)list.innerHTML='<div style="padding:35px;text-align:center;color:#9299aa">No tracks found. Try another mood or language.</div>';
}
window.chooseTrack=id=>{const s=window.MOODSYNC_SONGS.find(x=>x.id===id);if(!s)return;current=filtered.findIndex(x=>x.id===id);document.getElementById('nowTitle').textContent=s.title;document.getElementById('nowArtist').textContent=`${s.artist} · ${s.language}`;document.getElementById('playerHint').textContent='Opened a licensed-source search in a new tab';};
document.querySelectorAll('.mood').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('.mood').forEach(x=>x.classList.remove('active'));b.classList.add('active');mood=b.dataset.mood;render();}));
search.addEventListener('input',render);language.addEventListener('change',render);
document.getElementById('play').addEventListener('click',()=>{if(filtered.length){const s=filtered[Math.max(0,current)];if(s)window.open(s.listen_url,'_blank','noopener');}});
document.getElementById('next').addEventListener('click',()=>{if(filtered.length){current=(current+1)%filtered.length;const s=filtered[current];chooseTrack(s.id);window.open(s.listen_url,'_blank','noopener');}});
document.getElementById('prev').addEventListener('click',()=>{if(filtered.length){current=(current-1+filtered.length)%filtered.length;const s=filtered[current];chooseTrack(s.id);window.open(s.listen_url,'_blank','noopener');}});
document.getElementById('volume').addEventListener('input',e=>{document.getElementById('playerHint').textContent='Volume control is ready for an integrated streaming provider';});
render();
