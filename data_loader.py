import pandas as pd
import os


def load_and_clean_data(filepath):
    """
    智能加载数据（兼容 Excel 和 CSV，自动处理编码）
    """
    print(f"[数据加载] 正在读取文件: {filepath}")

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"找不到文件: {filepath}")

    # 1. 读取文件
    if filepath.endswith('.xlsx') or filepath.endswith('.xls'):
        df = pd.read_excel(filepath)
    else:
        # 尝试多种编码读取 CSV
        try:
            df = pd.read_csv(filepath, encoding='utf-8')
        except UnicodeDecodeError:
            try:
                df = pd.read_csv(filepath, encoding='gbk')
            except UnicodeDecodeError:
                df = pd.read_csv(filepath, encoding='gb18030')

    # 2. 数据清洗
    # 转换排名：将 '1-10' 或 '500+' 等非数字转为 NaN，仅保留明确排名的行用于分析
    df['排名_num'] = pd.to_numeric(df['排名'], errors='coerce')

    # 转换总分
    df['总分'] = pd.to_numeric(df['总分'], errors='coerce')

    # 去除完全没有排名的行
    clean_df = df.dropna(subset=['排名_num']).copy()

    print(f"[数据加载] 成功加载 {len(clean_df)} 条有效排名数据")
    return clean_df