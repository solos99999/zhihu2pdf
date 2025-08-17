#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化测试脚本 - 仅测试内容获取功能
"""

import asyncio
import logging
from zhihu_chrome_framework import ZhihuChromeFramework

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

async def test_content_only():
    """仅测试内容获取功能"""
    
    test_url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
    
    print("=" * 60)
    print("简化测试 - 仅测试内容获取功能")
    print("=" * 60)
    
    try:
        async with ZhihuChromeFramework(headless=False) as framework:
            print("\n1. 浏览器启动成功")
            
            # 加载Cookie
            await framework.load_cookies()
            
            # 检查登录状态
            is_logged_in = await framework.check_login_status()
            if not is_logged_in:
                print("❌ 未登录，无法获取内容")
                return
            
            print("✅ 已登录，开始获取内容...")
            
            # 直接访问页面
            print("\n2. 直接访问目标页面...")
            await framework.page.goto(test_url, wait_until='networkidle')
            await framework.page.wait_for_load_state('networkidle')
            await framework.page.wait_for_timeout(5000)
            
            # 检查页面内容
            print("\n3. 检查页面内容...")
            page_content = await framework.page.content()
            
            if "40362" in page_content:
                print("❌ 检测到40362错误，被反爬虫拦截")
                print("页面内容预览:", page_content[:200])
                return
            elif "知乎" in page_content and len(page_content) > 1000:
                print("✅ 页面加载成功")
                print(f"页面内容长度: {len(page_content)}")
                
                # 保存页面内容
                with open("test_page_content.html", "w", encoding="utf-8") as f:
                    f.write(page_content)
                print("页面内容已保存到 test_page_content.html")
                
                # 尝试提取内容
                print("\n4. 尝试提取内容...")
                content = await framework._extract_content()
                
                if content and "知乎内容获取失败" not in content:
                    print("✅ 内容提取成功")
                    print(f"提取内容长度: {len(content)}")
                    
                    # 保存提取的内容
                    with open("test_extracted_content.html", "w", encoding="utf-8") as f:
                        f.write(content)
                    print("提取内容已保存到 test_extracted_content.html")
                else:
                    print("❌ 内容提取失败")
            else:
                print("❌ 页面内容异常")
                print("页面内容预览:", page_content[:500])
    
    except Exception as e:
        print(f"❌ 测试过程中出错: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_content_only()) 