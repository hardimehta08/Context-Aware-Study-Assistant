from ollama import chat,embed
import json
# from chunking import chunking_embedding
from retirevals.cosine_similarity import cosine_similarity
from retirevals.keyword_retireval import keyword_retriever,Answer
from retirevals.Hybrid_search_with_rrf import combine_rrf,rrf_fusion

# chunking_embedding()
with open("index.json","r") as f:
    data=json.load(f)

def ask(question,data):
    system_prompt="Strictly answer the question from the following:"

    keyword_chunk = keyword_retriever(data,question)
    cosine_chunk = cosine_similarity(data,e_quest)
    rrf1=rrf_fusion(keyword_chunk)
    rrf2=rrf_fusion(cosine_chunk)
    result=combine_rrf(rrf1,rrf2)
    for i in result:
        dict1=data[i[0]]
        system_prompt+="\n Text: "+dict1["text"]+"\n Source: "+dict1["source"]+"\n"
    system_prompt +="If the answer is found then include the source name with the text chunk.If found is false the return text='The answer is not in the doument' and source=null"
    response=chat(model="qwen3.5:4b",messages=[
        {'role':'system','content':system_prompt},
        {'role':'user','content':question},
        ],think=False,format=Answer.model_json_schema())
    answer=Answer.model_validate_json(response.message.content)     
    print(answer)
    print("-"*120,"\n")

ask("What is Rabbit doing?",data)
ask("What is the capital of france",data)