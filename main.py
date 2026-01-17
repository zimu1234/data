from data_loader import load_and_clean_data
import visualization as viz
import analysis as ana
import modeling as mod


def main():
    # === 1. 设置文件路径 (请修改为您实际的路径) ===
    # 使用 r'' 原始字符串，避免 Windows 路径报错
    # 假设文件名是 csv 结尾
    file_path = r'D:\PythonProject\软科中国大学排名_2020-2025_合并版.xlsx'

    try:
        # === 2. 加载数据 ===
        df = load_and_clean_data(file_path)

        # === 3. 数学建模与计算 ===
        # 计算稳定性
        volatility_df = mod.calculate_volatility(df, top_n=50)
        # 预测天津大学排名
        pred_val, trend_data = mod.predict_future_rank(df, '天津大学', 2026)

        # === 4. 输出分析报告 ===
        ana.generate_macro_report(df)
        ana.generate_tianjin_report(df, volatility_df)

        print(f"\n[模型预测] 基于多项式回归，预测 2026年 天津大学排名约为: {pred_val:.2f}")

        # === 5. 生成全方位可视化图表 ===
        print("\n正在绘制全方位图表，请稍候...")

        # 图1: Top 10 趋势
        viz.plot_top10_trend(df)

        # 图2: 省份分布
        viz.plot_province_distribution(df)

        # 图3: 类型均分
        viz.plot_type_score_avg(df)

        # 图4: 天津大学预测
        viz.plot_tianjin_prediction(df, '天津大学', trend_data)

        # 图5: 总分vs排名散点
        viz.plot_score_vs_rank_scatter(df)

        print("\n所有分析完成！请在项目文件夹下查看生成的 5 张 .png 图片。")

    except Exception as e:
        print(f"\n[严重错误] 程序运行失败: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()