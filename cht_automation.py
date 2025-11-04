"""
CHT 行動寬頻號碼查詢自動化腳本

此腳本使用 Playwright 自動化以下流程：
1. 前往 CHT BMS 號碼查詢頁面
2. 點選「行動寬頻」連結
3. 輸入「0919」作為查詢號碼
4. 點擊查詢按鈕

使用方法：
python cht_automation.py
"""

from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        # 啟動瀏覽器（headless=False 表示顯示瀏覽器視窗，方便觀察）
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            print("開始自動化流程...")

            # 前往 CHT BMS 號碼查詢頁面
            page.goto("https://bms.cht.com.tw/mbms/NewApply/findAvailable.jsp")
            page.wait_for_load_state("networkidle")
            print("已前往號碼查詢頁面")

         
            page.wait_for_timeout(500)

            # 選擇 0919 作為查詢號碼
            select_element = page.query_selector('select[name="head4G"]')
            if select_element:
                select_element.select_option("0919")
                print("已選擇 0919 號碼")
            else:
                raise Exception("找不到號碼選擇下拉選單")

            # 點擊查詢按鈕
            page.wait_for_timeout(1000)
            submit_btn = page.query_selector('input[alt="Submit"]')
            if submit_btn:
                submit_btn.click()
                print("已點擊查詢按鈕")
            else:
                raise Exception("找不到查詢按鈕")

            # 等待查詢結果載入
            page.wait_for_load_state("networkidle")
            print("查詢完成！")

            # 檢查總頁數
            page_links = page.query_selector_all('a[href*="findAvailableRst.jsp?pageid="]')
            page_numbers = []
            for link in page_links:
                text = link.inner_text().strip()
                if text.isdigit():
                    page_numbers.append(int(text))
            total_pages = max(page_numbers) if page_numbers else 1
            print(f"總共有 {total_pages} 頁")

            # 遍歷所有頁面，每頁停留 3 秒並提取門號
            current_page = 1
            all_phone_numbers = []
            while current_page <= total_pages:
                # 提取當前頁面的門號
                phone_cells = page.query_selector_all('td[bgcolor="#FFFFFF"].number')
                page_phone_numbers = []
                for cell in phone_cells:
                    number = cell.inner_text().strip()
                    if number.isdigit() and len(number) == 10:
                        page_phone_numbers.append(number)
                        print(f"找到門號: {number}")
                all_phone_numbers.extend(page_phone_numbers)
                print(f"第 {current_page} 頁找到 {len(page_phone_numbers)} 個門號")

                if current_page < total_pages:
                    # 查找下一頁連結
                    next_links = page.query_selector_all('a[href*="findAvailableRst.jsp?pageid="]')
                    next_link = None
                    for link in next_links:
                        if ">" in link.inner_text() or "下一頁" in link.inner_text():
                            next_link = link
                            break

                    if next_link:
                        next_link.click()
                        page.wait_for_load_state("networkidle")
                        page.wait_for_timeout(100)  # 停留 3 秒
                        current_page += 1
                        print(f"已前往第 {current_page} 頁")
                    else:
                        break
                else:
                    break

            print(f"總共找到 {len(all_phone_numbers)} 個門號")

            # 將門號寫入文字檔
            filename = f"AAA0919.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                for number in all_phone_numbers:
                    f.write(number + '\n')
            print(f"門號已儲存至 {filename}")

            # 保持瀏覽器開啟 10 秒以觀察結果
            page.wait_for_timeout(10000)

        except Exception as e:
            print(f"發生錯誤：{e}")

        finally:
            #browser.close()
            print("瀏覽器已關閉")

if __name__ == "__main__":
    run()