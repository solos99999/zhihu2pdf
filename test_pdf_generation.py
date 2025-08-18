#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试PDF生成功能
"""

import asyncio
import os
import sys

async def test_pdf_generation():
    """测试PDF生成功能"""
    
    print("=" * 60)
    print("PDF生成功能测试")
    print("=" * 60)
    
    try:
        from zhihu_chrome_framework import ZhihuChromeFramework
        
        # 创建框架实例
        async with ZhihuChromeFramework(headless=False) as framework:
            print("✅ 浏览器启动成功")
            
            # 加载Cookie
            await framework.load_cookies()
            
            # 检查登录状态
            is_logged_in = await framework.check_login_status()
            if not is_logged_in:
                print("❌ 需要登录才能访问此页面")
                return
            
            # 测试URL
            test_url = "https://www.zhihu.com/question/19550256"
            print(f"测试URL: {test_url}")
            
            # 获取内容
            print("\n1. 获取知乎内容...")
            content, final_url = await framework.get_zhihu_content(test_url)
            
            if content and "知乎内容获取失败" not in content:
                print("✅ 内容获取成功")
                print(f"内容长度: {len(content)} 字符")
                
                # 提取标题
                title = await framework._extract_title()
                print(f"标题: {title}")
                
                # 生成文件
                print("\n2. 生成文件...")
                from datetime import datetime
                import re
                
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                safe_title = re.sub(r'[<>:"/\\|?*\n\r\t]', '_', title)[:50]
                safe_title = safe_title.strip('_')
                
                output_path = f"zhihu_outputs/test_pdf_{safe_title}_{timestamp}.pdf"
                
                # 生成PDF和HTML
                result_path = await framework._generate_pdf(content, output_path)
                
                if result_path and os.path.exists(result_path):
                    file_size = os.path.getsize(result_path)
                    file_type = "PDF" if result_path.endswith('.pdf') else "HTML"
                    print(f"✅ {file_type}文件生成成功！")
                    print(f"📁 文件路径: {result_path}")
                    print(f"📏 文件大小: {file_size / 1024:.2f} KB")
                    
                    # 如果生成了HTML文件，尝试生成PDF
                    if result_path.endswith('.html'):
                        print("\n3. 尝试生成PDF...")
                        pdf_path = await framework._generate_pdf_with_chrome(result_path, output_path)
                        if pdf_path and os.path.exists(pdf_path):
                            pdf_size = os.path.getsize(pdf_path)
                            print(f"✅ PDF文件生成成功！")
                            print(f"📁 PDF路径: {pdf_path}")
                            print(f"📏 PDF大小: {pdf_size / 1024:.2f} KB")
                        else:
                            print("⚠️ PDF生成失败，但HTML文件可用")
                else:
                    print("❌ 文件生成失败")
            else:
                print("❌ 内容获取失败")
    
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()

async def test_html_to_pdf():
    """测试HTML转PDF功能"""
    
    print("=" * 60)
    print("HTML转PDF功能测试")
    print("=" * 60)
    
    try:
        from zhihu_chrome_framework import ZhihuChromeFramework
        
        async with ZhihuChromeFramework(headless=False) as framework:
            print("✅ 浏览器启动成功")
            
            # 创建一个简单的HTML文件
            test_html = """
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="utf-8">
                <title>测试页面</title>
                <style>
                    body { font-family: 'Microsoft YaHei', Arial, sans-serif; margin: 20px; }
                    h1 { color: #2c3e50; }
                    p { line-height: 1.6; }
                </style>
            </head>
            <body>
                <h1>知乎内容测试</h1>
                <p>这是一个测试页面，用于验证PDF生成功能。</p>
                <p>如果这个页面能够成功转换为PDF，说明PDF生成功能正常工作。</p>
                <h2>功能特点：</h2>
                <ul>
                    <li>支持中文显示</li>
                    <li>支持样式渲染</li>
                    <li>支持图片显示</li>
                    <li>支持表格显示</li>
                </ul>
            </body>
            </html>
            """
            
            # 保存测试HTML文件
            test_html_path = "zhihu_outputs/test_page.html"
            os.makedirs(os.path.dirname(test_html_path), exist_ok=True)
            with open(test_html_path, 'w', encoding='utf-8') as f:
                f.write(test_html)
            
            print(f"✅ 测试HTML文件已创建: {test_html_path}")
            
            # 转换为PDF
            pdf_path = "zhihu_outputs/test_page.pdf"
            result = await framework._generate_pdf_with_chrome(test_html_path, pdf_path)
            
            if result and os.path.exists(result):
                file_size = os.path.getsize(result)
                print(f"✅ PDF生成成功！")
                print(f"📁 PDF路径: {result}")
                print(f"📏 PDF大小: {file_size / 1024:.2f} KB")
            else:
                print("❌ PDF生成失败")
    
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()

def main():
    """主函数"""
    print("请选择测试模式:")
    print("1. 测试完整PDF生成流程")
    print("2. 测试HTML转PDF功能")
    
    choice = input("请输入选择 (1-2): ").strip()
    
    if choice == "1":
        asyncio.run(test_pdf_generation())
    elif choice == "2":
        asyncio.run(test_html_to_pdf())
    else:
        print("❌ 无效选择")

if __name__ == "__main__":
    main() 