import streamlit as st

CSS = """
<style>
:root{--ink:#172033;--blue:#2F5BEA;--line:#E3E8F2}
.stApp{background:#fff;color:var(--ink)}
[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:transparent;position:relative;z-index:1}
[data-testid="stHeader"]{background:transparent}
[data-testid="stSidebar"]{background:#F7F9FD;border-right:1px solid var(--line)}
@media(max-width:768px){[data-testid="stSidebar"][aria-expanded="true"]{position:fixed!important;top:0;bottom:0;left:0;z-index:999991}}
.block-container{max-width:960px}
h1{font-size:clamp(1.6rem,4vw,2.2rem)!important;line-height:1.25!important}
.stButton button,.stDownloadButton button{border-radius:10px;min-height:44px}
[data-testid="stForm"],[data-testid="stMetric"],[data-testid="stChatMessage"]{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px}
[data-testid="stBottomBlockContainer"]{background:#fff}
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
    sx += (mx - sx) * .035; sy += (my - sy) * .035;
    const glow = x.createRadialGradient(sx, sy, 0, sx, sy, 260);
    glow.addColorStop(0, 'rgba(47,91,234,.05)'); glow.addColorStop(1, 'rgba(47,91,234,0)');
    x.fillStyle = glow; x.fillRect(0, 0, w, h);
    for (let i = 16; i < w; i += 32) for (let j = 16; j < h; j += 32) {
      const dx = i - sx, dy = j - sy, d = Math.hypot(dx, dy) || 1, f = Math.max(0, 1 - d / 110);
      x.fillStyle = f ? `hsl(${225},90%,62%)` : '#E1E6F2';
      x.beginPath(); x.arc(i + dx / d * f * 6, j + dy / d * f * 6, 1.3 + f * 1.2, 0, 7); x.fill();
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
