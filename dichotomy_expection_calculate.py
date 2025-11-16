import math
import numpy
import json
def function_conditional(population,probability):
    temp_1 = math.floor(math.log2(population))
    q = 1-probability
    result =1
    for i in range(1,temp_1+1):
        temp_2 = 1
        for j in range(1,i+1):
            temp_2 *= 2/(1+pow(q,(population/pow(2,j-1))))
        result += temp_2
    return result
def function(population,probability):
    q = 1-probability
    result = 1+2*(1-pow(q,population))*function_conditional(population/2,probability)
    return result

population_list = range(10000,1000000,10000)
probability_list = numpy.arange(0.001, 0.1, 0.001).tolist()
init_list =[]
for item_popu in population_list:
    for item_pro in probability_list:
        init_list.append((item_popu,item_pro))
with open ('dichotomy_expection.jsonl','w',encoding='utf-8') as f:
    for item in init_list:
        population = item[0]
        probability = item[1]
        expection = function(population,probability)
        json_line = json.dumps({
            'population':population,
            'probability': round(probability,3),
            'expection':expection
        })
        f.write((json_line+'\n'))
