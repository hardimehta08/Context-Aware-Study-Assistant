from pydantic import BaseModel
import re

st=["the", "a", "an", "is", "was", "in", "of", "to", "and", "what", "how", "why", "did", "on", "for"]

class Answer(BaseModel):
    found : bool
    answer: str
    source: str | None

def keyword_retriever(data:dict,question:str):
    lst=re.findall(r'\w+', " ".join(question.lower().split(" ")))
    lst1=[]
    for w in lst:
        if w not in st:
            lst1.append(w)
        else:
            continue

    for key,value in data.items():
        score=0
        for k,v in value.items():
            if k=="text":
                low_text=v.lower().split(" ")
                expr=re.findall(r'\w+', " ".join(low_text))
                for i in lst1:
                    score += expr.count(i)
            else:
                continue
        value["score"]=score

    keyword_data=dict(sorted(data.items(),key=lambda item:item[1]["score"],reverse=True))
    return list(keyword_data.keys())  
