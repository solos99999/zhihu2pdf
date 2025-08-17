#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试知乎Chrome浏览器爬虫框架
"""

import asyncio
import os
import sys
from pathlib import Path

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from zhihu_chrome_framework import ZhihuChromeFramework

async def test_chrome_framework():
    """测试Chrome框架功能"""
    
    # 测试URL
    test_url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
    
    print("=" * 60)
    print("开始测试知乎Chrome浏览器爬虫框架")
    print("=" * 60)
    
    try:
        # 创建框架实例（非无头模式，方便观察）
        async with ZhihuChromeFramework(headless=False) as framework:
            print("\n1. 浏览器启动成功")
            
            # 加载Cookie
            print("\n2. 尝试加载保存的Cookie...")
            cookie_loaded = await framework.load_cookies()
            if cookie_loaded:
                print("✅ Cookie加载成功")
            else:
                print("⚠️ 没有找到保存的Cookie")
            
            # 检查登录状态
            print("\n3. 检查登录状态...")
            is_logged_in = await framework.check_login_status()
            if is_logged_in:
                print("✅ 已登录")
            else:
                print("❌ 未登录")
                
                # 如果需要登录
                print("\n4. 开始登录流程...")
                print("请在打开的浏览器中手动完成登录")
                print("登录完成后，程序将自动检测登录状态")
                
                login_success = await framework.login()
                if login_success:
                    print("✅ 登录成功")
                else:
                    print("❌ 登录失败")
                    return
            
            # 获取内容
            print("\n5. 开始获取知乎内容...")
            content, final_url = await framework.get_zhihu_content(test_url)
            
            if content and "知乎内容获取失败" not in content:
                print("✅ 内容获取成功")
                print(f"内容长度: {len(content)} 字符")
                
                # 保存HTML内容用于检查
                html_path = "zhihu_outputs/zhihu_chrome_content.html"
                os.makedirs(os.path.dirname(html_path), exist_ok=True)
                
                with open(html_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"HTML内容已保存到: {html_path}")
                
                # 转换为PDF
                print("\n6. 转换为PDF...")
                pdf_path = await framework.convert_zhihu_to_pdf(test_url)
                
                if pdf_path and os.path.exists(pdf_path):
                    file_size = os.path.getsize(pdf_path)
                    print(f"✅ PDF生成成功: {pdf_path}")
                    print(f"PDF文件大小: {file_size / 1024:.2f} KB")
                else:
                    print("❌ PDF生成失败")
            else:
                print("❌ 内容获取失败")
                if content:
                    print(f"错误内容: {content[:200]}...")
    
    except Exception as e:
        print(f"❌ 测试过程中出错: {e}")
        import traceback
        traceback.print_exc()

async def test_login_only():
    """仅测试登录功能"""
    
    print("=" * 60)
    print("测试登录功能")
    print("=" * 60)
    
    try:
        async with ZhihuChromeFramework(headless=False) as framework:
            print("\n1. 浏览器启动成功")
            
            # 加载Cookie
            await framework.load_cookies()
            
            # 检查登录状态
            is_logged_in = await framework.check_login_status()
            if is_logged_in:
                print("✅ 已登录，无需重新登录")
                await framework.get_login_info()
            else:
                print("❌ 未登录，开始登录流程...")
                success = await framework.login()
                if success:
                    print("✅ 登录成功")
                    await framework.get_login_info()
                else:
                    print("❌ 登录失败")
    
    except Exception as e:
        print(f"❌ 登录测试出错: {e}")
        import traceback
        traceback.print_exc()

async def test_content_only():
    """仅测试内容获取功能（假设已登录）"""
    
    test_url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
    
    print("=" * 60)
    print("测试内容获取功能")
    print("=" * 60)
    
    try:
        async with ZhihuChromeFramework(headless=True) as framework:
            print("\n1. 浏览器启动成功（无头模式）")
            
            # 加载Cookie
            await framework.load_cookies()
            
            # 检查登录状态
            is_logged_in = await framework.check_login_status()
            if not is_logged_in:
                print("❌ 未登录，无法获取内容")
                return
            
            print("✅ 已登录，开始获取内容...")
            
            # 获取内容
            content, final_url = await framework.get_zhihu_content(test_url)
            
            if content and "知乎内容获取失败" not in content:
                print("✅ 内容获取成功")
                print(f"内容长度: {len(content)} 字符")
                print(f"最终URL: {final_url}")
                
                # 保存HTML内容
                html_path = "zhihu_outputs/zhihu_chrome_content_test.html"
                os.makedirs(os.path.dirname(html_path), exist_ok=True)
                
                with open(html_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"HTML内容已保存到: {html_path}")
                
                # 转换为PDF
                pdf_path = await framework.convert_zhihu_to_pdf(test_url)
                if pdf_path and os.path.exists(pdf_path):
                    file_size = os.path.getsize(pdf_path)
                    print(f"✅ PDF生成成功: {pdf_path}")
                    print(f"PDF文件大小: {file_size / 1024:.2f} KB")
                else:
                    print("❌ PDF生成失败")
            else:
                print("❌ 内容获取失败")
                if content:
                    print(f"错误内容: {content[:200]}...")
    
    except Exception as e:
        print(f"❌ 内容获取测试出错: {e}")
        import traceback
        traceback.print_exc()

def main():
    """主函数"""
    print("知乎Chrome浏览器爬虫框架测试")
    print("请选择测试模式:")
    print("1. 完整测试（包含登录和内容获取）")
    print("2. 仅测试登录功能")
    print("3. 仅测试内容获取功能（需要已登录）")
    
    try:
        choice = input("\n请输入选择 (1-3): ").strip()
        
        if choice == "1":
            asyncio.run(test_chrome_framework())
        elif choice == "2":
            asyncio.run(test_login_only())
        elif choice == "3":
            asyncio.run(test_content_only())
        else:
            print("无效选择，默认执行完整测试")
            asyncio.run(test_chrome_framework())
            
    except KeyboardInterrupt:
        print("\n测试被用户中断")
    except Exception as e:
        print(f"测试出错: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main() 