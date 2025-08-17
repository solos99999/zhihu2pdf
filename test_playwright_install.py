#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试Chrome框架安装
"""

import asyncio
from playwright.async_api import async_playwright

async def test_playwright():
    """测试Playwright是否正常工作"""
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            await page.goto("https://www.zhihu.com")
            title = await page.title()
            await browser.close()
            print(f"✅ Playwright测试成功，页面标题: {title}")
            return True
    except Exception as e:
        print(f"❌ Playwright测试失败: {e}")
        return False

if __name__ == "__main__":
    asyncio.run(test_playwright())
