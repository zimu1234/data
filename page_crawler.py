from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time


def get_all_rankings():
    # 设置浏览器选项
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")  # 最大化窗口
    # options.add_argument("--headless")       # 如果不想看到浏览器界面，可以取消这行的注释

    driver = webdriver.Chrome(options=options)
    url = "https://www.shanghairanking.cn/rankings/bcur/2020"

    # 用来存储所有页面的数据
    all_data = []

    try:
        driver.get(url)
        print("正在打开网页...")

        # 显式等待表格加载
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "rk-table")))

        page_num = 1

        # --- 无限循环，直到 break ---
        while True:
            print(f"正在处理第 {page_num} 页...")

            # 1. 获取当前页面的所有行
            # 注意：每次翻页后 DOM 都会刷新，必须重新获取 rows
            rows = driver.find_elements(By.CSS_SELECTOR, "tbody tr")

            # 2. 遍历每一行提取数据
            for row in rows:
                cols = row.find_elements(By.TAG_NAME, "td")
                if len(cols) >= 5:
                    try:
                        rank = cols[0].text.strip()
                        # 名字可能包含换行符，用 replace 去掉更整洁
                        name = row.find_element(By.CLASS_NAME, "name-cn").text.strip()
                        province = cols[2].text.strip()
                        score = cols[3].text.strip()
                        category = cols[4].text.strip()

                        all_data.append({
                            "排名": rank,
                            "学校名称": name,
                            "省市": province,
                            "总分": score,
                            "类型": category,
                            "年份": 2020
                        })
                    except Exception as e:
                        # 忽略个别解析错误的行，防止程序中断
                        continue

            print(f"  -> 第 {page_num} 页提取完毕，累计数据: {len(all_data)} 条")

            # 3. 翻页逻辑（关键修改）
            try:
                # 定位“下一页”按钮
                next_btn = driver.find_element(By.CLASS_NAME, "ant-pagination-next")

                # 检查按钮是否被禁用（即是否包含 disabled 类）
                # get_attribute("class") 会返回类似 "ant-pagination-next ant-pagination-disabled" 的字符串
                if "ant-pagination-disabled" in next_btn.get_attribute("class"):
                    print("检测到“下一页”按钮不可点，已到达最后一页！")
                    break  # 跳出 while 循环

                # 如果没被禁用，点击它
                driver.execute_script("arguments[0].click();", next_btn)  # 使用 JS 点击更稳定

                # 等待页面加载（给一点缓冲时间）
                time.sleep(1.5)
                page_num += 1

            except Exception as e:
                print(f"翻页时发生错误或已无法找到下一页按钮: {e}")
                break

        # --- 保存最终结果 ---
        if all_data:
            df = pd.DataFrame(all_data)
            filename = "2020软科中国大学排名_完整版.xlsx"
            df.to_excel(filename, index=False)
            print("-" * 30)
            print(f"全部抓取完成！共 {len(all_data)} 条数据。")
            print(f"文件已保存为: {filename}")
        else:
            print("未获取到任何数据。")

    except Exception as e:
        print(f"程序运行出错: {e}")
    finally:
        driver.quit()


if __name__ == '__main__':
    get_all_rankings()