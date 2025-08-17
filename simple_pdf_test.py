#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的PDF生成测试
"""

import asyncio
import os
import sys
from datetime import datetime

async def test_simple_pdf():
    """测试简单的PDF生成"""
    print("=" * 50)
    print("简单PDF生成测试")
    print("=" * 50)
    
    # 简单的测试HTML
    test_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>PDF测试</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            h1 {{ color: #333; text-align: center; }}
            p {{ font-size: 16px; line-height: 1.6; }}
            .test {{ background-color: #f0f0f0; padding: 20px; margin: 20px 0; }}
        </style>
    </head>
    <body>
        <h1>PDF生成测试</h1>
        <p>这是一个简单的测试页面，用于验证Chrome PDF生成功能。</p>
        <div class="test">
            <h2>测试内容</h2>
            <p>如果您能看到这个PDF文件，说明PDF生成功能正常工作！</p>
            <p>生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
        <p>中文测试：这是一个中文测试段落。</p>
        <p>English test: This is an English test paragraph.</p>
    </body>
    </html>
    """
    
    try:
        # 导入Chrome框架
        from zhihu_chrome_framework import ZhihuChromeFramework
        
        # 创建框架实例
        framework = ZhihuChromeFramework(headless=True)
        
        print("1. 启动浏览器...")
        await framework.start_browser()
        print("✅ 浏览器启动成功")
        
        print("\n2. 生成PDF...")
        output_path = f"simple_test_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        
        # 生成PDF
        pdf_path = await framework._generate_pdf_with_chrome(test_html, output_path)
        
        if pdf_path and os.path.exists(pdf_path):
            print("✅ PDF生成成功！")
            print(f"文件路径: {pdf_path}")
            print(f"文件大小: {os.path.getsize(pdf_path)} 字节")
            
            # 验证PDF文件
            try:
                with open(pdf_path, 'rb') as f:
                    header = f.read(4)
                    if header == b'%PDF':
                        print("✅ PDF文件格式正确")
                    else:
                        print("⚠️ 文件可能不是有效的PDF格式")
            except Exception as e:
                print(f"⚠️ 无法读取PDF文件: {e}")
        else:
            print("❌ PDF生成失败")
            
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        print("\n3. 关闭浏览器...")
        try:
            await framework.close_browser()
            print("✅ 浏览器已关闭")
        except:
            pass

if __name__ == "__main__":
    if sys.platform.startswith('win'):
        sys.stdout.reconfigure(encoding='utf-8')
    
    asyncio.run(test_simple_pdf()) 