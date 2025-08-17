#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知乎反爬虫功能测试脚本
测试不同的反爬虫绕过方法
"""

import os
import time
import random
import logging
from datetime import datetime

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_enhanced_version():
    """测试增强版知乎工具"""
    print("\n" + "=" * 50)
    print("测试增强版知乎工具 (zhihu_enhanced.py)")
    print("=" * 50)
    
    try:
        from zhihu_enhanced import ZhihuEnhanced
        
        # 测试URL
        test_urls = [
            "https://www.zhihu.com/question/426658242/answer/1934767918454928096",
            "https://www.zhihu.com/question/123456789",
            "https://zhuanlan.zhihu.com/p/123456789"
        ]
        
        converter = ZhihuEnhanced()
        
        for i, url in enumerate(test_urls, 1):
            print(f"\n测试 {i}/{len(test_urls)}: {url}")
            try:
                result = converter.convert_zhihu_to_pdf(url)
                if result:
                    print(f"✅ 成功: {result}")
                else:
                    print("❌ 失败")
            except Exception as e:
                print(f"❌ 异常: {e}")
            
            # 延迟
            if i < len(test_urls):
                delay = random.uniform(2, 5)
                print(f"等待 {delay:.1f} 秒...")
                time.sleep(delay)
        
        return True
        
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

def test_selenium_version():
    """测试Selenium版知乎工具"""
    print("\n" + "=" * 50)
    print("测试Selenium版知乎工具 (zhihu_selenium.py)")
    print("=" * 50)
    
    try:
        from zhihu_selenium import ZhihuSelenium
        
        # 检查Selenium是否可用
        try:
            from selenium import webdriver
            SELENIUM_AVAILABLE = True
        except ImportError:
            print("❌ Selenium未安装")
            return False
        
        # 测试URL
        test_url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096"
        
        print(f"测试URL: {test_url}")
        
        # 创建转换器
        converter = ZhihuSelenium(headless=True)
        
        if not converter.driver:
            print("❌ WebDriver初始化失败")
            return False
        
        try:
            result = converter.convert_zhihu_to_pdf(test_url)
            if result:
                print(f"✅ 成功: {result}")
                success = True
            else:
                print("❌ 失败")
                success = False
        except Exception as e:
            print(f"❌ 异常: {e}")
            success = False
        finally:
            converter.close()
        
        return success
        
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        return False

def test_basic_requests():
    """测试基础requests方法"""
    print("\n" + "=" * 50)
    print("测试基础requests方法")
    print("=" * 50)
    
    import requests
    from bs4 import BeautifulSoup
    
    test_url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096"
    
    # 测试不同的User-Agent
    user_agents = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    ]
    
    for i, user_agent in enumerate(user_agents, 1):
        print(f"\n测试User-Agent {i}: {user_agent[:50]}...")
        
        headers = {
            'User-Agent': user_agent,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
        
        try:
            response = requests.get(test_url, headers=headers, timeout=30)
            print(f"状态码: {response.status_code}")
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                title = soup.find('title')
                if title:
                    print(f"✅ 成功获取标题: {title.get_text()[:50]}...")
                else:
                    print("⚠️ 未找到标题")
            else:
                print(f"❌ 请求失败: {response.status_code}")
                
        except Exception as e:
            print(f"❌ 异常: {e}")
        
        # 延迟
        if i < len(user_agents):
            delay = random.uniform(1, 3)
            print(f"等待 {delay:.1f} 秒...")
            time.sleep(delay)

def test_proxy_methods():
    """测试代理方法"""
    print("\n" + "=" * 50)
    print("测试代理方法")
    print("=" * 50)
    
    # 这里可以添加代理测试
    # 由于需要真实的代理，这里只是示例
    print("代理测试需要真实的代理服务器")
    print("可以手动配置代理进行测试")
    
    # 示例代理配置
    proxy_examples = [
        "http://proxy1.example.com:8080",
        "http://proxy2.example.com:3128",
        "socks5://proxy3.example.com:1080"
    ]
    
    print("代理配置示例:")
    for proxy in proxy_examples:
        print(f"  {proxy}")

def generate_test_report():
    """生成测试报告"""
    print("\n" + "=" * 60)
    print("知乎反爬虫功能测试报告")
    print("=" * 60)
    
    results = {}
    
    # 测试基础requests
    print("\n1. 测试基础requests方法...")
    try:
        test_basic_requests()
        results['basic_requests'] = "完成"
    except Exception as e:
        results['basic_requests'] = f"失败: {e}"
    
    # 测试增强版
    print("\n2. 测试增强版工具...")
    try:
        success = test_enhanced_version()
        results['enhanced_version'] = "成功" if success else "失败"
    except Exception as e:
        results['enhanced_version'] = f"失败: {e}"
    
    # 测试Selenium版
    print("\n3. 测试Selenium版工具...")
    try:
        success = test_selenium_version()
        results['selenium_version'] = "成功" if success else "失败"
    except Exception as e:
        results['selenium_version'] = f"失败: {e}"
    
    # 测试代理方法
    print("\n4. 测试代理方法...")
    try:
        test_proxy_methods()
        results['proxy_methods'] = "完成"
    except Exception as e:
        results['proxy_methods'] = f"失败: {e}"
    
    # 输出测试结果
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)
    
    for test_name, result in results.items():
        status = "✅" if "成功" in result or "完成" in result else "❌"
        print(f"{status} {test_name}: {result}")
    
    # 生成建议
    print("\n" + "=" * 60)
    print("建议")
    print("=" * 60)
    
    if "成功" in results.get('enhanced_version', ''):
        print("✅ 增强版工具工作正常，推荐使用")
    elif "成功" in results.get('selenium_version', ''):
        print("✅ Selenium版工具工作正常，推荐使用")
    else:
        print("❌ 所有工具都遇到问题，建议:")
        print("  1. 检查网络连接")
        print("  2. 尝试使用代理")
        print("  3. 稍后重试")
        print("  4. 检查知乎是否有新的反爬虫措施")
    
    # 保存测试报告
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"zhihu_test_report_{timestamp}.txt"
    
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write("知乎反爬虫功能测试报告\n")
        f.write("=" * 50 + "\n")
        f.write(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        for test_name, result in results.items():
            f.write(f"{test_name}: {result}\n")
    
    print(f"\n测试报告已保存到: {report_file}")

def main():
    """主函数"""
    print("=" * 60)
    print("知乎反爬虫功能测试")
    print("=" * 60)
    
    print("\n请选择测试项目:")
    print("1. 基础requests测试")
    print("2. 增强版工具测试")
    print("3. Selenium版工具测试")
    print("4. 代理方法测试")
    print("5. 完整测试报告")
    print("6. 退出")
    
    while True:
        choice = input("\n请输入选择 (1-6): ").strip()
        
        if choice == '1':
            test_basic_requests()
        elif choice == '2':
            test_enhanced_version()
        elif choice == '3':
            test_selenium_version()
        elif choice == '4':
            test_proxy_methods()
        elif choice == '5':
            generate_test_report()
        elif choice == '6':
            break
        else:
            print("无效选择，请重新输入")

if __name__ == "__main__":
    main() 