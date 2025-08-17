#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知乎Chrome框架完整PDF生成测试
"""

import asyncio
import os
import sys
from datetime import datetime
from zhihu_chrome_framework import ZhihuChromeFramework

async def test_full_pdf_generation():
    """测试完整的PDF生成功能"""
    print("=" * 60)
    print("知乎Chrome框架 - 完整PDF生成测试")
    print("=" * 60)
    
    # 目标URL
    target_url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096"
    
    # 创建框架实例
    framework = ZhihuChromeFramework(headless=False)  # 非无头模式，方便观察
    
    try:
        print(f"目标URL: {target_url}")
        print("\n1. 启动浏览器...")
        
        # 启动浏览器
        await framework.start_browser()
        print("✅ 浏览器启动成功")
        
        print("\n2. 检查登录状态...")
        # 检查登录状态
        is_logged_in = await framework.check_login_status()
        
        if not is_logged_in:
            print("❌ 未登录，需要手动登录")
            print("请在浏览器中完成登录操作，然后按回车继续...")
            input()
            
            # 再次检查登录状态
            is_logged_in = await framework.check_login_status()
            if is_logged_in:
                print("✅ 登录成功")
            else:
                print("❌ 登录失败，但继续尝试获取内容")
        else:
            print("✅ 已登录")
        
        print("\n3. 获取知乎内容...")
        # 获取内容
        content, final_url = await framework.get_zhihu_content(target_url)
        
        if content and "知乎内容获取失败" not in content:
            print("✅ 内容获取成功")
            print(f"内容长度: {len(content)} 字符")
            
            # 提取标题
            title = await framework._extract_title()
            print(f"标题: {title}")
            
            print("\n4. 生成PDF...")
            # 生成PDF
            output_path = f"zhihu_outputs/zhihu_test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            pdf_path = await framework._generate_pdf(content, output_path)
            
            if pdf_path and os.path.exists(pdf_path):
                print("✅ PDF生成成功")
                print(f"文件路径: {pdf_path}")
                print(f"文件大小: {os.path.getsize(pdf_path)} 字节")
            else:
                print("❌ PDF生成失败")
                print("已保存为HTML文件")
        else:
            print("❌ 内容获取失败")
            print(f"获取的内容: {content[:200]}...")
            
    except Exception as e:
        print(f"❌ 测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        print("\n5. 关闭浏览器...")
        await framework.close_browser()
        print("✅ 浏览器已关闭")

if __name__ == "__main__":
    # 设置编码
    if sys.platform.startswith('win'):
        sys.stdout.reconfigure(encoding='utf-8')
    
    # 运行测试
    asyncio.run(test_full_pdf_generation()) 