#!/usr/bin/env python3
"""Met à jour data/scholarships.json : lit sources.json (flux RSS/Atom) et data/manual.csv,
déduplique, retire les bourses expirées, écrit le JSON. Aucune donnée n'est inventée."""
import csv, json, re, sys, datetime as dt, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/"data/scholarships.json"; today=dt.date.today()
def load_old():
    try: return {i["url"]:i for i in json.loads(OUT.read_text("utf-8")).get("items",[])}
    except Exception: return {}
def parse_date(s):
    if not s: return ""
    s=s.strip()
    for f in ("%Y-%m-%d","%d/%m/%Y","%d-%m-%Y","%B %d, %Y","%d %B %Y"):
        try: return dt.datetime.strptime(s,f).date().isoformat()
        except ValueError: pass
    return ""
RULES=[("doctorat",r"\b(ph\.?d|doctora\w*|doctoral|th[eè]se|dissertation|studentship)\b"),
       ("master",r"\b(master\w*|m\.?sc|mphil|ma programme|ma\b|maîtrise)\b"),
       ("licence",r"\b(bachelor\w*|undergraduate|licence|b\.?sc|baccalaur\w+)\b"),
       ("bourse",r"\b(scholarship\w*|bourse\w*|fellowship\w*|grant|funding|financement)\b")]
def classify(b,default=""):
    t=(b.get("title","")+" "+b.get("summary","")).lower()
    for cat,pat in RULES:
        if re.search(pat,t): return cat
    return default or "bourse"
def clean(t): return re.sub(r"\s+"," ",re.sub(r"<[^>]+>","",t or "")).strip()
def fetch_feed(f):
    req=urllib.request.Request(f["url"],headers={"User-Agent":"BoursesBot/1.0 (+contact)"})
    root=ET.fromstring(urllib.request.urlopen(req,timeout=30).read())
    ns={"a":"http://www.w3.org/2005/Atom"}
    for it in root.iter():
        tag=it.tag.split("}")[-1]
        if tag not in ("item","entry"): continue
        g=lambda n:(it.findtext(n) or it.findtext("a:"+n,namespaces=ns) or "")
        link=g("link") or (it.find("a:link",ns).get("href") if it.find("a:link",ns) is not None else "")
        yield {"title":clean(g("title")),"provider":f.get("provider",""),"url":link.strip(),
               "deadline":"","amount":"","level":f.get("level",""),"country":f.get("country",""),
               "field":f.get("field",""),"category":f.get("category",""),"source":f.get("provider",""),"summary":clean(g("description") or g("summary"))[:300]}
def main():
    old=load_old(); new={}
    try: feeds=json.loads((ROOT/"sources.json").read_text("utf-8")).get("feeds",[])
    except Exception as e: feeds=[]; print("sources.json:",e)
    for f in feeds:
        try:
            for b in fetch_feed(f): 
                if b["url"] and b["title"]: new[b["url"]]=b
        except Exception as e: print("Flux ignoré",f.get("url"),e,file=sys.stderr)
    p=ROOT/"data/manual.csv"
    if p.exists():
        for r in csv.DictReader(p.open(encoding="utf-8")):
            if r.get("url") and r.get("title"):
                r["deadline"]=parse_date(r.get("deadline","")); new[r["url"]]=r
    items=[]
    for url,b in new.items():
        prev=old.get(url,{})
        b["category"]=b.get("category") or classify(b)
        b["added"]=prev.get("added") or today.isoformat()
        if prev.get("deadline") and not b.get("deadline"): b["deadline"]=prev["deadline"]
        if b.get("deadline") and b["deadline"]<today.isoformat(): continue
        items.append(b)
    items.sort(key=lambda b:b.get("deadline") or "9999")
    OUT.write_text(json.dumps({"updated":today.isoformat(),"items":items},ensure_ascii=False,indent=1),"utf-8")
    payload={"updated":today.isoformat(),"items":items}
    (ROOT/"data/scholarships.js").write_text("window.SCHOLARSHIPS="+json.dumps(payload,ensure_ascii=False)+";","utf-8")
    print(len(items),"bourses écrites")
main()
