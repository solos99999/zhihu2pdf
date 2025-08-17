#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试特定知乎URL的抓取功能
"""

import os
import sys
from datetime import datetime

def test_zhihu_url():
    """测试特定的知乎URL"""
    # 目标URL
    target_url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
    
    print("=" * 60)
    print("知乎URL抓取测试")
    print("=" * 60)
    print(f"目标URL: {target_url}")
    print(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    try:
        # 导入增强版工具
        from zhihu_enhanced import ZhihuEnhanced
        
        print("\n1. 初始化增强版知乎工具...")
        converter = ZhihuEnhanced(use_proxy=False)
        print("✅ 工具初始化成功")
        
        print("\n2. 开始抓取知乎内容...")
        result = converter.convert_zhihu_to_pdf(target_url)
        
        if result:
            print(f"✅ 抓取成功!")
            print(f"📄 输出文件: {result}")
            
            # 检查文件大小
            if os.path.exists(result):
                file_size = os.path.getsize(result) / 1024
                print(f"📁 文件大小: {file_size:.2f} KB")
                
                # 如果是HTML文件，显示内容预览
                if result.endswith('.html'):
                    with open(result, 'r', encoding='utf-8') as f:
                        content = f.read()
                        print(f"📝 内容长度: {len(content)} 字符")
                        
                        # 检查是否包含错误信息
                        if "知乎内容获取失败" in content:
                            print("⚠️ 检测到错误页面，但工具工作正常")
                        else:
                            print("✅ 成功获取到知乎内容")
                
                # 如果是PDF文件
                elif result.endswith('.pdf'):
                    print("✅ 成功生成PDF文件")
            else:
                print("❌ 输出文件不存在")
        else:
            print("❌ 抓取失败")
            
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        print("请确保 zhihu_enhanced.py 文件存在")
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()

def test_selenium_url():
    """使用Selenium测试URL"""
    print("\n" + "=" * 60)
    print("Selenium版本测试")
    print("=" * 60)
    
    target_url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
    
    try:
        # 检查Selenium是否可用
        from selenium import webdriver
        from zhihu_selenium import ZhihuSelenium
        
        print("1. 初始化Selenium工具...")
        converter = ZhihuSelenium(headless=True)
        
        if not converter.driver:
            print("❌ Selenium初始化失败，请先安装ChromeDriver")
            return
        
        print("✅ Selenium工具初始化成功")
        
        print("\n2. 使用Selenium抓取内容...")
        result = converter.convert_zhihu_to_pdf(target_url)
        
        if result:
            print(f"✅ Selenium抓取成功!")
            print(f"📄 输出文件: {result}")
        else:
            print("❌ Selenium抓取失败")
            
        converter.close()
        
    except ImportError as e:
        print(f"❌ Selenium未安装: {e}")
        print("请运行: pip install selenium")
    except Exception as e:
        print(f"❌ Selenium测试失败: {e}")

def main():
    """主函数"""
    print("选择测试方法:")
    print("1. 增强版工具测试")
    print("2. Selenium工具测试")
    print("3. 两种方法都测试")
    
    choice = input("\n请输入选择 (1-3): ").strip()
    
    if choice == '1':
        test_zhihu_url()
    elif choice == '2':
        test_selenium_url()
    elif choice == '3':
        test_zhihu_url()
        test_selenium_url()
    else:
        print("无效选择，使用默认方法测试")
        test_zhihu_url()

if __name__ == "__main__":
    main() 