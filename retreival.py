from ollama import embed,chat
import numpy

def cosine_similarity(embed_directory,embe_question):
    res=[]
    dict1=dict()
    lst=[]
    for k,v in embed_directory.items():
        dot=numpy.dot(v,embe_question["embeddings"][0])
        len_em=numpy.linalg.norm(v)*numpy.linalg.norm(embe_question["embeddings"][0])
        ans=dot/len_em
        res.append(ans)
        dict1[ans]=k
    res.sort(reverse=True)
    for i in range(3):
        lst.append(dict1[res[i]])
    return lst

chunk_size=500
overlap=100
chunk_list=[]
con_str=""
ext_str=""
content=open("Dataset.txt","r")
embed_directory=dict()

while 1:
    char=content.read(1)
    if not char:
        break
    if char == "\n" or char == "\t":
        continue
    con_str += char
content.close()

for i in range(len(con_str)):
    if i+1 == len(con_str):
        ext_str+=con_str[i]
        chunk_list.append([ext_str])
        break
    if len(ext_str)<chunk_size:
        ext_str+=con_str[i]
        continue
    chunk_list.append([ext_str])
    l1=ext_str[-overlap:]
    ext_str=""
    ext_str+=l1
    ext_str+=con_str[i]

for c in chunk_list:
    res="".join(c)
    embedding_model=embed(model="all-minilm",input=c)
    embed_directory[res] = embedding_model["embeddings"][0]

question="What is Rabbit doing?"
embe_question=embed(model="all-minilm",input=question)

ans_chunk = cosine_similarity(embed_directory,embe_question)

system_prompt="Strictly answer the question from the following:"

for i in range(len(ans_chunk)):
    system_prompt+="\n"+str(ans_chunk[i])+"\n"

system_prompt +="If the answer is not relevant from the above paragraph then tell the user that the answer is not in the document"

response=chat(model="qwen3.5:4b",messages=[
    {'role':'system','content':system_prompt},
    {'role':'user','content':'What is Rabbit doing?'},
])

print(response.message.content)
print("#"*10)


question="What is the capital of france"
embe_question=embed(model="all-minilm",input=question)
ans_chunk = cosine_similarity(embed_directory,embe_question)
system_prompt="Strictly answer the question from the following:"

for i in range(len(ans_chunk)):
    system_prompt+="\n"+str(ans_chunk[i])+"\n"

system_prompt +="If the answer is not relevant from the above paragraph then tell the user that the answer is not in the document"


response=chat(model="qwen3.5:4b",messages=[
    {'role':'system','content':system_prompt},
    {'role':'user','content':'What is the capital of France?'},
])

print(response.message.content)

