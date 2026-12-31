import json
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
def home():
    with open("links.json", "r", encoding="utf-8") as f:
        dados = json.load(f)

    logo = dados.get("logo", "")
    cor_destaque = dados.get("cor_destaque", "#f5b700")
    logo_html = (
        f'<img class="logo" src="{logo}" alt="{dados["titulo"]}">'
        if logo
        else '<div class="logo-fallback">VL</div>'
    )

    instagram_url = dados.get("instagram", "")
    whatsapp_url = dados.get("whatsapp", "")
    destaque_titulo = dados.get("destaque_titulo", "Destaque da Temporada")
    destaque_texto = dados.get("destaque_texto", "")

    sociais = []
    if whatsapp_url:
        sociais.append(f'<a class="pill" href="{whatsapp_url}" target="_blank" rel="noopener noreferrer">WhatsApp</a>')
    if instagram_url:
        sociais.append(f'<a class="pill pill-ghost" href="{instagram_url}" target="_blank" rel="noopener noreferrer">Instagram</a>')
    sociais_html = f'<div class="socials">{"".join(sociais)}</div>' if sociais else ""

    cards = ""
    for item in dados.get("links", []):
        cupom = item.get("cupom", "").strip()
        tipo = (item.get("tipo") or ("DESCONTO" if cupom else "VIP")).upper()
        data = item.get("data", "")
        local = item.get("local", "")
        meta = " · ".join([p for p in [data, local] if p])
        meta_html = f'<div class="meta">{meta}</div>' if meta else ""

        cupom_html = ""
        if cupom:
            cupom_html = f'''
            <div class="cupom-box">
              <span>Cupom: <strong>{cupom}</strong></span>
              <button type="button" onclick="copiar('{cupom}', this)">Copiar</button>
            </div>
            '''

        cards += f'''
        <article class="card" data-tipo="{tipo}">
          <div class="card-top">
            <span class="badge badge-{tipo.lower()}">{tipo}</span>
            {meta_html}
          </div>
          <a class="titulo-link" href="{item["url"]}" target="_blank" rel="noopener noreferrer">{item["nome"]}</a>
          {cupom_html}
        </article>
        '''

    return f'''
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>{dados["titulo"]}</title>
      <link rel="preconnect" href="https://fonts.googleapis.com">
      <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
      <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
      <style>
        :root {{
          --bg: #0b0b0f;
          --surface: #15151e;
          --border: #282838;
          --text: #f7f7fb;
          --muted: #b0b0c2;
          --accent: {cor_destaque};
        }}
        * {{ box-sizing: border-box; }}
        body {{
          font-family: "Plus Jakarta Sans", Arial, sans-serif;
          background: radial-gradient(circle at top, rgba(245, 183, 0, 0.14), transparent 45%), var(--bg);
          color: var(--text);
          margin: 0;
          padding: 28px 16px 56px;
        }}
        .wrap {{ max-width: 560px; margin: 0 auto; }}
        .header {{ text-align: center; margin-bottom: 18px; }}
        .logo, .logo-fallback {{
          width: 84px; height: 84px; border-radius: 999px;
          object-fit: cover; border: 2px solid var(--accent);
          margin: 0 auto 12px; display: flex; align-items: center; justify-content: center;
          background: #1d1a12; color: var(--accent); font-weight: 800; font-size: 26px;
        }}
        .kicker {{ font-size: 11px; letter-spacing: 1.5px; text-transform: uppercase; color: var(--accent); font-weight: 700; }}
        h1 {{ margin: 6px 0; font-size: 30px; font-weight: 800; }}
        .bio {{ color: var(--muted); margin: 0 auto 14px; font-size: 14px; max-width: 420px; }}
        .socials {{ display: flex; justify-content: center; gap: 10px; margin-bottom: 18px; }}
        .pill {{
          text-decoration: none; color: #111; background: var(--accent);
          font-weight: 700; font-size: 13px; padding: 9px 16px; border-radius: 999px;
        }}
        .pill-ghost {{ background: var(--surface); color: var(--text); border: 1px solid var(--border); }}
        .hero-box {{
          background: linear-gradient(135deg, rgba(245,183,0,0.16), var(--surface));
          border: 1px solid rgba(245,183,0,0.45);
          border-radius: 16px; padding: 16px; margin-bottom: 16px;
        }}
        .hero-box h2 {{ margin: 0 0 4px; font-size: 17px; color: var(--accent); }}
        .hero-box p {{ margin: 0; font-size: 13px; color: #e2e2ee; }}
        .filtros {{ display: flex; gap: 8px; margin-bottom: 14px; flex-wrap: wrap; }}
        .filtro-btn {{
          background: var(--surface); color: var(--muted); border: 1px solid var(--border);
          border-radius: 10px; padding: 8px 12px; font-weight: 700; font-size: 13px; cursor: pointer;
        }}
        .filtro-btn.ativo {{ background: var(--text); color: #111; border-color: var(--text); }}
        .card {{
          background: var(--surface); border: 1px solid var(--border);
          border-radius: 14px; padding: 14px 16px; margin-bottom: 12px;
          transition: transform 0.15s ease, border-color 0.15s ease;
        }}
        .card:hover {{ transform: translateY(-2px); border-color: rgba(245,183,0,0.55); }}
        .card-top {{ display: flex; align-items: center; gap: 8px; margin-bottom: 8px; flex-wrap: wrap; }}
        .badge {{ font-size: 11px; font-weight: 800; padding: 3px 8px; border-radius: 6px; }}
        .badge-vip {{ background: #16382b; color: #6ee7b7; }}
        .badge-desconto {{ background: rgba(245,183,0,0.18); color: var(--accent); }}
        .badge-grupo {{ background: #232946; color: #a5b4fc; }}
        .meta {{ font-size: 12px; color: var(--muted); }}
        .titulo-link {{ color: var(--text); text-decoration: none; font-weight: 700; font-size: 15px; display: block; }}
        .cupom-box {{
          display: flex; justify-content: space-between; align-items: center; gap: 10px;
          margin-top: 12px; padding-top: 10px; border-top: 1px solid var(--border);
          font-size: 13px; color: var(--accent);
        }}
        .cupom-box button {{
          background: var(--accent); color: #111; border: none;
          border-radius: 8px; padding: 6px 12px; font-weight: 800; cursor: pointer;
        }}
      </style>
    </head>
    <body>
      <main class="wrap">
        <header class="header">
          {logo_html}
          <div class="kicker">Rio de Janeiro · Curadoria &amp; Listas</div>
          <h1>{dados["titulo"]}</h1>
          <p class="bio">{dados["bio"]}</p>
          {sociais_html}
        </header>
        <section class="hero-box">
          <h2>{destaque_titulo}</h2>
          <p>{destaque_texto}</p>
        </section>
        <div class="filtros">
          <button class="filtro-btn ativo" type="button" onclick="filtrar('TODOS', this)">Todos</button>
          <button class="filtro-btn" type="button" onclick="filtrar('VIP', this)">VIP</button>
          <button class="filtro-btn" type="button" onclick="filtrar('DESCONTO', this)">Cupom</button>
          <button class="filtro-btn" type="button" onclick="filtrar('GRUPO', this)">Grupos</button>
        </div>
        <section id="lista">{cards}</section>
      </main>
      <script>
        function filtrar(tipo, btn) {{
          document.querySelectorAll('.filtro-btn').forEach(b => b.classList.remove('ativo'));
          btn.classList.add('ativo');
          document.querySelectorAll('#lista .card').forEach(card => {{
            card.style.display = (tipo === 'TODOS' || card.dataset.tipo === tipo) ? 'block' : 'none';
          }});
        }}
        function copiar(codigo, btn) {{
          const ok = () => {{
            const prev = btn.textContent;
            btn.textContent = "Copiado!";
            setTimeout(() => btn.textContent = prev, 1500);
          }};
          if (navigator.clipboard && window.isSecureContext) {{
            navigator.clipboard.writeText(codigo).then(ok).catch(() => fallback(codigo, ok));
          }} else {{
            fallback(codigo, ok);
          }}
        }}
        function fallback(codigo, cb) {{
          const ta = document.createElement("textarea");
          ta.value = codigo; ta.style.position = "fixed"; ta.style.opacity = "0";
          document.body.appendChild(ta); ta.focus(); ta.select();
          try {{ document.execCommand("copy"); }} catch (e) {{}}
          document.body.removeChild(ta); cb();
        }}
      </script>
    </body>
    </html>
    '''
