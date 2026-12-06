"""SNS投稿カルーセルを index.html の <!--CAR--> ... <!--/CAR--> に流し込む。
使い方: python3 tools/build_carousel.py posts.json   （posts: [{platform,account,date,text,url,image?,avatar?}]）"""
import json, sys, html, re
posts = json.load(open(sys.argv[1], encoding="utf-8"))
PF = {"x": "X", "facebook": "FACEBOOK", "instagram": "INSTAGRAM", "blog": "BLOG"}
e = html.escape
cards = []
for i, p in enumerate(posts, 1):
    img = f'<img class="pimg" src="{e(p["image"])}" alt="" loading="lazy">' if p.get("image") else ""
    cards.append(f'''<article class="post" aria-roledescription="スライド" aria-label="{i} / {len(posts)}">
      <div class="ph"><img src="{e(p.get("avatar","img/face_ken.jpg"))}" alt=""><div><b>{e(p["account"])}</b><span>{e(p["date"])}</span></div><span class="pf">{PF.get(p["platform"].lower(), p["platform"].upper())}</span></div>
      {img}<p class="tx">{e(p["text"])}</p>
      <a class="go" href="{e(p["url"])}" target="_blank" rel="noopener">元の投稿を開く →</a>
    </article>''')
block = f'''<!--CAR-->
  <div class="car" aria-roledescription="カルーセル" aria-label="KenさんのSNS投稿">
    <div class="car-track" tabindex="0">
    {"".join(cards)}
    </div>
    <div class="car-nav">
      <button type="button" class="prev" aria-label="前の投稿">←</button>
      <button type="button" class="next" aria-label="次の投稿">→</button>
      <span class="car-count">1 / {len(posts)}</span>
      <span class="car-hint">スマホは横にスワイプ</span>
    </div>
  </div>
<script>
(()=>{{const c=document.querySelector('.car'),t=c.querySelector('.car-track'),s=[...t.children],
p=c.querySelector('.prev'),n=c.querySelector('.next'),o=c.querySelector('.car-count');
const cur=()=>{{let b=0,d=1e9;s.forEach((x,i)=>{{const v=Math.abs(x.offsetLeft-t.offsetLeft-t.scrollLeft);if(v<d){{d=v;b=i}}}});return b}};
const up=()=>{{const i=cur(),end=t.scrollLeft+t.clientWidth>=t.scrollWidth-4;o.textContent=(end?s.length:i+1)+' / '+s.length;p.disabled=i===0;n.disabled=end}};
const go=k=>t.scrollTo({{left:s[Math.max(0,Math.min(s.length-1,cur()+k))].offsetLeft-t.offsetLeft}});
p.onclick=()=>go(-1);n.onclick=()=>go(1);
t.addEventListener('keydown',ev=>{{if(ev.key==='ArrowRight'){{ev.preventDefault();go(1)}}if(ev.key==='ArrowLeft'){{ev.preventDefault();go(-1)}}}});
t.addEventListener('scroll',()=>requestAnimationFrame(up),{{passive:true}});up();}})();
</script>
<!--/CAR-->'''
s = open("index.html", encoding="utf-8").read()
s, k = re.subn(r"<!--CAR-->.*?<!--/CAR-->", lambda m: block, s, flags=re.S)
assert k == 1, "marker missing"
open("index.html", "w", encoding="utf-8").write(s)
print(len(posts), "posts")
