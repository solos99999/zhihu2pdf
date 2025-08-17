#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知乎内容质量分析脚本
检查抓取的内容是否完整
"""

import os
import re
import json
from datetime import datetime
from bs4 import BeautifulSoup

def analyze_content(file_path):
    """分析单个文件的内容"""
    print(f"\n分析文件: {file_path}")
    print("=" * 60)
    
    if not os.path.exists(file_path):
        print("❌ 文件不存在")
        return
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        file_size = os.path.getsize(file_path) / 1024
        print(f"📁 文件大小: {file_size:.2f} KB")
        print(f"📝 内容长度: {len(content)} 字符")
        
        # 检查内容类型
        if "知乎内容获取失败" in content:
            print("❌ 内容类型: 错误页面")
            print("⚠️ 原因: 遇到403错误")
            return False
        
        elif "40362" in content:
            print("⚠️ 内容类型: 反爬虫限制页面")
            print("⚠️ 原因: 遇到40362错误（更高级的反爬虫机制）")
            return False
        
        elif "知乎 - 有问题，就会有答案" in content:
            print("✅ 内容类型: 知乎页面")
            
            # 解析HTML内容
            soup = BeautifulSoup(content, 'html.parser')
            
            # 提取标题
            title = soup.find('title')
            if title:
                print(f"📋 页面标题: {title.get_text().strip()}")
            
            # 提取正文内容
            content_div = soup.find('div', class_='content')
            if content_div:
                text_content = content_div.get_text().strip()
                print(f"📄 正文长度: {len(text_content)} 字符")
                
                # 检查内容是否完整
                if len(text_content) < 100:
                    print("⚠️ 内容可能不完整（正文太短）")
                    return False
                elif len(text_content) < 500:
                    print("⚠️ 内容可能部分完整（正文较短）")
                    return False
                else:
                    print("✅ 内容看起来完整")
                
                # 显示内容预览
                preview = text_content[:200] + "..." if len(text_content) > 200 else text_content
                print(f"📖 内容预览: {preview}")
                
                # 检查是否包含知乎特有的元素
                if "RichText" in content:
                    print("✅ 包含知乎RichText格式")
                if "ztext" in content:
                    print("✅ 包含知乎ztext样式")
                if "CopyrightRichText" in content:
                    print("✅ 包含知乎版权信息")
                
                return True
            else:
                print("❌ 未找到正文内容")
                return False
        
        else:
            print("❓ 内容类型: 未知")
            return False
            
    except Exception as e:
        print(f"❌ 分析失败: {e}")
        return False

def analyze_all_outputs():
    """分析所有输出文件"""
    print("=" * 60)
    print("知乎内容质量分析报告")
    print("=" * 60)
    print(f"分析时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    output_dir = "zhihu_outputs"
    if not os.path.exists(output_dir):
        print("❌ 输出目录不存在")
        return
    
    # 获取所有HTML和PDF文件
    files = []
    for file in os.listdir(output_dir):
        if file.endswith(('.html', '.pdf')):
            files.append(os.path.join(output_dir, file))
    
    if not files:
        print("❌ 没有找到输出文件")
        return
    
    print(f"\n找到 {len(files)} 个输出文件:")
    
    results = []
    for file_path in sorted(files):
        success = analyze_content(file_path)
        results.append((file_path, success))
    
    # 生成分析报告
    print("\n" + "=" * 60)
    print("分析结果汇总")
    print("=" * 60)
    
    successful_files = [f for f, s in results if s]
    failed_files = [f for f, s in results if not s]
    
    print(f"✅ 成功获取内容的文件: {len(successful_files)}")
    for file_path in successful_files:
        print(f"  - {os.path.basename(file_path)}")
    
    print(f"❌ 获取失败的文件: {len(failed_files)}")
    for file_path in failed_files:
        print(f"  - {os.path.basename(file_path)}")
    
    # 内容质量评估
    print("\n" + "=" * 60)
    print("内容质量评估")
    print("=" * 60)
    
    if successful_files:
        best_file = successful_files[0]  # 假设第一个是最好的
        print(f"🏆 最佳内容文件: {os.path.basename(best_file)}")
        
        # 详细分析最佳文件
        print("\n详细分析最佳文件:")
        analyze_content(best_file)
        
        print("\n✅ 结论: 成功获取到知乎内容")
        print("📊 内容质量: 良好")
        
    else:
        print("❌ 结论: 未能获取到完整的知乎内容")
        print("📊 内容质量: 失败")
        
        if failed_files:
            print("\n失败原因分析:")
            for file_path in failed_files:
                if "40362" in open(file_path, 'r', encoding='utf-8').read():
                    print("  - 遇到40362错误：知乎的高级反爬虫机制")
                elif "403" in open(file_path, 'r', encoding='utf-8').read():
                    print("  - 遇到403错误：访问被拒绝")
                else:
                    print("  - 其他错误")
    
    # 建议
    print("\n" + "=" * 60)
    print("改进建议")
    print("=" * 60)
    
    if successful_files:
        print("✅ 当前方法有效，建议:")
        print("1. 继续使用成功的版本")
        print("2. 优化请求频率")
        print("3. 添加更多绕过技术")
    else:
        print("❌ 需要改进，建议:")
        print("1. 使用代理服务器")
        print("2. 增加请求延迟")
        print("3. 尝试登录状态")
        print("4. 使用更真实的浏览器指纹")
        print("5. 考虑使用API方法")

def check_original_url():
    """检查原始URL的可访问性"""
    print("\n" + "=" * 60)
    print("原始URL检查")
    print("=" * 60)
    
    url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
    
    try:
        import requests
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
        
        print(f"正在检查URL: {url}")
        response = requests.get(url, headers=headers, timeout=10)
        
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ URL可正常访问")
            content = response.text
            print(f"内容长度: {len(content)} 字符")
            
            if "知乎" in content:
                print("✅ 确认是知乎页面")
            else:
                print("⚠️ 可能不是知乎页面")
                
        elif response.status_code == 403:
            print("❌ 访问被拒绝 (403)")
        elif response.status_code == 404:
            print("❌ 页面不存在 (404)")
        else:
            print(f"⚠️ 其他状态码: {response.status_code}")
            
    except Exception as e:
        print(f"❌ 检查失败: {e}")

def main():
    """主函数"""
    print("=" * 60)
    print("知乎内容质量分析工具")
    print("=" * 60)
    
    print("\n请选择分析项目:")
    print("1. 分析所有输出文件")
    print("2. 检查原始URL")
    print("3. 完整分析")
    
    choice = input("\n请输入选择 (1-3): ").strip()
    
    if choice == '1':
        analyze_all_outputs()
    elif choice == '2':
        check_original_url()
    elif choice == '3':
        analyze_all_outputs()
        check_original_url()
    else:
        print("无效选择，执行完整分析")
        analyze_all_outputs()
        check_original_url()

if __name__ == "__main__":
    main() 