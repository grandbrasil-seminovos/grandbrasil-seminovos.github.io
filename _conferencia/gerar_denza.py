"""Gera páginas Denza 0km + seminovos de um vendedor a partir do template da Michele (denza-alphaville.github.io/michele).
Uso: python3 gerar_denza.py <template_dir> <saida_dir> "<Nome>" "<Cargo>" <11DDDDDDDDD> <instagram> <alphaville|ibirapuera>
"""
import re,sys,json,os
tpl,out,nome,cargo,tel,ig,loja=sys.argv[1:8]
tel=re.sub(r'\D','',tel); assert len(tel)==11
f1=f'({tel[:2]}) {tel[2:7]}-{tel[7:]}'; f2=f'{tel[:2]} {tel[2:7]}-{tel[7:]}'
primeiro=nome.split()[0]
def fixprices(s):
    i=s.index('const MODELOS=')+len('const MODELOS='); k=s.index('}];',i)+2
    M=json.loads(s[i:k])
    for m in M:
        if m['id']=='b5': m['preco']=430000; m['obs']='B5 GS a partir de R$ 505.000'
        if m['id']=='z9gt': m['preco']=670000; m['obs']=None
        if m['id']=='d9': m['preco']=750000
    return s[:i]+json.dumps(M,ensure_ascii=False)+s[k:]
for rel in ['index.html','seminovos/index.html']:
    s=open(os.path.join(tpl,rel)).read()
    if rel=='index.html': s=fixprices(s)
    s=s.replace('Michele Nakano',nome).replace('Michele',primeiro).replace('Consultora de Vendas',cargo)
    s=s.replace('5511991407372','55'+tel).replace('11991407372',tel).replace('(11) 99140-7372',f1).replace('11 99140-7372',f2)
    m=re.search(r'<span>WhatsApp: <span class="num"[^>]*>'+re.escape(f1)+'</span>',s); assert m
    s=s[:m.end()]+f' · <a href="https://instagram.com/{ig}" target="_blank" rel="noopener" style="color:inherit">Instagram @{ig}</a>'+s[m.end():]
    if loja=='ibirapuera':
        s=s.replace('Denza Alphaville · Grand Brasil · Alphaville, Barueri – SP','Denza Ibirapuera · Grand Brasil · Shopping Ibirapuera, Piso Moema · Av. Ibirapuera, 3103 – São Paulo/SP')
        s=s.replace('Denza 0km em Alphaville','Denza 0km no Shopping Ibirapuera')
        s=s.replace('<span class="loc">Alphaville · São Paulo</span>','<span class="loc">Shopping Ibirapuera · São Paulo</span>')
        s=s.replace('Denza Alphaville','Denza Ibirapuera')
    assert 'ichele' not in s and '99140' not in s
    p=os.path.join(out,rel); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(s)
print(out,'ok')
