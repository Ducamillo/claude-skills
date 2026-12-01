#!/usr/bin/env python3
"""Consulta a TPU oficial do CNJ (webservice publico SGT). Uso:
  tpu_consulta.py M N "procedência"      # tabela M(ovimentos), pesquisa por Nome
  tpu_consulta.py M C 193                # por código
  tpu_consulta.py D N "sentença"         # D = documentos; C = classes; A = assuntos
Saída: código | pai | nome. Só biblioteca padrão."""
import sys, urllib.request, re, html
NS="https://www.cnj.jus.br/sgt/sgt_ws.php"
ENDPOINT="https://sgt.cloud.cnj.jus.br/api/v1/soap"  # sucessor do endpoint antigo (depreciado)
def call(tabela, tipo, valor):
    body=f'''<?xml version="1.0" encoding="UTF-8"?><soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:ns="{NS}"><soapenv:Body><ns:pesquisarItemPublicoWS><tipoTabela>{tabela}</tipoTabela><tipoPesquisa>{tipo}</tipoPesquisa><valorPesquisa>{html.escape(valor)}</valorPesquisa></ns:pesquisarItemPublicoWS></soapenv:Body></soapenv:Envelope>'''
    req=urllib.request.Request(ENDPOINT,data=body.encode(),headers={"Content-Type":"text/xml; charset=utf-8","SOAPAction":NS+"#pesquisarItemPublicoWS"})
    return urllib.request.urlopen(req,timeout=40).read().decode("utf-8","replace")
def parse(x):
    out=[]
    for it in re.findall(r"<(?:\w+:)?[Ii]tem[^>]*>(.*?)</(?:\w+:)?[Ii]tem>",x,re.S):
        g=lambda k:(re.search(rf"<(?:\w+:)?{k}[^>]*>(.*?)</(?:\w+:)?{k}>",it,re.S) or [None,""])[1]
        out.append((g("cod_item"),g("cod_item_pai"),html.unescape(g("nome")),html.unescape(g("dscGlossario"))))
    return out
if __name__=="__main__":
    t,k,v=sys.argv[1:4]
    x=call(t,k,v)
    r=parse(x)
    if not r: print(x[:600])
    for c,p,n,d in r: print(f"{c} | pai {p} | {n}")
