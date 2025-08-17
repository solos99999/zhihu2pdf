#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知乎爬虫综合测试脚本
比较不同版本的效果
"""

import os
import time
import asyncio
from datetime import datetime

def test_enhanced_version():
    """测试增强版知乎工具"""
    print("\n" + "=" * 50)
    print("测试增强版知乎工具 (zhihu_enhanced.py)")
    print("=" * 50)
    
    try:
        from zhihu_enhanced import ZhihuEnhanced
        
        url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
        
        print(f"测试URL: {url}")
        start_time = time.time()
        
        converter = ZhihuEnhanced(use_proxy=False)
        result = converter.convert_zhihu_to_pdf(url)
        
        end_time = time.time()
        duration = end_time - start_time
        
        if result:
            print(f"✅ 成功: {result}")
            print(f"⏱️ 耗时: {duration:.2f} 秒")
            
            # 检查文件内容
            if os.path.exists(result):
                file_size = os.path.getsize(result) / 1024
                print(f"📁 文件大小: {file_size:.2f} KB")
                
                if result.endswith('.html'):
                    with open(result, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if "知乎内容获取失败" in content:
                            print("⚠️ 结果: 遇到403错误")
                        elif "40362" in content:
                            print("⚠️ 结果: 遇到40362错误")
                        else:
                            print("✅ 结果: 成功获取内容")
            
            return True, duration
        else:
            print("❌ 失败")
            return False, duration
            
    except Exception as e:
        print(f"❌ 异常: {e}")
        return False, 0

def test_advanced_simple():
    """测试高级简化版"""
    print("\n" + "=" * 50)
    print("测试高级简化版 (zhihu_advanced_simple.py)")
    print("=" * 50)
    
    try:
        from zhihu_advanced_simple import ZhihuAdvancedSimple
        
        url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
        
        print(f"测试URL: {url}")
        start_time = time.time()
        
        converter = ZhihuAdvancedSimple()
        result = converter.convert_zhihu_to_pdf(url)
        
        end_time = time.time()
        duration = end_time - start_time
        
        if result:
            print(f"✅ 成功: {result}")
            print(f"⏱️ 耗时: {duration:.2f} 秒")
            
            if os.path.exists(result):
                file_size = os.path.getsize(result) / 1024
                print(f"📁 文件大小: {file_size:.2f} KB")
                
                if result.endswith('.html'):
                    with open(result, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if "知乎内容获取失败" in content:
                            print("⚠️ 结果: 遇到403错误")
                        elif "40362" in content:
                            print("⚠️ 结果: 遇到40362错误")
                        else:
                            print("✅ 结果: 成功获取内容")
            
            return True, duration
        else:
            print("❌ 失败")
            return False, duration
            
    except Exception as e:
        print(f"❌ 异常: {e}")
        return False, 0

async def test_playwright_version():
    """测试Playwright版本"""
    print("\n" + "=" * 50)
    print("测试Playwright版本 (zhihu_playwright_simple.py)")
    print("=" * 50)
    
    try:
        from zhihu_playwright_simple import ZhihuPlaywrightSimple
        
        url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
        
        print(f"测试URL: {url}")
        start_time = time.time()
        
        converter = ZhihuPlaywrightSimple(headless=True)
        result = await converter.convert_zhihu_to_pdf(url)
        
        end_time = time.time()
        duration = end_time - start_time
        
        if result:
            print(f"✅ 成功: {result}")
            print(f"⏱️ 耗时: {duration:.2f} 秒")
            
            if os.path.exists(result):
                file_size = os.path.getsize(result) / 1024
                print(f"📁 文件大小: {file_size:.2f} KB")
                
                if result.endswith('.html'):
                    with open(result, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if "知乎内容获取失败" in content:
                            print("⚠️ 结果: 遇到403错误")
                        elif "40362" in content:
                            print("⚠️ 结果: 遇到40362错误")
                        else:
                            print("✅ 结果: 成功获取内容")
            
            return True, duration
        else:
            print("❌ 失败")
            return False, duration
            
    except Exception as e:
        print(f"❌ 异常: {e}")
        return False, 0

def generate_comparison_report(results):
    """生成对比报告"""
    print("\n" + "=" * 60)
    print("综合测试结果对比")
    print("=" * 60)
    
    print(f"{'版本':<20} {'状态':<10} {'耗时(秒)':<12} {'文件大小(KB)':<15} {'结果':<15}")
    print("-" * 80)
    
    for version, (success, duration, file_size, result_type) in results.items():
        status = "✅ 成功" if success else "❌ 失败"
        duration_str = f"{duration:.2f}" if duration > 0 else "N/A"
        file_size_str = f"{file_size:.2f}" if file_size > 0 else "N/A"
        
        print(f"{version:<20} {status:<10} {duration_str:<12} {file_size_str:<15} {result_type:<15}")
    
    # 分析结果
    print("\n" + "=" * 60)
    print("结果分析")
    print("=" * 60)
    
    successful_versions = [v for v, (s, _, _, _) in results.items() if s]
    if successful_versions:
        print(f"✅ 成功的版本: {', '.join(successful_versions)}")
        
        # 找出最快的版本
        fastest = min([(v, d) for v, (s, d, _, _) in results.items() if s and d > 0], key=lambda x: x[1])
        print(f"⚡ 最快的版本: {fastest[0]} ({fastest[1]:.2f}秒)")
        
        # 找出绕过效果最好的版本
        best_bypass = None
        for version, (success, _, _, result_type) in results.items():
            if success and result_type == "成功获取内容":
                best_bypass = version
                break
        
        if best_bypass:
            print(f"🏆 绕过效果最好: {best_bypass}")
        else:
            print("⚠️ 所有版本都遇到了反爬虫机制")
    else:
        print("❌ 所有版本都失败了")
    
    # 建议
    print("\n" + "=" * 60)
    print("建议")
    print("=" * 60)
    
    if successful_versions:
        if "Playwright版本" in successful_versions:
            print("✅ Playwright版本表现最好，推荐使用")
        elif "高级简化版" in successful_versions:
            print("✅ 高级简化版表现良好，推荐使用")
        elif "增强版" in successful_versions:
            print("✅ 增强版可以尝试使用")
        
        print("\n进一步优化建议:")
        print("1. 使用代理服务器")
        print("2. 增加请求间隔时间")
        print("3. 使用真实的浏览器指纹")
        print("4. 尝试登录状态")
    else:
        print("❌ 所有方法都遇到问题，建议:")
        print("1. 检查网络连接")
        print("2. 使用代理服务器")
        print("3. 稍后重试")
        print("4. 考虑使用其他方法")

async def main():
    """主函数"""
    print("=" * 60)
    print("知乎爬虫综合测试")
    print("=" * 60)
    print(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    results = {}
    
    # 测试增强版
    print("\n1. 测试增强版...")
    success, duration = test_enhanced_version()
    file_size = 0
    result_type = "未知"
    
    if success:
        # 获取最新的输出文件
        output_dir = "zhihu_outputs"
        if os.path.exists(output_dir):
            files = [f for f in os.listdir(output_dir) if f.endswith('.html') or f.endswith('.pdf')]
            if files:
                latest_file = max(files, key=lambda x: os.path.getctime(os.path.join(output_dir, x)))
                file_path = os.path.join(output_dir, latest_file)
                file_size = os.path.getsize(file_path) / 1024
                
                if latest_file.endswith('.html'):
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if "知乎内容获取失败" in content:
                            result_type = "403错误"
                        elif "40362" in content:
                            result_type = "40362错误"
                        else:
                            result_type = "成功获取内容"
    
    results["增强版"] = (success, duration, file_size, result_type)
    
    # 测试高级简化版
    print("\n2. 测试高级简化版...")
    success, duration = test_advanced_simple()
    file_size = 0
    result_type = "未知"
    
    if success:
        output_dir = "zhihu_outputs"
        if os.path.exists(output_dir):
            files = [f for f in os.listdir(output_dir) if f.endswith('.html') or f.endswith('.pdf')]
            if files:
                latest_file = max(files, key=lambda x: os.path.getctime(os.path.join(output_dir, x)))
                file_path = os.path.join(output_dir, latest_file)
                file_size = os.path.getsize(file_path) / 1024
                
                if latest_file.endswith('.html'):
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if "知乎内容获取失败" in content:
                            result_type = "403错误"
                        elif "40362" in content:
                            result_type = "40362错误"
                        else:
                            result_type = "成功获取内容"
    
    results["高级简化版"] = (success, duration, file_size, result_type)
    
    # 测试Playwright版本
    print("\n3. 测试Playwright版本...")
    success, duration = await test_playwright_version()
    file_size = 0
    result_type = "未知"
    
    if success:
        output_dir = "zhihu_outputs"
        if os.path.exists(output_dir):
            files = [f for f in os.listdir(output_dir) if f.endswith('.html') or f.endswith('.pdf')]
            if files:
                latest_file = max(files, key=lambda x: os.path.getctime(os.path.join(output_dir, x)))
                file_path = os.path.join(output_dir, latest_file)
                file_size = os.path.getsize(file_path) / 1024
                
                if latest_file.endswith('.html'):
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        if "知乎内容获取失败" in content:
                            result_type = "403错误"
                        elif "40362" in content:
                            result_type = "40362错误"
                        else:
                            result_type = "成功获取内容"
    
    results["Playwright版本"] = (success, duration, file_size, result_type)
    
    # 生成对比报告
    generate_comparison_report(results)
    
    # 保存测试报告
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"comprehensive_test_report_{timestamp}.txt"
    
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write("知乎爬虫综合测试报告\n")
        f.write("=" * 50 + "\n")
        f.write(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        for version, (success, duration, file_size, result_type) in results.items():
            f.write(f"{version}: {'成功' if success else '失败'}, 耗时{duration:.2f}秒, 文件大小{file_size:.2f}KB, 结果{result_type}\n")
    
    print(f"\n测试报告已保存到: {report_file}")

if __name__ == "__main__":
    asyncio.run(main()) 