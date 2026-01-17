import pandas as pd


def generate_macro_report(df):
    """生成全数据宏观报告"""
    latest_year = df['年份'].max()

    print("\n========= 全数据宏观分析报告 =========")
    print(f"1. 数据概览: 涵盖 {df['年份'].min()}-{latest_year} 年")
    print(f"2. {latest_year}年 上榜高校总数: {len(df[df['年份'] == latest_year])}")

    # 统计排名前5的省份
    top100 = df[(df['年份'] == latest_year) & (df['排名_num'] <= 100)]
    print(f"3. {latest_year}年 百强高校最多的省份 Top 5:")
    print(top100['省市'].value_counts().head(5).to_string())


def generate_tianjin_report(df, volatility_df):
    """生成天津大学专项报告"""
    name = "天津大学"
    data = df[df['学校名称'] == name]

    print(f"\n========= {name} 深度专项分析 =========")

    # 基础数据
    curr_rank = data[data['年份'] == data['年份'].max()]['排名_num'].values[0]
    best_rank = data['排名_num'].min()

    print(f"1. 当前排名({data['年份'].max()}): 第 {int(curr_rank)} 名")
    print(f"2. 历史最佳: 第 {int(best_rank)} 名")

    # 稳定性
    vol = volatility_df[volatility_df['学校名称'] == name]
    if not vol.empty:
        v_idx = vol['波动指数(Std)'].values[0]
        # 排名越靠前越难稳定，Top20内标准差<1非常稳
        status = "极其稳定" if v_idx < 1.0 else "存在波动"
        print(f"3. 排名稳定性: 标准差 {v_idx:.3f} ({status})")

    # 总分增长
    score_growth = data['总分'].max() - data['总分'].min()
    print(f"4. 硬实力增长: 总分提升了 {score_growth:.1f} 分")