from basic_simu import simu
from process_control import save_data,load_data
import numpy

def one_point(num,given_population,given_probability):
    save_data(
        num,
        *(simu(population=given_population,probability=given_probability,group_size=10,num_simu=100))
        )

population_list = range(10000,1000000,10000)
probability_list = numpy.arange(0.001, 0.1, 0.001).tolist()
init_list =[]
for item_popu in population_list:
    for item_pro in probability_list:
        init_list.append((item_popu,item_pro))

if load_data() != 0:
    for i in range(load_data()+1,len(init_list)):
        one_point(i,*init_list[i])
else:
    for i in range(0,len(init_list)):
        one_point(i,*init_list[i])