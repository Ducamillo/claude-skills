#!/usr/bin/env python3
"""Lista os filhos de um item da TPU oficial do CNJ (SGT). Uso: tpu_filhos.py M 385   (M=movimentos, C=classes, A=assuntos, D=documentos)"""
import re,html,sys,urllib.request
NS="https://www.cnj.jus.br/sgt/sgt_ws.php"; EP="https://sgt.cloud.cnj.jus.br/api/v1/soap"
def filhos(seq,tipo="M"):
    b=f'<?xml version="1.0"?><soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:ns="{NS}"><soapenv:Body><ns:getArrayFilhosItemPublicoWS><seqItem>{seq}</seqItem><tipoItem>{tipo}</tipoItem></ns:getArrayFilhosItemPublicoWS></soapenv:Body></soapenv:Envelope>'
    r=urllib.request.Request(EP,data=b.encode(),headers={"Content-Type":"text/xml; charset=utf-8","SOAPAction":NS+"#getArrayFilhosItemPublicoWS"})
    x=urllib.request.urlopen(r,timeout=40).read().decode()
    out=[]
    for it in re.findall(r"<(?:\w+:)?ArvoreGenerica[^>]*>(.*?)</(?:\w+:)?ArvoreGenerica>",x,re.S):
        g=lambda k:(re.search(rf"<(?:\w+:)?{k}[^>]*>(.*?)</(?:\w+:)?{k}>",it,re.S) or [0,""])[1]
        out.append((g("seq_elemento"),html.unescape(g("dsc_elemento")),g("temFilhos")))
    return out
if __name__=="__main__":
    tipo=sys.argv[1]
    for s in sys.argv[2:]:
        print("=====",s)
        for c,n,f in filhos(s,tipo): print(c,"|",n,"|","(tem filhos)" if f else "")
