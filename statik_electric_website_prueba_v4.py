from flask import Flask, send_from_directory
import json

app = Flask(__name__, static_folder='static_v4')

HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Statik Electric — Nevada Electricians</title>
  <meta name="description" content="Licensed Nevada electricians for residential and commercial work. EV chargers, panel upgrades, and more. Call now for a fast, friendly quote." />
  <link rel="icon" href="/static/favicon.ico">
  <style>
    :root{
      --bg:#0b1020; --card:#0f172a; --muted:#cbd5e1; --text:#e5e7eb;
      --brand:#48C6EF; --brand2:#3b82f6; --radius:18px; --gap:1rem;
      --shadow:0 10px 30px rgba(0,0,0,.25);
    }
    *{box-sizing:border-box}
    html,body{margin:0;padding:0;background:#0b1020;color:var(--text);font-family:ui-sans-serif,system-ui,Segoe UI,Roboto,Helvetica,Arial}
    a{color:var(--brand);text-decoration:none}
    img{max-width:100%;display:block}
    .container{max-width:1200px;margin:auto;padding:0 20px}

    /* Header + Logo */
    header.site-header{position:sticky;top:0;z-index:60;background:rgba(11,16,32,.92);backdrop-filter:saturate(140%) blur(8px);border-bottom:1px solid rgba(255,255,255,.06);transition:.2s}
    .header-inner{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;min-height:124px;transition:min-height .2s}
    .logo{height:92px;transition:height .2s}
    .scrolled .header-inner{min-height:88px}
    .scrolled .logo{height:68px}
    .nav-left{justify-self:start}
    nav.main-nav a{margin-right:16px;font-weight:700;color:#e2e8f0}
    nav.main-nav a:last-child{margin-right:0}
    .logo-wrap{justify-self:center;display:flex;align-items:center;gap:.5rem}
    .header-cta{justify-self:end;display:flex;gap:.6rem}
    .btn{display:inline-flex;align-items:center;gap:.5rem;padding:12px 16px;border-radius:var(--radius);font-weight:800;border:1px solid rgba(255,255,255,.16);transition:.2s;white-space:nowrap}
    .btn:hover{transform:translateY(-1px)}
    .btn-outline{background:transparent;color:#e2e8f0}
    .btn-solid{background:linear-gradient(90deg,var(--brand),var(--brand2));color:#0b1020;border-color:transparent}

    /* Hero */
    .hero{position:relative;isolation:isolate}
    .hero::before{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(72,198,239,.18),rgba(11,16,32,1)), url('/static/hero.jpg') center/cover no-repeat;opacity:.95;z-index:-1}
    .hero .container{padding:110px 20px 66px;text-align:center}
    .tag{display:inline-block;padding:6px 10px;border-radius:999px;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.06);font-weight:700;color:#e2e8f0}
    h1{font-size: clamp(34px, 5vw, 60px);margin:18px 0 10px}
    .sub{color:var(--muted);font-size:clamp(16px,2vw,20px);max-width:780px;margin:0 auto 22px}
    .hero-cta{display:flex;gap:.8rem;justify-content:center;flex-wrap:wrap}

    /* Trust bar & CTA strip */
    .trust{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:18px}
    .pill{border:1px solid rgba(255,255,255,.15);background:rgba(255,255,255,.06);border-radius:999px;padding:10px 12px;text-align:center;font-weight:700;color:#e2e8f0}
    .cta-strip{background:linear-gradient(90deg,rgba(72,198,239,.15),rgba(59,130,246,.12));border-top:1px solid rgba(255,255,255,.06);border-bottom:1px solid rgba(255,255,255,.06)}
    .cta-strip .inner{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:14px 0}

    section.section{padding:64px 0}
    .section h2{font-size: clamp(26px,3.2vw,38px);margin:0 0 12px}
    .lead{color:var(--muted);max-width:780px}

    /* About */
    .about{display:grid;grid-template-columns:1fr;gap:28px;align-items:center;max-width:900px;margin:0 auto}
    .about-card{background:var(--card);border:1px solid rgba(255,255,255,.08);padding:24px;border-radius:var(--radius);box-shadow:var(--shadow)}

    /* Services */
    .services-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;perspective:1200px}
    .service-card{background:var(--card);border:1px solid rgba(255,255,255,.08);padding:22px;border-radius:var(--radius);box-shadow:var(--shadow);transform-style:preserve-3d;will-change:transform;transition:box-shadow .25s ease,border-color .25s ease}
    .service-card:hover{box-shadow:0 18px 50px rgba(0,0,0,.35);border-color:rgba(72,198,239,.35)}
    .service-thumb{position:relative;height:300px;border-radius:12px;overflow:hidden;margin-top:10px;border:1px solid rgba(255,255,255,.08);background:#0f172a}
    .service-thumb img{width:100%;height:100%;object-fit:cover;display:block;filter:saturate(1) contrast(1);transition:transform .35s ease,filter .35s ease}
    .service-card:hover .service-thumb img{filter:saturate(1.12) contrast(1.06)}

    /* Testimonials */
    .testimonials{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
    .t-card{background:var(--card);border:1px solid rgba(255,255,255,.08);padding:18px;border-radius:var(--radius);box-shadow:var(--shadow);font-size:15px}
    .stars{color:#fbbf24;font-weight:900}

    /* FAQ */
    details.faq{background:var(--card);border:1px solid rgba(255,255,255,.08);padding:14px 18px;border-radius:var(--radius);box-shadow:var(--shadow);margin-bottom:12px}
    details summary{font-weight:800;cursor:pointer}

    /* Contact */
    .contact-grid{display:grid;grid-template-columns:1fr 1fr;gap:22px}
    .contact-card{background:var(--card);border:1px solid rgba(255,255,255,.08);padding:22px;border-radius:var(--radius);box-shadow:var(--shadow)}
    .contact-list{list-style:none;margin:0;padding:0}
    .contact-list li{margin:8px 0}

    /* Footer */
    footer.site-footer{background:#0a0f1e;border-top:1px solid rgba(255,255,255,.08)}
    .footer-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:20px;padding:28px 0}
    .footer-bottom{border-top:1px solid rgba(255,255,255,.08);padding:12px 0;color:#94a3b8;text-align:center}

    /* Social icons */
    .social-links a{margin-right:14px;display:inline-flex;align-items:center;justify-content:center;transition:transform .2s ease,opacity .2s ease}
    .social-links a:hover{transform:translateY(-2px) scale(1.1);opacity:.85}

    /* WhatsApp FAB */
    .wa-fab{position:fixed;right:18px;bottom:18px;width:56px;height:56px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;box-shadow:var(--shadow);background:#25D366;border:1px solid rgba(0,0,0,.1)}
    .wa-fab img{width:28px;height:28px}

    @media (max-width:1000px){.about{grid-template-columns:1fr}.testimonials{grid-template-columns:1fr}}
    @media (max-width:640px){.header-inner{grid-template-columns:1fr 1fr;min-height:92px}.logo{height:64px}.scrolled .logo{height:54px}.nav-left{display:none}.services-grid{grid-template-columns:1fr}.service-thumb{height:220px}}
  </style>
</head>
<body>
  <header class="site-header">
    <div class="container header-inner">
      <div class="nav-left">
        <nav class="main-nav">
          <a href="#services">Services</a>
          <a href="#tips">Electrical Tips</a>
          <a href="#about">About</a>
          <a href="#contact">Contact</a>
        </nav>
      </div>
      <div class="logo-wrap">
        <img src="/static/logo.png" alt="Statik Electric logo" class="logo" />
      </div>
      <div class="header-cta">
        <a href="#contact" class="btn btn-outline">Contact Us</a>
        <a href="tel:+17023707986" class="btn btn-solid">CALL NOW</a>
      </div>
    </div>
  </header>

  <section class="hero">
    <div class="container">
      <span class="tag">Nevada · Licensed · Reliable</span>
      <h1>Reliable & Professional Electrical Services</h1>
      <p class="sub">From residential fixes to commercial projects — EV charger installation, panel upgrades, and more. Get a fast, friendly quote today.</p>
      <div class="hero-cta">
        <a class="btn btn-solid" href="#contact">Get a Free Quote</a>
        <a class="btn btn-outline" href="tel:+17023707986">CALL 702-370-7986</a>
      </div>
      <div class="trust">
        <div class="pill">Licensed & Insured</div>
        <div class="pill">5-Star Reviews</div>
        <div class="pill">24/7 Emergency</div>
        <div class="pill">Free Estimates</div>
      </div>
    </div>
  </section>

  <div class="cta-strip">
    <div class="container inner">
      <strong>Need power fixed fast?</strong>
      <div><a href="tel:+17023707986" class="btn btn-solid">Call (702) 370-7986</a> <a href="#contact" class="btn btn-outline">Get a Free Quote</a></div>
    </div>
  </div>

  <main>
    <section id="about" class="section">
      <div class="container about">
        <div class="about-card">
          <h2>About Us</h2>
          <p class="lead">Statik Electric is a Nevada-based, owner-led electrical company focused on craftsmanship, safety, and on-time delivery.</p>
        </div>
      </div>
    </section>

    <section id="services" class="section">
      <div class="container">
        <h2>Services</h2>
        <p class="lead">Clean, code-compliant installations with transparent pricing.</p>
        <div class="services-grid">
          <article class="service-card">
            <h3>Residential Electrical</h3>
            <div class="service-thumb"><img src="/static/residential.jpg" alt="Residential Electrical" loading="lazy" /></div>
            <p>Lighting, outlets, troubleshooting, remodels, and safety upgrades.</p>
          </article>
          <article class="service-card">
            <h3>Commercial Electrical</h3>
            <div class="service-thumb"><img src="/static/commercial.jpg" alt="Commercial Electrical" loading="lazy" /></div>
            <p>Tenant improvements, new circuits, panels, and maintenance.</p>
          </article>
          <article class="service-card">
            <h3>EV Charger Installation</h3>
            <div class="service-thumb"><img src="/static/ev.jpg" alt="EV Charger Installation" loading="lazy" /></div>
            <p>Level 2 and commercial EVSE with load calculations and permits.</p>
          </article>
          <article class="service-card">
            <h3>Panel Upgrades</h3>
            <div class="service-thumb"><img src="/static/panel-upgrade.jpg" alt="Panel Upgrades" loading="lazy" /></div>
            <p>Service upgrades, subpanels, and capacity planning for future loads.</p>
          </article>
        </div>
      </div>
    </section>

    <section id="contact" class="section">
      <div class="container">
        <h2>Contact</h2>
        <div class="contact-grid">
          <div class="contact-card">
            <ul class="contact-list">
              <li><strong>Phone:</strong> <a href="tel:+17023707986">(702) 370-7986</a></li>
              <li><strong>Email:</strong> <a href="mailto:arosas@statikelectric.com">arosas@statikelectric.com</a></li>
              <li><strong>Phone:</strong> <a href="tel:+17024694225">(702) 469-4225</a> — Daniel Harrington</li>
              <li><strong>Email:</strong> <a href="mailto:dharrington@statikelectric.com">dharrington@statikelectric.com</a></li>
            </ul>
            <p class="lead"> NV #0093178 </p>
          </div>
          <div class="contact-card">
            <h3>Hours</h3>
            <p>Mon–Sat: 7:00am – 7:00pm<br/>Emergency: 24/7</p>
            <h3 style="margin-top:12px">Service Area</h3>
            <p>Nevada</p>
          </div>
        </div>
      </div>
    </section>
  </main>

  <a href="https://wa.me/17023707986" class="wa-fab" target="_blank" rel="noopener">
    <img src="/static/whatsapp-icon.png" alt="WhatsApp" />
  </a>

  <footer class="site-footer">
    <div class="container footer-grid">
      <div>
        <h4>Statik Electric</h4>
        <p>Professional electrical services in Nevada.</p>
      </div>
      <div>
        <h4>Monetary Limit</h4>
        <p>$50,000</p>
      </div>
      <div>
        <h4>Quick Links</h4>
        <p><a href="#services">Services</a> · <a href="#tips">Electrical Tips</a> · <a href="#about">About</a> · <a href="#contact">Contact</a></p>
      </div>
      <div>
        <h4>Follow Us</h4>
        <p class="social-links">
          <a href="https://www.facebook.com/profile.php?id=61573765782648" target="_blank" rel="noopener" aria-label="Facebook">
            <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" fill="#e5e7eb" viewBox="0 0 24 24"><path d="M22 12a10 10 0 1 0-11.5 9.9v-7h-2v-3h2v-2c0-2 1.2-3.2 3-3.2.9 0 1.8.1 1.8.1v2h-1c-1 0-1.3.6-1.3 1.2v1.9h2.6l-.4 3h-2.2v7A10 10 0 0 0 22 12"/></svg>
          </a>
          <a href="https://www.instagram.com/statikelectricllc?fbclid=IwY2xjawMU3_JleHRuA2FlbQIxMABicmlkETE4TnVFdnY2NnhlWW1YTmR5AR69IJKqg7qeYU9mP7KULi1EulSmozZxNzCFmCfUO2Nby8E7OWbiOhonaIQwBw_aem_rKh1LG9TslkL3K21eALd0A" target="_blank" rel="noopener" aria-label="Instagram">
            <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" fill="#e5e7eb" viewBox="0 0 24 24"><path d="M7 2C4.2 2 2 4.2 2 7v10c0 2.8 2.2 5 5 5h10c2.8 0 5-2.2 5-5V7c0-2.8-2.2-5-5-5H7zm10 2c1.7 0 3 1.3 3 3v10c0 1.7-1.3 3-3 3H7c-1.7 0-3-1.3-3-3V7c0-1.7 1.3-3 3-3h10zm-5 3a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 2a3 3 0 1 1 0 6 3 3 0 0 1 0-6zm4.8-2.6a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z"/></svg>
          </a>
        </p>
      </div>
    </div>
    <div class="footer-bottom">© <span id="year"></span> Statik Electric. All rights reserved.</div>
  </footer>

  <script>
    // Sticky header shrink
    const header = document.querySelector('header.site-header');
    const onScroll = () => {header.classList.toggle('scrolled', window.scrollY > 10)};
    document.addEventListener('scroll', onScroll, {passive:true}); onScroll();
    document.getElementById('year').textContent = new Date().getFullYear();

    // Tilt 3D dinámico en servicios
    (function(){
      const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      const isTouch = 'ontouchstart' in window || navigator.maxTouchPoints > 0;
      if (reduce || isTouch) return;
      const MAX_TILT = 6, Z_BOOST=18;
      const cards = document.querySelectorAll('.service-card');
      let rafId=null;
      cards.forEach(card=>{
        let current={rx:0,ry:0},target={rx:0,ry:0};
        const onMove=(e)=>{
          const rect=card.getBoundingClientRect();
          const x=(e.clientX-rect.left)/rect.width-0.5;
          const y=(e.clientY-rect.top)/rect.height-0.5;
          target.ry=(x*MAX_TILT);
          target.rx=-(y*MAX_TILT);
          if(!rafId) raf();
        };
        const onLeave=()=>{target.rx=0;target.ry=0;if(!rafId) raf()};
        const raf=()=>{
          current.rx+=(target.rx-current.rx)*0.12;
          current.ry+=(target.ry-current.ry)*0.12;
          card.style.transform=`translateY(-4px) rotateX(${current.rx}deg) rotateY(${current.ry}deg)`;
          const img=card.querySelector('.service-thumb img');
          if(img) img.style.transform=`translateZ(${Z_BOOST}px) scale(1.05)`;
          if(Math.abs(target.rx-current.rx)>0.01||Math.abs(target.ry-current.ry)>0.01){
            rafId=requestAnimationFrame(raf);
          } else {rafId=null;}
        };
        card.addEventListener('mousemove',onMove,{passive:true});
        card.addEventListener('mouseleave',onLeave);
      });
    })();
  </script>
</body>
</html>
"""

@app.route('/')
def home():
    return HTML

@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory(app.static_folder, filename)

if __name__ == '__main__':
    app.run(debug=True)
