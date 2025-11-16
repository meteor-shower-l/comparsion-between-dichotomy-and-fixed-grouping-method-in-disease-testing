import math
import numpy
import json
def function(population,probability,size):
    return population*(1+(1/size)-pow((1-probability),size))
population_list = range(10000,1000000,10000)
probability_list = numpy.arange(0.001, 0.1, 0.001).tolist()
init_list =[]
for item_popu in population_list:
    for item_pro in probability_list:
        init_list.append((item_popu,item_pro))
with open ('dorfman_expection.jsonl','w',encoding='utf-8') as f:
    for item in init_list:
        population = item[0]
        probability = item[1]
        expection = function(population,probability,10)
        json_line = json.dumps({
            'population':population,
            'probability': round(probability,3),
            'expection':expection
        })
        f.write((json_line+'\n'))
