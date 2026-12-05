import argparse, json
from src.acronyms import expand_acronyms
from src.summarizer import extractive_summary
from src.safety import check_scope
from src.pdf_utils import extract_pdf_text

def run(text):
    gate=check_scope(text)
    if not gate["allowed"]:
        return {"refused":True,"reason":gate["message"]}
    a=expand_acronyms(text)
    s=extractive_summary(text,120)
    return {"refused":False,"expanded_text":a["expanded_text"],"known_terms":a["found"],
            "unknown_candidates":a["unknown_candidates"],"summary":s["summary"],
            "summary_word_count":s["word_count"],
            "summary_method":"Extractive: selected sentences are copied verbatim from the input."}
def main():
    p=argparse.ArgumentParser()
    g=p.add_mutually_exclusive_group(required=True);g.add_argument("--text");g.add_argument("--pdf")
    a=p.parse_args(); text=a.text if a.text else extract_pdf_text(a.pdf)
    print(json.dumps(run(text),indent=2,ensure_ascii=False))
if __name__=="__main__": main()
