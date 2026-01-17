import pandas as pd
import os

# 1. 配置文件名列表
# 请确保这些文件名与您本地文件夹中的文件名完全一致
file_names = [
    "2020软科中国大学排名_完整版.xlsx",
    "2021软科中国大学排名_完整版.xlsx",
    "2022软科中国大学排名_完整版.xlsx",
    "2023软科中国大学排名_完整版.xlsx",
    "2024软科中国大学排名_完整版.xlsx",
    "2025软科中国大学排名_完整版.xlsx"
]

all_data = []

print("开始处理文件...")

for file in file_names:
    if os.path.exists(file):
        try:
            # 读取 Excel 文件
            df = pd.read_excel(file)
            print(f"正在读取: {file} | 行数: {len(df)}")

            # 2. 数据清洗：修复列名错位问题
            # 检查逻辑：如果 '总分' 这一列的第一行数据不是数字（比如是 '综合'），说明表头和数据反了
            # 获取第一行数据用于检查 (如果数据为空则跳过)
            if not df.empty:
                first_row_score = str(df.iloc[0].get('总分', ''))

                # 如果 '总分' 列的值不是数字（且不是空），则交换 '总分' 和 '类型'
                # 注意：这里简单判断是否为数字，实际数据中 '综合' 显然不是数字
                if not first_row_score.replace('.', '', 1).isdigit():
                    print(f"  -> 检测到 {file} 列名错位，正在自动修复...")
                    df.rename(columns={'总分': '类型', '类型': '总分'}, inplace=True)

            # 3. 确保 '年份' 列存在
            # 如果原表中没有年份列，则根据文件名添加（假设文件名以年份开头）
            if '年份' not in df.columns:
                year = int(file[:4])  # 提取文件名的前4位作为年份
                df['年份'] = year

            all_data.append(df)

        except Exception as e:
            print(f"读取 {file} 失败: {e}")
    else:
        print(f"警告: 未找到文件 {file}，跳过。")

# 4. 合并并保存
if all_data:
    combined_df = pd.concat(all_data, ignore_index=True)

    # 整理列的顺序，使其更易读
    desired_columns = ['年份', '排名', '学校名称', '省市', '类型', '总分']
    # 只保留存在的列
    final_columns = [c for c in desired_columns if c in combined_df.columns]
    combined_df = combined_df[final_columns]

    # 按年份和排名排序
    # 注意：'排名'列可能包含 '500+' 这样的字符串，混合类型排序可能会有警告，这里主要按年份排
    combined_df.sort_values(by=['年份', '排名'], inplace=True)

    # 保存为新的 XLSX 文件
    output_filename = "软科中国大学排名_2020-2025_合并版.xlsx"
    combined_df.to_excel(output_filename, index=False)

    print("-" * 30)
    print(f"处理完成！")
    print(f"共合并了 {len(combined_df)} 条数据。")
    print(f"文件已保存为: {output_filename}")
else:
    print("未合并任何数据，请检查文件路径是否正确。")