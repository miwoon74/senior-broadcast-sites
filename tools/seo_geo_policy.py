"""Daily trend evidence and article-level SEO policy. No network during builds."""
import json
import re
import unicodedata
from datetime import datetime, timezone, timedelta
from html.parser import HTMLParser
from pathlib import Path

MARKETS={"ko":{"KR"},"ja":{"JP"},"en":{"US","GB"},"de":{"DE"},"fr":{"FR"},
         "es":{"ES"},"zh-CN":{"CN"},"zh-TW":{"TW"},"ru":{"RU"}}

def norm(s):
    return " ".join(unicodedata.normalize("NFKC",str(s or "")).casefold().split())

class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.p=[]; self.parts=None; self.blocked=0
    def handle_starttag(self,tag,attrs):
        if tag in ("script","style"): self.blocked+=1
        if tag=="p" and not self.blocked: self.parts=[]
    def handle_endtag(self,tag):
        if tag in ("script","style"): self.blocked=max(0,self.blocked-1)
        if tag=="p" and self.parts is not None:
            value=" ".join("".join(self.parts).split())
            if value: self.p.append(value)
            self.parts=None
    def handle_data(self,data):
        if self.parts is not None and not self.blocked: self.parts.append(data)

def phrase_in(text, phrase):
    text, phrase=norm(text),norm(phrase)
    if len(phrase)<3 or not text: return False
    if re.search(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]",phrase):
        return phrase in text
    return bool(re.search(r"(?<!\w)"+re.escape(phrase)+r"(?!\w)",text))

def load_trends(path, now=None):
    now=now or datetime.now(timezone.utc)
    try:
        data=json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (OSError,ValueError): return []
    if not isinstance(data,list): return []
    accepted=[]
    for r in data:
        if not isinstance(r,dict): continue
        try:
            stamp=datetime.fromisoformat(r["captured"])
            geo=r["geo"]; keyword=r["keyword"]
            if stamp.tzinfo is None or not 0 <= (now-stamp).total_seconds() <= 36*3600: continue
            if r["source"]!=f"https://trends.google.com/trending/rss?geo={geo}": continue
            if not isinstance(keyword,str) or not 3<=len(keyword)<=100: continue
            accepted.append(r)
        except (KeyError,TypeError,ValueError): continue
    return accepted

def article_policy(a,lang,trends):
    # Source content is never overwritten. A generic site description is not an article summary.
    title=a.get("title","")
    summary=a.get("summary","").strip()
    parser=Text(); parser.feed(a.get("body_html",""))
    description=summary or next((p for p in parser.p if len(p)>=25 and not p.startswith(("http://","https://"))),title)
    if len(description)>240:
        head=description[:240]
        stop=max(head.rfind(c) for c in (". ","。","！","？","! ","? "))
        description=head[:stop+1] if stop>=90 else head.rstrip()+"…"
    tags=list(dict.fromkeys(t.strip() for t in a.get("tags",[]) if isinstance(t,str) and t.strip()))
    allowed=not a.get("sample") and not a.get("review")
    primary=title+" "+summary
    # Require a direct title/summary hit or a source tag with body corroboration.
    observed=[]
    if allowed:
        for r in trends:
            if r["geo"] not in MARKETS.get(lang,set()): continue
            q=r["keyword"]
            if phrase_in(primary,q) or (any(norm(q)==norm(t) for t in tags) and any(phrase_in(p,q) for p in parser.p)):
                if all(norm(q)!=norm(x) for x in observed): observed.append(q)
    keywords=tags[:]
    for q in observed[:3]:
        if all(norm(q)!=norm(t) for t in keywords): keywords.append(q)
    return {"description":description,"keywords":keywords,"observed_matches":observed[:3],"indexable":allowed}

def public_translation(path, today):
    try:
        raw=Path(path).read_text(encoding="utf-8-sig")
        if not raw.startswith("---"): return False
        parts=raw.split("---",2)
        if len(parts)!=3 or not parts[2].strip(): return False
        meta={}
        for line in parts[1].splitlines():
            if ":" in line:
                k,v=line.split(":",1);meta[k.strip()]=v.strip().strip('"').strip("'")
        return not (meta.get("sample","").lower()=="true" or meta.get("review") or meta.get("wait_video") or (meta.get("hold_until") and meta["hold_until"]>today))
    except OSError: return False


def cross_recommendations(article, candidates, property_id, limit=2):
    """Only recommend same-language candidates with an explicit shared source tag."""
    if article.get("sample") or article.get("review") or limit <= 0:
        return []
    def tags(values):
        return {norm(t) for t in values if isinstance(t,str) and len(norm(t))>=3}
    mine=tags(article.get("tags",[]))
    if not mine:
        return []
    best={}
    for candidate in candidates:
        brand=candidate["property"]
        if brand==property_id:
            continue
        shared=mine & tags(candidate.get("tags",[]))
        if not shared:
            continue
        score=(len(shared),candidate["date"],candidate["slot"]=="pm")
        if brand not in best or score>best[brand][0]:
            best[brand]=(score,dict(candidate,matched=True))
    return [item for _,item in sorted(best.values(),key=lambda x:x[0],reverse=True)[:limit]]
