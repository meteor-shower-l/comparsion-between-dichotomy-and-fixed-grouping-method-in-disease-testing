import numpy as np
# 创建列表
def generate_list(n,p):
    return np.random.binomial(1, p, n)
# 二分法模拟
# 使用前缀和，避免了遍历判断是否存在1.以空间换时间
def find_all_dichotomy(given_list):
    n = len(given_list)
    if n == 0:
        return 0
    prefix_sum = np.cumsum(given_list, dtype=int)
    prefix_sum = np.concatenate([np.array([0]), prefix_sum])
    total_tests = 0
    stack = [(0, n)]
    pop = stack.pop
    append = stack.append
    while stack:
        start, end = pop()
        if start >= end:
            continue
        if prefix_sum[end] - prefix_sum[start] > 0:
            if end - start == 1:
                total_tests += 1
            else:
                total_tests += 1
                mid = (start + end) // 2
                append((mid, end))
                append((start, mid))
        else:
            total_tests += 1
    return total_tests
# 固定分组法模拟
# 使用向量化，加快运行
def find_all_dorfman(given_list,group_size):
    np_any =np.any
    np_sum =np.sum
    n = len(given_list)
    if n ==0:
        return 0
    if group_size ==1:
        return n
    if not given_list.flags['C_CONTIGUOUS']:
        given_list = np.ascontiguousarray(given_list)
    num_full_groups = n // group_size
    num_left = n % group_size
    total_tests = 0

    if num_full_groups > 0:
        full_groups = given_list[:num_full_groups * group_size].reshape(-1, group_size)
        group_results = np_any(full_groups, axis=1)  # 返回布尔数组
        total_tests += num_full_groups  # 第一阶段：所有组检测一次
        total_tests += np_sum(group_results) * group_size  # 第二阶段：阳性组内检测
    if num_left > 0:
        remainder_group = given_list[num_full_groups * group_size:]
        total_tests += 1  # 检测余数组
        if np_any(remainder_group):  # 向量化检测余数组
            total_tests +=num_left 
    return int(total_tests)
# 返回二分数据，分组数据，二分均值，分组均值，二分方差，分组方差
def simu(population,probability,group_size = 10,num_simu = 100):
    probability = round(probability,3)
    result_dichotomy_list_np =np.zeros(num_simu,dtype=int)
    result_dorfman_list_np =np.zeros(num_simu,dtype=int)
    for i in range(0,num_simu):
        test_list = generate_list(population,probability)
        result_dichotomy_list_np[i] = find_all_dichotomy(test_list)
        result_dorfman_list_np[i] = find_all_dorfman(test_list,group_size)
    dichotomy_mean = result_dichotomy_list_np.mean()
    dichotomy_var = result_dichotomy_list_np.var()
    dorfman_mean = result_dorfman_list_np.mean()
    dorfman_var = result_dorfman_list_np.var()
    result_dichotomy_list =result_dichotomy_list_np.tolist()
    result_dorfman_list = result_dorfman_list_np.tolist()
    print(f"已完成人口为{population},发病率为{probability}情况下的{num_simu}次模拟")
    return population,probability,result_dichotomy_list,result_dorfman_list,dichotomy_mean,dorfman_mean,dichotomy_var,dorfman_var