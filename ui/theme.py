import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Plus+Jakarta+Sans:wght@400;600&display=swap');
:root{--ink:#221C3A;--violet:#6D4AFF;--pink:#FF5C9A;--mint:#00B894}
.stApp{background:#fff;color:var(--ink);font-family:'Plus Jakarta Sans',sans-serif}
[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:transparent;position:relative;z-index:1}
[data-testid="stHeader"]{background:transparent}
[data-testid="stSidebar"]{background:#FAF9FF;border-right:1px solid #ECE8FF}
h1,h2,h3{font-family:'Bricolage Grotesque',sans-serif!important;color:var(--ink)}
.stButton button,.stDownloadButton button{border-radius:999px;border:1.5px solid #DCD5FF;background:#fff;font-weight:600;transition:transform .15s,box-shadow .15s}
.stButton button:hover,.stDownloadButton button:hover{transform:translateY(-2px);box-shadow:0 8px 20px #6d4aff2e}
button[kind="primary"]{background:linear-gradient(95deg,var(--violet),#A23BE8)!important;color:#fff!important;border:0!important}
.stTextInput [data-baseweb="input"],.stTextArea [data-baseweb="textarea"]{border-radius:14px;background:#fff}
[data-testid="stExpander"] details{border-radius:16px;background:#fff}
.hero{padding:8px 0 24px}
.hero h1{font-size:clamp(2.2rem,5vw,3.6rem);line-height:1.08;margin:0;padding:0}
.hero p{font-size:1.1rem;max-width:34rem;color:#5B5573}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px;margin-bottom:24px}
.card{border-radius:22px;padding:20px;background:var(--tint);transition:transform .2s}
.card:hover{transform:translateY(-4px) rotate(-1deg)}
.card b{display:block;font:800 2rem 'Bricolage Grotesque',sans-serif}
</style>
"""

# Dot grid on a white canvas: dots near the pointer move away, grow and change colour.
JS = """
<script>
(() => {
  const app = document.querySelector('.stApp');
  if (!app || document.getElementById('fx')) return;
  const c = document.createElement('canvas'), x = c.getContext('2d');
  c.id = 'fx';
  c.style.cssText = 'position:fixed;inset:0;z-index:0;pointer-events:none';
  app.prepend(c);
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let w, h, mx = -999, my = -999, sx = -999, sy = -999;
  const draw = () => {
    x.clearRect(0, 0, w, h);
    sx += (mx - sx) * .12; sy += (my - sy) * .12;
    const glow = x.createRadialGradient(sx, sy, 0, sx, sy, 260);
    glow.addColorStop(0, 'rgba(162,59,232,.12)'); glow.addColorStop(1, 'rgba(162,59,232,0)');
    x.fillStyle = glow; x.fillRect(0, 0, w, h);
    for (let i = 16; i < w; i += 32) for (let j = 16; j < h; j += 32) {
      const dx = i - sx, dy = j - sy, d = Math.hypot(dx, dy) || 1, f = Math.max(0, 1 - d / 170);
      x.fillStyle = f ? `hsl(${255 + f * 80},90%,62%)` : '#DDD8F0';
      x.beginPath(); x.arc(i + dx / d * f * 18, j + dy / d * f * 18, 1.3 + f * 2.5, 0, 7); x.fill();
    }
    if (!still) requestAnimationFrame(draw);
  };
  const size = () => { w = c.width = innerWidth; h = c.height = innerHeight; if (still) draw(); };
  addEventListener('resize', size);
  if (!still) addEventListener('pointermove', e => { mx = e.clientX; my = e.clientY; });
  size();
  if (!still) draw();
})();
</script>
"""

def apply():
    st.html(CSS)
    st.html(JS, unsafe_allow_javascript=True)

def hero(total, done):
    cards = [("#F1EDFF", total, "videos added"), ("#E3FAF3", done, "content packs ready"),
             ("#FFEAF2", total - done, "still in progress")]
    steps = [("#FFF6D9", "🔗 Drop a link", "Paste any video you have rights to."),
             ("#EAF4FF", "✨ Let AI cook", "Blog, SEO, captions and Hindi."),
             ("#F1EDFF", "🚀 Post it", "Tweak, download and publish.")]
    st.html("<div class='hero'><h1>One video.<br>A whole week of posts. ⚡</h1>"
            "<p>Turn a YouTube link into ready-to-edit content in English and Hindi.</p></div>"
            "<div class='grid'>" + "".join(f"<div class='card' style='--tint:{t}'><b>{n}</b>{l}</div>" for t, n, l in cards) +
            "</div><h3>How it works</h3><div class='grid'>" +
            "".join(f"<div class='card' style='--tint:{t}'><h3>{h}</h3>{d}</div>" for t, h, d in steps) + "</div>")
