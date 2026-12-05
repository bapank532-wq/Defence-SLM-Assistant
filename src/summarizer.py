import re
STOP={"the","a","an","and","or","of","to","in","for","on","by","is","are","was","were","with","as","at","from","that","this","be","will","shall","may","it","its"}
def sentences(text):
    text=re.sub(r"\s+"," ",text).strip()
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+",text) if s.strip()]
def extractive_summary(text, max_words=120):
    """Return source sentences verbatim; never paraphrase; enforce a hard word cap."""
    ss=sentences(text)
    if not ss: return {"summary":"","selected_sentences":[],"word_count":0}
    freq={}
    for w in re.findall(r"[A-Za-z0-9]{2,}",text.lower()):
        if w not in STOP: freq[w]=freq.get(w,0)+1
    scored=[]
    for i,s in enumerate(ss):
        toks=[w for w in re.findall(r"[A-Za-z0-9]{2,}",s.lower()) if w not in STOP]
        scored.append((sum(freq.get(w,0) for w in toks)/max(len(toks),1),i,s))
    chosen=[]
    for _,i,s in sorted(scored,key=lambda x:(-x[0],x[1])):
        trial=" ".join(chosen+[s])
        if len(trial.split())<=max_words: chosen.append(s)
    # Restore source order.
    selected=sorted(chosen,key=lambda s:ss.index(s))
    summary=" ".join(selected)
    return {"summary":summary,"selected_sentences":selected,"word_count":len(summary.split())}
