import os
from ollama import embed
import json

path=r"C:/Users/DELL/OneDrive/Desktop/study/projects/Context-Aware-Study-Assistant/Docs"

def create_embeddings(chunk_list):
    for c in chunk_list.keys():
        if c == "text":
            res="".join(chunk_list[c])
            embedding_model=embed(model="all-minilm",input=res)
            embedding = embedding_model["embeddings"][0]
    return embedding

def chunking_embedding():
    chunk_size=500
    overlap=100
    chunk_list=dict()
    ext_str=""
    dict1=dict()
    ctr=1
    dict2=dict()

    for e in os.scandir(path):
        file_str=""
        if e.is_file():
            with open(e.path,"r") as f:
                f_name = e.name[:-4]
                for c in f.read():
                    if c == "\n" or c == "\t":
                        continue
                    file_str+=c
                dict1[f_name]=file_str

    for k,v in dict1.items():
        for i in range(len(v)):
            if i+1 == len(v):
                ext_str+=v[i]
                break
            if len(ext_str)<chunk_size:
                ext_str+=v[i]
                continue

            chunk_list["text"]=ext_str
            chunk_list["source"]=k

            chunk_list["embedding"]=create_embeddings(chunk_list)
            dict2[ctr]=chunk_list
            ctr+=1
            chunk_list=dict()
            l1=ext_str[-overlap:]
            ext_str=""
            ext_str+=l1
            ext_str+=v[i]

        chunk_list["text"]=ext_str
        chunk_list["source"]=k
        chunk_list["embedding"]=create_embeddings(chunk_list)
        dict2[ctr]=chunk_list
        ctr+=1
        chunk_list=dict()
        ext_str=""
        l1=""

    json_str=json.dumps(dict2,indent=4)
    with open("index.json","w") as f:
        f.write(json_str)