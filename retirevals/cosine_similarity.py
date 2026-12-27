import numpy
from ollama import embed

def cosine_similarity(e_d,question):
    e_quest=embed(model="all-minilm",input=question)
    dict1=dict()
    dict2=dict()
    for key,value in e_d.items():
        for k,v in value.items(): 
            if k == "embedding":
                dot=numpy.dot(v,e_quest["embeddings"][0])
                len_em=numpy.linalg.norm(v)*numpy.linalg.norm(e_quest["embeddings"][0])
                ans=float(dot/len_em)
                dict1["cosine_similarity"]=ans
            else:
                dict1[k]=v
                continue
        dict2[key]=dict1
        dict1={}
    dict2=dict(sorted(dict2.items(),key=lambda item:item[1]["cosine_similarity"],reverse=True))
    return list(dict2.keys())