import json
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    with open("links.json", "r", encoding="utf-8") as f:
        dados = json.load(f)

    instagram_url = dados.get("instagram", "")
    whatsapp_url = dados.get("whatsapp", "")
    destaque_titulo = dados.get("destaque_titulo", "Destaque da Temporada")
    destaque_texto = dados.get("destaque_texto", "")

    sociais = []
    if whatsapp_url:
        sociais.append(f'<a class="pill" href="{whatsapp_url}" target="_blank" rel="noopener noreferrer">WhatsApp</a>')
    if instagram_url:
        sociais.append(f'<a class="pill" href="{instagram_url}" target="_blank" rel="noopener noreferrer">Instagram</a>')
    sociais_html = f'<div class="socials">{"".join(sociais)}</div>' if sociais else ""

    cards = ""
    for item in dados.get("links", []):
        cupom = item.get("cupom", "").strip()
        tipo = (item.get("tipo") or ("DESCONTO" if cupom else "VIP")).upper()
        data = item.get("data", "")
        local = item.get("local", "")

        meta_partes = [p for p in [data, local] if p]
        meta_html = f'<div class="meta">{" · ".join(meta_partes)}</div>' if meta_partes else ""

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
      <style>
        * {{ box-sizing: border-box; }}
        body {{ font-family: Arial, sans-serif; background: #0c0c10; color: #f5f5f8; margin: 0; padding: 24px 16px 48px; }}
        .wrap {{ max-width: 560px; margin: 0 auto; }}
        .kicker {{ font-size: 11px; letter-spacing: 1.4px; text-transform: uppercase; color: #ffd166; margin-bottom: 6px; }}
        h1 {{ margin: 0 0 8px; font-size: 30px; line-height: 1.15; }}
        .bio {{ color: #b6b6c4; margin: 0 0 14px; font-size: 15px; line-height: 1.45; }}
        .perks {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }}
        .perk {{ font-size: 12px; background: #16161e; border: 1px solid #292938; padding: 6px 10px; border-radius: 999px; color: #e2e2ec; }}
        .socials {{ display: flex; gap: 8px; margin-bottom: 18px; }}
        .pill {{ text-decoration: none; color: #111; background: #ffd166; font-weight: bold; font-size: 13px; padding: 8px 14px; border-radius: 999px; }}
        .hero-box {{ background: linear-gradient(135deg, #1d1a12, #15151d); border: 1px solid #594920; border-radius: 14px; padding: 16px; margin-bottom: 18px; }}
        .hero-box h2 {{ margin: 0 0 6px; font-size: 18px; color: #ffd166; }}
        .hero-box p {{ margin: 0; font-size: 14px; color: #d6d6e0; }}
        .filtros {{ display: flex; gap: 8px; margin-bottom: 14px; flex-wrap: wrap; }}
        .filtro-btn {{ background: #16161e; color: #d6d6e0; border: 1px solid #2c2c3b; border-radius: 8px; padding: 8px 12px; font-weight: bold; font-size: 13px; cursor: pointer; }}
        .filtro-btn.ativo {{ background: #fff; color: #111; border-color: #fff; }}
        .card {{ background: #15151c; border: 1px solid #262634; border-radius: 14px; padding: 14px 16px; margin-bottom: 12px; }}
        .card-top {{ display: flex; align-items: center; gap: 8px; margin-bottom: 8px; flex-wrap: wrap; }}
        .badge {{ font-size: 11px; font-weight: bold; padding: 3px 8px; border-radius: 6px; }}
        .badge-vip {{ background: #1e3a2f; color: #7ae5b5; }}
        .badge-desconto {{ background: #3b2f14; color: #ffd166; }}
        .badge-grupo {{ background: #222944; color: #9cb4ff; }}
        .meta {{ font-size: 12px; color: #a5a5b5; }}
        .titulo-link {{ color: #fff; text-decoration: none; font-weight: bold; font-size: 16px; line-height: 1.35; display: block; }}
        .titulo-link:hover {{ text-decoration: underline; }}
        .cupom-box {{ display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-top: 12px; padding-top: 10px; border-top: 1px solid #262634; font-size: 13px; color: #ffd166; }}
        .cupom-box button {{ background: #ffd166; color: #111; border: none; border-radius: 6px; padding: 6px 12px; font-weight: bold; cursor: pointer; }}
      </style>
    </head>
    <body>
      <main class="wrap">
        <div class="kicker">Rio de Janeiro · Curadoria &amp; Listas</div>
        <h1>{dados["titulo"]}</h1>
        <p class="bio">{dados["bio"]}</p>
        <div class="perks">
          <span class="perk">Lista VIP</span>
          <span class="perk">Cupons reais</span>
          <span class="perk">Atualizado na semana</span>
        </div>
        {sociais_html}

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

        <section id="lista">
          {cards}
        </section>
      </main>
      <script>
        function filtrar(tipo, btn) {{
          document.querySelectorAll('.filtro-btn').forEach(b => b.classList.remove('ativo'));
          btn.classList.add('ativo');
          document.querySelectorAll('#lista .card').forEach(card => {{
            const match = tipo === 'TODOS' || card.dataset.tipo === tipo;
            card.style.display = match ? 'block' : 'none';
          }});
        }}

        function copiar(codigo, btn) {{
          const finalizar = () => {{
            const textoOriginal = btn.textContent;
            btn.textContent = "Copiado!";
            setTimeout(() => {{ btn.textContent = textoOriginal; }}, 1500);
          }};
          if (navigator.clipboard && window.isSecureContext) {{
            navigator.clipboard.writeText(codigo).then(finalizar).catch(() => fallbackCopy(codigo, finalizar));
          }} else {{
            fallbackCopy(codigo, finalizar);
          }}
        }}

        function fallbackCopy(codigo, callback) {{
          const ta = document.createElement("textarea");
          ta.value = codigo;
          ta.style.position = "fixed";
          ta.style.opacity = "0";
          document.body.appendChild(ta);
          ta.focus();
          ta.select();
          try {{ document.execCommand("copy"); }} catch (e) {{}}
          document.body.removeChild(ta);
          callback();
        }}
      </script>
    </body>
    </html>
    '''