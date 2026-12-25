from ollama import chat,embed
import numpy
import json
from pydantic import BaseModel
# from chunking import chunking_embedding

class Answer(BaseModel):
    found : bool
    answer: str
    source: str | None

def ask(question):
    e_quest=embed(model="all-minilm",input=question)
    system_prompt="Strictly answer the question from the following:"

    ans_chunk = cosine_similarity(data,e_quest)
    l1=[]
    for i in list(ans_chunk.keys())[-3:]:
        if ans_chunk[i]["cosine_similarity"] >0.30:
            l1.append(ans_chunk[i])
        else:
            continue
    if (len(l1))==0:
        print("The answer is not in the document")
        return
    else:
        for i in range(len(l1)):
            system_prompt+="\n"+str(l1[i])+"\n"
        system_prompt +="If the answer is found then include the source name with the text chunk."
        response=chat(model="qwen3.5:4b",messages=[
            {'role':'system','content':system_prompt},
            {'role':'user','content':question},
            ],think=False,format=Answer.model_json_schema())

        answer=Answer.model_validate_json(response.message.content)     
        print(answer)
        print("-"*120,"\n")


def cosine_similarity(e_d,e_quest):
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
    dict2=dict(sorted(dict2.items(),key=lambda item:item[1]["cosine_similarity"]))
    return dict2

# chunking_embedding()
with open("index.json","r") as f:
    data=json.load(f)

ask("What is Rabbit doing?")
ask("What is the capital of france")