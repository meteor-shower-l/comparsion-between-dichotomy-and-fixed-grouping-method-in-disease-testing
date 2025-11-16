from multiprocessing import Pool
import numpy as np
import json
import os
from basic_simu import simu
from process_control import save_data, load_data

PROCESS_NUM = 2
STATE_FILE = "progress.jsonl"

def one_point(args):
    """处理单个参数点的模拟任务"""
    i, population, probability = args
    result = simu(population=population, probability=probability, group_size=10, num_simu=100)
    return (i,) + result

def save_data_batch(results):
    """批量保存数据，保证写入顺序"""
    with open(STATE_FILE, 'a', encoding='utf-8') as f:
        for result in sorted(results, key=lambda x: x[0]):  # 按索引排序保证顺序
            i, pop, prob, dichotomy_list, dorfman_list, d_mean, f_mean, d_var, f_var = result
            json_line = json.dumps({
                "index": i, "population": pop, "probability": prob,
                "dichotomy_list": dichotomy_list, "dorfman_list": dorfman_list,
                "dichotomy_mean": d_mean, "dorfman_mean": f_mean,
                "dichotomy_var": d_var, "dorfman_var": f_var
            })
            f.write(json_line + '\n')

def main():
    # 生成参数组合
    population_list = range(10000, 1000000, 10000)  
    probability_list = np.arange(0.001, 0.1, 0.001).tolist()
    
    init_list = []
    for item_popu in population_list:
        for item_pro in probability_list:
            init_list.append((item_popu, item_pro))
    
    # 获取已处理的任务索引
    processed_indices = set()
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                data = json.loads(line)
                processed_indices.add(data["index"])
    
    # 准备待处理任务[3]
    tasks = []
    for i, (popu, prob) in enumerate(init_list):
        if i not in processed_indices:  # 跳过已处理的任务
            tasks.append((i, popu, prob))
    
    if not tasks:
        print("所有任务已完成！")
        return
    
    
    # 使用多进程处理
    batch_size = 10  # 每批处理10个任务后保存
    with Pool(processes=PROCESS_NUM) as pool:
        results_batch = []
        
        # 使用imap保证结果顺序
        for result in pool.imap(one_point, tasks):
            results_batch.append(result)
            
            # 批量保存
            if len(results_batch) >= batch_size:
                save_data_batch(results_batch)
                results_batch = []
                print(f"已保存 {batch_size} 个结果")
        
        # 保存剩余结果
        if results_batch:
            save_data_batch(results_batch)
    
    print("所有任务完成！")

if __name__ == '__main__':
    main()