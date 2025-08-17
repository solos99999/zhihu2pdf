#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
调试知乎页面结构
"""

import asyncio
import logging
from playwright.async_api import async_playwright

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

async def debug_page_structure():
    """调试页面结构"""
    test_url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        
        try:
            print("正在访问页面...")
            await page.goto(test_url, wait_until='networkidle')
            await page.wait_for_load_state('networkidle')
            
            print("\n=== 页面标题 ===")
            title = await page.title()
            print(f"页面标题: {title}")
            
            print("\n=== 页面URL ===")
            current_url = page.url
            print(f"当前URL: {current_url}")
            
            print("\n=== 查找内容元素 ===")
            
            # 尝试多种选择器
            selectors = [
                '.QuestionAnswer-content',
                '.AnswerItem-content', 
                '.ContentItem-content',
                '.Post-RichTextContainer',
                '.ArticleItem-content',
                '.RichText',
                '[data-zop-itemid]',
                '.AnswerItem',
                '.Post-RichText',
                '.ArticleItem',
                '.ContentItem',
                '.QuestionAnswer',
                '.AnswerItem',
                '.Post',
                '.Article'
            ]
            
            for selector in selectors:
                try:
                    elements = await page.query_selector_all(selector)
                    if elements:
                        print(f"✅ 找到 {len(elements)} 个元素: {selector}")
                        for i, elem in enumerate(elements[:3]):  # 只显示前3个
                            text = await elem.text_content()
                            if text:
                                print(f"  元素 {i+1} 文本长度: {len(text)}")
                                print(f"  文本预览: {text[:100]}...")
                    else:
                        print(f"❌ 未找到元素: {selector}")
                except Exception as e:
                    print(f"⚠️ 选择器 {selector} 出错: {e}")
            
            print("\n=== 页面HTML结构 ===")
            # 获取页面HTML
            html = await page.content()
            print(f"页面HTML长度: {len(html)}")
            
            # 保存HTML文件
            with open("debug_page.html", "w", encoding="utf-8") as f:
                f.write(html)
            print("HTML已保存到 debug_page.html")
            
            print("\n=== 页面截图 ===")
            await page.screenshot(path="debug_page.png", full_page=True)
            print("截图已保存到 debug_page.png")
            
            print("\n=== 检查页面是否包含特定文本 ===")
            page_text = await page.text_content('body')
            if "知乎" in page_text:
                print("✅ 页面包含'知乎'文本")
            if "问题" in page_text:
                print("✅ 页面包含'问题'文本")
            if "回答" in page_text:
                print("✅ 页面包含'回答'文本")
            
            print(f"\n页面总文本长度: {len(page_text)}")
            print(f"文本预览: {page_text[:500]}...")
            
        except Exception as e:
            print(f"调试过程中出错: {e}")
            import traceback
            traceback.print_exc()
        finally:
            await browser.close()

if __name__ == "__main__":
    asyncio.run(debug_page_structure()) 