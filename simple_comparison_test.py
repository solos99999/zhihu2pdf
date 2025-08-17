#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知乎爬虫简化对比测试
"""

import os
import time
import asyncio
from datetime import datetime

async def test_all_versions():
    """测试所有版本"""
    print("=" * 60)
    print("知乎爬虫简化对比测试")
    print("=" * 60)
    
    url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
    
    results = {}
    
    # 测试增强版
    print("\n1. 测试增强版...")
    try:
        from zhihu_enhanced import ZhihuEnhanced
        start_time = time.time()
        converter = ZhihuEnhanced(use_proxy=False)
        result = converter.convert_zhihu_to_pdf(url)
        duration = time.time() - start_time
        
        if result:
            print(f"✅ 成功: {result}")
            results["增强版"] = ("成功", duration)
        else:
            print("❌ 失败")
            results["增强版"] = ("失败", duration)
    except Exception as e:
        print(f"❌ 异常: {e}")
        results["增强版"] = ("异常", 0)
    
    # 测试高级简化版
    print("\n2. 测试高级简化版...")
    try:
        from zhihu_advanced_simple import ZhihuAdvancedSimple
        start_time = time.time()
        converter = ZhihuAdvancedSimple()
        result = converter.convert_zhihu_to_pdf(url)
        duration = time.time() - start_time
        
        if result:
            print(f"✅ 成功: {result}")
            results["高级简化版"] = ("成功", duration)
        else:
            print("❌ 失败")
            results["高级简化版"] = ("失败", duration)
    except Exception as e:
        print(f"❌ 异常: {e}")
        results["高级简化版"] = ("异常", 0)
    
    # 测试Playwright版本
    print("\n3. 测试Playwright版本...")
    try:
        from zhihu_playwright_simple import ZhihuPlaywrightSimple
        start_time = time.time()
        converter = ZhihuPlaywrightSimple(headless=True)
        result = await converter.convert_zhihu_to_pdf(url)
        duration = time.time() - start_time
        
        if result:
            print(f"✅ 成功: {result}")
            results["Playwright版本"] = ("成功", duration)
        else:
            print("❌ 失败")
            results["Playwright版本"] = ("失败", duration)
    except Exception as e:
        print(f"❌ 异常: {e}")
        results["Playwright版本"] = ("异常", 0)
    
    # 输出结果
    print("\n" + "=" * 60)
    print("测试结果对比")
    print("=" * 60)
    
    for version, (status, duration) in results.items():
        duration_str = f"{duration:.2f}秒" if duration > 0 else "N/A"
        print(f"{version}: {status} ({duration_str})")
    
    # 建议
    print("\n" + "=" * 60)
    print("建议")
    print("=" * 60)
    
    successful = [v for v, (s, _) in results.items() if s == "成功"]
    if successful:
        print(f"✅ 成功的版本: {', '.join(successful)}")
        if "Playwright版本" in successful:
            print("🏆 Playwright版本表现最好，推荐使用")
        elif "高级简化版" in successful:
            print("🏆 高级简化版表现良好，推荐使用")
    else:
        print("❌ 所有版本都遇到了问题")
        print("建议使用代理或稍后重试")

if __name__ == "__main__":
    asyncio.run(test_all_versions()) 