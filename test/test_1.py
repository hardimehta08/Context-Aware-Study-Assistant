import json
import sys

sys.path.insert(0,"C:/Users/DELL/OneDrive/Desktop/study/projects/Context-Aware-Study-Assistant/retirevals/")
import cosine_similarity,keyword_retireval,Hybrid_search_with_rrf


def compute_hitrate(data:dict,test:dict,r_data:list):
    d_data=dict()
    hits=0
    for i in r_data:
        d_data[i]=data[i]["text"]
    for k,d in d_data.items():
        if test["expected_phrase"].lower() in d.lower():
            hits+=1
            break
    return hits

def compute_mrr(data:dict,test:dict,r_data:list):
    d_data=dict()
    rr=[]
    sum=0
    for i,key in enumerate(r_data):
            d_data[i+1]=data[key]["text"]


    for k,v in d_data.items():
        if test["expected_phrase"].lower() in v.lower():
            rr.append(1/k)
            break
    for i in rr:
        sum+=i
    return sum

with open("index.json","r") as f:
    data=json.load(f)

with open("eval.json","r") as f:
    test_data=json.load(f)

vec_mrr=0.0
key_mrr=0.0
hy_mrr=0.0
vec_hr=0.0
key_hr=0.0
hy_hr=0.0

for i in range(len(test_data)):
    cos=dict()
    key=dict()
    
    cos=cosine_similarity.cosine_similarity(data,test_data[i]["question"])

    key=keyword_retireval.keyword_retriever(data,test_data[i]["question"])

    cos_hy_rank=Hybrid_search_with_rrf.rrf_fusion(cos)
    key_hy_rank=Hybrid_search_with_rrf.rrf_fusion(key)

    hy=Hybrid_search_with_rrf.combine_rrf(cos_hy_rank,key_hy_rank)

    l1=[]
    for h in hy:
        l1.append(h[0])

    vec_hr+=compute_hitrate(data,test_data[i],cos[:3])
    key_hr+=compute_hitrate(data,test_data[i],key[:3])
    hy_hr+=compute_hitrate(data,test_data[i],l1)

    vec_mrr+=compute_mrr(data,test_data[i],cos[:3])
    key_mrr+=compute_mrr(data,test_data[i],key[:3])
    hy_mrr+=compute_mrr(data,test_data[i],l1)



print("Hit Rate for vector search: ",(vec_hr/len(test_data)))
print("MRR for vector search: ",(vec_mrr/len(test_data)))

print("Hit Rate for keyword search: ",(key_hr/len(test_data)))
print("MRR for keyword search: ",(key_mrr/len(test_data)))

print("Hit Rate for hybrid search: ",(hy_hr/len(test_data)))
print("MRR for hybrid search: ",(hy_mrr/len(test_data)))