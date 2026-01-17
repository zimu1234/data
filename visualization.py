import matplotlib

# 【强制设定】必须在导入 pyplot 之前设置，解决无弹窗环境报错问题
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文字体 (尝试多种常见中文字体)
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'SimSun', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False


def save_plot(filename):
    """辅助函数：保存并关闭图表"""
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"[图表生成] 已保存: {filename}")


def plot_top10_trend(df):
    """图1: Top 10 高校排名轨迹 (Spaghetti Plot)"""
    plt.figure(figsize=(12, 6))

    # 找出2020年排名前10的学校
    top10_2020 = df[(df['年份'] == 2020) & (df['排名_num'] <= 10)]['学校名称'].tolist()

    for school in top10_2020:
        data = df[df['学校名称'] == school].sort_values('年份')
        plt.plot(data['年份'], data['排名_num'], marker='o', label=school)

    plt.gca().invert_yaxis()
    plt.title('2020-2025 中国顶尖高校(Top 10)排名演变', fontsize=14)
    plt.xlabel('年份')
    plt.ylabel('排名')
    plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left')
    plt.grid(True, linestyle='--', alpha=0.3)
    save_plot('1_top10_trend.png')


def plot_province_distribution(df, year=2025):
    """图2: 2025年百强高校省份分布 (柱状图)"""
    plt.figure(figsize=(14, 6))

    top100 = df[(df['年份'] == year) & (df['排名_num'] <= 100)]
    prov_counts = top100['省市'].value_counts()

    # 绘制
    bars = plt.bar(prov_counts.index, prov_counts.values, color='skyblue', edgecolor='navy')
    plt.title(f'{year}年 中国百强大学(Top 100)省份分布', fontsize=14)
    plt.ylabel('上榜高校数量')
    plt.xticks(rotation=45)

    # 标数值
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2., height,
                 f'{int(height)}', ha='center', va='bottom')

    save_plot('2_province_dist.png')


def plot_type_score_avg(df):
    """图3: 不同类型高校平均总分对比 (条形图)"""
    plt.figure(figsize=(10, 6))

    # 取最新一年数据
    latest_year = df['年份'].max()
    data = df[df['年份'] == latest_year]

    # 按类型分组计算平均总分
    type_avg = data.groupby('类型')['总分'].mean().sort_values()

    plt.barh(type_avg.index, type_avg.values, color='salmon')
    plt.title(f'{latest_year}年 不同类型高校平均总分对比', fontsize=14)
    plt.xlabel('平均总分')
    plt.grid(axis='x', linestyle='--', alpha=0.5)
    save_plot('3_type_avg_score.png')


def plot_tianjin_prediction(df, school_name, trend_data):
    """图4: 天津大学专属预测分析图"""
    plt.figure(figsize=(10, 6))

    # 实际数据
    data = df[df['学校名称'] == school_name].sort_values('年份')
    plt.plot(data['年份'], data['排名_num'], 'bo-', linewidth=2, label='历史实际排名')

    # 预测数据
    t_years = [x[0] for x in trend_data]
    t_ranks = [x[1] for x in trend_data]
    plt.plot(t_years, t_ranks, 'r--', marker='x', label='多项式模型预测轨迹')

    plt.gca().invert_yaxis()
    plt.title(f'{school_name} 排名趋势与未来预测模型', fontsize=14)
    plt.xlabel('年份')
    plt.ylabel('排名 (越低越好)')
    plt.legend()
    plt.grid(True)
    save_plot('4_tianjin_prediction.png')


def plot_score_vs_rank_scatter(df):
    """图5: 总分与排名的相关性热力散点图"""
    plt.figure(figsize=(10, 6))

    latest_year = df['年份'].max()
    data = df[(df['年份'] == latest_year) & (df['排名_num'] <= 200)]  # 只看前200名，避免数据太密

    sc = plt.scatter(data['总分'], data['排名_num'],
                     c=data['总分'], cmap='viridis', alpha=0.7)

    plt.colorbar(sc, label='总分')
    plt.gca().invert_yaxis()  # 排名反转
    plt.title(f'{latest_year}年 Top 200高校 总分vs排名 关系分布', fontsize=14)
    plt.xlabel('总分')
    plt.ylabel('排名')
    plt.grid(True, linestyle=':', alpha=0.4)
    save_plot('5_score_rank_scatter.png')