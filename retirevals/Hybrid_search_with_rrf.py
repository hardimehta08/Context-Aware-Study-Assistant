def rrf_fusion(ranked_list:list,k=60):
    scores={}
    for key in ranked_list:
        rank=ranked_list.index(key)+1
        score=1/(k+rank)
        scores[key]=score
    scr1={k:v for k,v in sorted(scores.items())}
    return scr1

def combine_rrf(scores1:dict,scores2:dict):
    result=scores1.copy()
    for k,v in scores2.items():
        if k in result.keys():
            result[k]+=v
        else:
            result[k]=v
    return sorted(result.items(),key=lambda item: item[1],reverse=True)[:3]