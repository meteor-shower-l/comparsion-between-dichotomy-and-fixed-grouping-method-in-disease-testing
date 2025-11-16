# 对比二分法与固定分组法
import json
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# 读取JSONL文件
def read_jsonl_data(filename):
    populations = []
    probabilities = []
    dichotomy_means = []
    dorfman_means = []
    
    with open(filename, 'r') as file:
        for line in file:
            data = json.loads(line)
            populations.append(data['population'])
            probabilities.append(data['probability'])
            dichotomy_means.append(data['dichotomy_mean'])
            dorfman_means.append(data['dorfman_mean'])
    
    return np.array(populations), np.array(probabilities), np.array(dichotomy_means), np.array(dorfman_means)

# 将数据转换为网格格式
def create_surface_data(populations, probabilities, values):
    # 获取唯一的种群数量和概率值
    unique_pops = np.unique(populations)
    unique_probs = np.unique(probabilities)
    
    # 创建网格
    X, Y = np.meshgrid(unique_pops, unique_probs)
    Z = np.zeros_like(X, dtype=float)
    
    # 填充Z值
    for i, pop in enumerate(unique_pops):
        for j, prob in enumerate(unique_probs):
            # 查找对应的值
            mask = (populations == pop) & (probabilities == prob)
            if np.any(mask):
                Z[j, i] = values[mask][0]
            else:
                Z[j, i] = np.nan     
    return X, Y, Z

# 主程序
def main():
    # 读取数据
    populations, probabilities, dichotomy_means, dorfman_means = read_jsonl_data('simu.jsonl')
    
    # 创建网格数据
    X, Y, Z_dichotomy = create_surface_data(populations, probabilities, dichotomy_means)
    X, Y, Z_dorfman = create_surface_data(populations, probabilities, dorfman_means)
    
    # 创建三维图形
    fig = plt.figure(figsize=(14, 10))
    ax = fig.add_subplot(111, projection='3d')
    
    # 绘制二分法曲面 - 使用蓝色，设置透明度
    surf1 = ax.plot_surface(X, Y, Z_dichotomy, 
                          color='blue', alpha=1, label='Dichotomy method')
    
    # 绘制Dorfman方法曲面 - 使用红色，设置透明度
    surf2 = ax.plot_surface(X, Y, Z_dorfman, 
                          color='red', alpha=0.6, label='Dorfman method')
    
    # 设置坐标轴标签
    ax.set_xlabel('Population')
    ax.set_ylabel('Probability')
    ax.set_zlabel('Average tests count')
    
    # 设置标题
    ax.set_title('Comparsion between Dichotomy method and Dorfman method')
    
    # 手动创建图例
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='blue', alpha=0.7, label='Dichotomy method'),
        Patch(facecolor='red', alpha=0.7, label='Dorfman method')
    ]
    ax.legend(handles=legend_elements)
    
    # 设置视角以便更好地观察两个曲面
    ax.view_init(elev=30, azim=45)
    
    # 显示图形
    plt.tight_layout()
    plt.show()
    

if __name__ == "__main__":
    main()