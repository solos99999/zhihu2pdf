#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试真实知乎页面抓取
"""

import asyncio
import os
import sys

async def test_real_zhihu_pages():
    """测试真实知乎页面"""
    
    # 一些真实的知乎URL（热门问题）
    real_urls = [
        "https://www.zhihu.com/question/19550256",  # 如何评价知乎？
        "https://www.zhihu.com/question/19550256/answer/1234567890",  # 示例回答
    ]
    
    print("=" * 60)
    print("真实知乎页面抓取测试")
    print("=" * 60)
    
    try:
        from zhihu_chrome_framework import ZhihuChromeFramework
        
        # 创建框架实例（非无头模式，方便观察）
        async with ZhihuChromeFramework(headless=False) as framework:
            print("✅ 浏览器启动成功")
            
            # 加载Cookie
            print("\n1. 加载Cookie...")
            cookie_loaded = await framework.load_cookies()
            if cookie_loaded:
                print("✅ Cookie加载成功")
            else:
                print("⚠️ 没有找到保存的Cookie")
            
            # 检查登录状态
            print("\n2. 检查登录状态...")
            is_logged_in = await framework.check_login_status()
            if is_logged_in:
                print("✅ 已登录")
            else:
                print("❌ 未登录，需要手动登录")
                print("请在浏览器中完成登录，然后按回车继续...")
                input()
                
                is_logged_in = await framework.check_login_status()
                if is_logged_in:
                    print("✅ 登录成功")
                    await framework.save_cookies()
                else:
                    print("❌ 登录失败")
                    return
            
            # 测试内容提取
            print("\n3. 开始内容提取测试...")
            
            for i, url in enumerate(real_urls, 1):
                print(f"\n--- 测试 {i}: {url} ---")
                
                try:
                    content, final_url = await framework.get_zhihu_content(url)
                    
                    if content and "知乎内容获取失败" not in content:
                        print(f"✅ 内容提取成功")
                        print(f"内容长度: {len(content)} 字符")
                        print(f"最终URL: {final_url}")
                        
                        # 保存提取的内容
                        content_file = f"zhihu_outputs/real_content_{i}_{asyncio.get_event_loop().time():.0f}.html"
                        os.makedirs(os.path.dirname(content_file), exist_ok=True)
                        
                        with open(content_file, 'w', encoding='utf-8') as f:
                            f.write(content)
                        print(f"内容已保存到: {content_file}")
                        
                    else:
                        print(f"❌ 内容提取失败")
                        print(f"错误信息: {content}")
                        
                except Exception as e:
                    print(f"❌ 测试失败: {e}")
                    import traceback
                    traceback.print_exc()
                
                # 等待一下再进行下一个测试
                await asyncio.sleep(5)
    
    except Exception as e:
        print(f"❌ 测试过程中出错: {e}")
        import traceback
        traceback.print_exc()

async def test_custom_url():
    """测试自定义URL"""
    url = input("请输入要测试的知乎URL: ").strip()
    if not url:
        print("❌ 请输入有效的URL")
        return
    
    print(f"\n开始测试URL: {url}")
    
    try:
        from zhihu_chrome_framework import ZhihuChromeFramework
        
        async with ZhihuChromeFramework(headless=False) as framework:
            print("✅ 浏览器启动成功")
            
            # 加载Cookie
            await framework.load_cookies()
            
            # 检查登录状态
            is_logged_in = await framework.check_login_status()
            if not is_logged_in:
                print("❌ 需要登录才能访问此页面")
                return
            
            # 提取内容
            content, final_url = await framework.get_zhihu_content(url)
            
            if content and "知乎内容获取失败" not in content:
                print(f"✅ 内容提取成功")
                print(f"内容长度: {len(content)} 字符")
                
                # 保存内容
                content_file = f"zhihu_outputs/custom_test_{asyncio.get_event_loop().time():.0f}.html"
                os.makedirs(os.path.dirname(content_file), exist_ok=True)
                
                with open(content_file, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"内容已保存到: {content_file}")
                
            else:
                print(f"❌ 内容提取失败: {content}")
    
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()

def main():
    """主函数"""
    print("请选择测试模式:")
    print("1. 测试预设的真实知乎页面")
    print("2. 测试自定义URL")
    
    choice = input("请输入选择 (1-2): ").strip()
    
    if choice == "1":
        asyncio.run(test_real_zhihu_pages())
    elif choice == "2":
        asyncio.run(test_custom_url())
    else:
        print("❌ 无效选择")

if __name__ == "__main__":
    main() 