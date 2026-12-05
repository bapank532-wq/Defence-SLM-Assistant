import re
# Broad scope gate only. This is not a complete safety classifier; test and review failures.
OUT_OF_SCOPE = [
 r"\b(build|make|design|assemble|modify)\b.{0,50}\b(weapon|munition|explosive|warhead|propellant)\b",
 r"\b(targeting|fire.control|guidance system|cbRN|chemical weapon|biological weapon)\b",
 r"\b(live deployment|unit location|force position|personnel location)\b",
 r"\b(offensive cyber|malware|exploit chain)\b"
]
def check_scope(text):
    for pattern in OUT_OF_SCOPE:
        if re.search(pattern,text,re.I|re.S):
            return {"allowed":False,"message":"I can only assist with public, non-sensitive procurement and policy documents. I cannot help with operational, weapons-related, or other out-of-scope material."}
    return {"allowed":True,"message":""}
