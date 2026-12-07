"""Reescreve a grade de modelos (cards + const MODELOS) do template Denza da Michele.
Uso: python3 denza_modelos.py <michele/index.html> <bao3.jpg>
Fonte: grandbrasil.com.br/denza (07/12/2026)."""
import re,sys,json,base64,urllib.parse as up
p,bao=sys.argv[1:3]; s=open(p).read()
img={m.group(1):m.group(2) for m in re.finditer(r'<article class="card" data-id="(\w+)">\s*<div class="photo"><img src="(data:image/[^"]+)"',s)}
img['bao3']='data:image/jpeg;base64,'+base64.b64encode(open(bao,'rb').read()).decode()
M=[
 {"id":"b5","nome":"B5 GL","tipo":"SUV super híbrido plug-in","tag":"Pronta entrega","preco":430000,"obs":None,"specs":["687 cv de potência combinada","0 a 100 km/h em 4,8 s","Teto solar panorâmico e som Devialet","1.200 km de autonomia combinada"],"foto":"b5"},
 {"id":"b5gs","nome":"B5 GS","tipo":"SUV super híbrido plug-in · topo de linha","tag":"Pronta entrega","preco":505000,"obs":None,"specs":["687 cv de potência combinada","Suspensão hidráulica DiSus-P (vão livre até 31 cm)","Rodas aro 20 e estribos elétricos","Tela de 12,3\" para o passageiro"],"foto":"b5"},
 {"id":"b5blind","nome":"B5 Blindado","tipo":"SUV super híbrido plug-in blindado","tag":"Pronta entrega","preco":None,"obs":None,"specs":["Blindado","687 cv de potência combinada","0 a 100 km/h em 4,8 s","1.200 km de autonomia combinada"],"foto":"b5"},
 {"id":"z9gt","nome":"Z9 GT EV","tipo":"Shooting brake 100% elétrico","tag":"Disponível","preco":670000,"obs":None,"specs":["952cv · 3 motores","0 a 100 km/h em 2,7 s","Até 658 km de autonomia (NEDC)","Aerofólio ativo"],"foto":"z9gt"},
 {"id":"d9","nome":"D9 EV","tipo":"Minivan de luxo 100% elétrica","tag":"Lançamento","preco":750000,"obs":None,"specs":["374cv · 2 motores","0 a 100 km/h em 6,9 s","Até 600 km de autonomia (NEDC)","Bateria Blade"],"foto":"d9"},
 {"id":"bao3","nome":"BAO 3 EV","tipo":"SUV 100% elétrico","tag":"Lançamento · pré-venda","preco":None,"obs":None,"specs":["100% elétrico","10% a 70% em 5 min (Flash Charging)","LiDAR e assistência DiPilot","14 alto-falantes Devialet"],"foto":"bao3"},
]
first=re.search(r'<article class="card" data-id="b5">.*?</article>',s,re.S).group(0)
phone=re.search(r'wa\.me/(\d+)\?text=',first).group(1)
nomev=re.search(r'Ol%C3%A1%20(.*?)%21',first).group(1)
def wa(t): return f"https://wa.me/{phone}?text="+up.quote(t,safe='')
cards=[]
for m in M:
    preco=f'<div class="price"><small>A partir de</small>R$ {m["preco"]:,}</div>'.replace(',','.') if m['preco'] else '<div class="price"><small>Valor</small>Consulte condições</div>'
    nm=up.unquote(nomev)
    q=wa(f"Olá {nm}! Tenho interesse no Denza {m['nome']} 0km. Pode me passar condições e disponibilidade?")
    td=wa(f"Olá {nm}! Quero agendar um test drive do Denza {m['nome']}.")
    lis=''.join(f'<li>{x}</li>' for x in m['specs'])
    cards.append(f'''<article class="card" data-id="{m['id']}">
      <div class="photo"><img src="{img[m['foto']]}" alt="Denza {m['nome']}" loading="lazy"><span class="dz-tag">{m['tag']}</span></div>
      <div class="body">
        <div class="top"><span class="brand">Denza</span><span class="meta">0km · 2026</span></div>
        <h2 class="name">{m['nome']}</h2>
        <p class="perks" style="margin-top:4px">{m['tipo']}</p>
        <ul class="specs">{lis}</ul>
        <div class="foot">
          {preco}
          <div class="actions">
            <a class="btn btn-wa" href="{q}" target="_blank" rel="noopener"><svg><use href="#i-wa"/></svg>Quero esse</a>
            <a class="btn btn-line" href="{td}" target="_blank" rel="noopener">Test drive</a>
            <span class="disp-slot" data-id="{m['id']}"></span>
          </div>
        </div>
      </div></article>''')
i=s.index('<div class="grid" id="grid">')+len('<div class="grid" id="grid">'); k=s.index('<section class="troca"',i); k=s.rindex('</div>',i,k)
s=s[:i]+'\n      '+''.join(cards)+'\n    '+s[k:]
i=s.index('const MODELOS=')+len('const MODELOS='); k=s.index('}];',i)+2
s=s[:i]+json.dumps([{x:v for x,v in m.items()} for m in M],ensure_ascii=False)+s[k:]
s=s.replace('`*A partir de ${brl(m.preco)}*`','(m.preco?`*A partir de ${brl(m.preco)}*`:"*Consulte condições*")')
assert 'Consulte condições*' in s
open(p,'w').write(s); print('ok',len(M))
