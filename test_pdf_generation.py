#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试PDF生成功能
"""

import asyncio
import os
import sys
from datetime import datetime

async def test_pdf_generation():
    """测试PDF生成功能"""
    print("=" * 60)
    print("PDF生成功能测试")
    print("=" * 60)
    
    # 测试HTML内容
    test_html = """
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>PDF生成测试</title>
        <style>
            body { 
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Helvetica Neue', Helvetica, Arial, sans-serif; 
                line-height: 1.6; 
                margin: 0; 
                padding: 20px; 
                background-color: #f5f5f5;
            }
            .content { 
                max-width: 800px; 
                margin: 0 auto; 
                background-color: white;
                padding: 40px;
                border-radius: 8px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }
            .title { 
                font-size: 28px; 
                font-weight: bold; 
                margin-bottom: 30px; 
                color: #121212; 
                text-align: center;
                border-bottom: 3px solid #007bff;
                padding-bottom: 15px;
            }
            .body { 
                font-size: 16px; 
                color: #333; 
            }
            .highlight {
                background-color: #fff3cd;
                padding: 15px;
                border-left: 4px solid #ffc107;
                margin: 20px 0;
            }
            .success {
                background-color: #d4edda;
                padding: 15px;
                border-left: 4px solid #28a745;
                margin: 20px 0;
            }
            img { 
                max-width: 100%; 
                height: auto; 
                border-radius: 4px;
                margin: 10px 0;
            }
            pre { 
                background-color: #f6f8fa; 
                padding: 16px; 
                border-radius: 6px; 
                overflow-x: auto; 
                border: 1px solid #e1e4e8;
            }
            code { 
                background-color: #f6f8fa; 
                padding: 2px 4px; 
                border-radius: 3px; 
                font-family: 'Courier New', monospace;
            }
            blockquote { 
                border-left: 4px solid #007bff; 
                margin: 20px 0; 
                padding-left: 20px; 
                color: #666; 
                font-style: italic;
            }
            .footer {
                margin-top: 40px;
                padding-top: 20px;
                border-top: 1px solid #eee;
                text-align: center;
                color: #666;
                font-size: 14px;
            }
        </style>
    </head>
    <body>
        <div class="content">
            <h1 class="title">PDF生成功能测试</h1>
            <div class="body">
                <p>这是一个测试页面，用于验证Chrome浏览器的PDF生成功能是否正常工作。</p>
                
                <div class="highlight">
                    <strong>测试内容：</strong>
                    <ul>
                        <li>中文字符显示</li>
                        <li>CSS样式渲染</li>
                        <li>页面布局</li>
                        <li>字体和颜色</li>
                    </ul>
                </div>
                
                <h2>功能特性</h2>
                <p>这个PDF生成器具有以下特性：</p>
                <ol>
                    <li><strong>高质量渲染</strong>：使用Chrome浏览器引擎，确保最佳的渲染效果</li>
                    <li><strong>中文支持</strong>：完美支持中文字符和字体</li>
                    <li><strong>样式保持</strong>：保持原始HTML的样式和布局</li>
                    <li><strong>多格式支持</strong>：支持A4、Letter等多种纸张格式</li>
                </ol>
                
                <blockquote>
                    "如果能看到这个PDF文件，说明Chrome PDF生成功能工作正常！"
                </blockquote>
                
                <div class="success">
                    <strong>✅ 测试成功！</strong><br>
                    这个页面已经成功转换为PDF格式，证明PDF生成功能正常工作。
                </div>
                
                <h3>技术细节</h3>
                <p>PDF生成使用了以下技术：</p>
                <pre><code>await page.pdf({
    path: output_path,
    format: 'A4',
    margin: { top: '1in', right: '1in', bottom: '1in', left: '1in' },
    printBackground: true,
    preferCSSPageSize: true
});</code></pre>
                
                <p>生成时间：<strong>{0}</strong></p>
            </div>
            
            <div class="footer">
                <p>由知乎Chrome爬虫框架生成 | 测试时间：{0}</p>
            </div>
        </div>
    </body>
    </html>
    """.format(datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    
    try:
        # 导入Chrome框架
        from zhihu_chrome_framework import ZhihuChromeFramework
        
        # 创建框架实例
        framework = ZhihuChromeFramework(headless=True)  # 无头模式
        
        print("1. 启动Chrome浏览器...")
        await framework.start_browser()
        print("✅ 浏览器启动成功")
        
        print("\n2. 测试PDF生成...")
        output_path = f"test_pdf_output_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        
        # 生成PDF
        pdf_path = await framework._generate_pdf_with_chrome(test_html, output_path)
        
        if pdf_path and os.path.exists(pdf_path):
            print("✅ PDF生成成功！")
            print(f"文件路径: {pdf_path}")
            print(f"文件大小: {os.path.getsize(pdf_path)} 字节")
            
            # 检查文件是否可读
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
        print(f"❌ 测试过程中发生错误: {e}")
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
    # 设置编码
    if sys.platform.startswith('win'):
        sys.stdout.reconfigure(encoding='utf-8')
    
    # 运行测试
    asyncio.run(test_pdf_generation()) 