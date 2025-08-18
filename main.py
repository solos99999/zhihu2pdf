#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知乎内容抓取与PDF生成工具 - 主程序
"""

import asyncio
import os
import sys
from datetime import datetime

async def main():
    """主函数"""
    if sys.platform.startswith('win'):
        sys.stdout.reconfigure(encoding='utf-8')
    
    print("=" * 60)
    print("知乎内容抓取与PDF生成工具")
    print("=" * 60)
    
    try:
        from zhihu_chrome_framework import ZhihuChromeFramework
        
        # 获取用户输入的URL
        url = input("请输入知乎链接: ").strip()
        if not url:
            print("❌ 请输入有效的链接")
            return
        
        # 创建框架实例
        framework = ZhihuChromeFramework(headless=False)
        
        print("\n1. 启动浏览器...")
        await framework.start_browser()
        print("✅ 浏览器启动成功")
        
        print("\n2. 检查登录状态...")
        is_logged_in = await framework.check_login_status()
        
        if not is_logged_in:
            print("⚠️ 需要登录，请在浏览器中完成登录操作...")
            input("登录完成后按回车继续...")
            
            is_logged_in = await framework.check_login_status()
            if is_logged_in:
                print("✅ 登录成功")
            else:
                print("⚠️ 登录状态检查失败，但继续尝试")
        else:
            print("✅ 已登录")
        
        print("\n3. 抓取知乎内容...")
        content, final_url = await framework.get_zhihu_content(url)
        
        if content and "知乎内容获取失败" not in content:
            print("✅ 内容抓取成功")
            
            # 提取标题
            title = await framework._extract_title()
            print(f"📝 标题: {title}")
            print(f"📊 内容长度: {len(content)} 字符")
            
            print("\n4. 生成PDF...")
            # 生成输出路径
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            
            # 清理标题中的特殊字符，限制长度
            import re
            safe_title = re.sub(r'[<>:"/\\|?*\n\r\t]', '_', title)
            safe_title = safe_title[:50]  # 限制长度
            safe_title = safe_title.strip('_')  # 移除首尾的下划线
            
            output_path = f"zhihu_outputs/知乎_{safe_title}_{timestamp}.pdf"
            
            # 确保输出目录存在
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            # 生成PDF和HTML文件
            result_path = await framework._generate_pdf(content, output_path)
            
            if result_path and os.path.exists(result_path):
                file_size = os.path.getsize(result_path)
                file_type = "PDF" if result_path.endswith('.pdf') else "HTML"
                print(f"✅ {file_type}文件生成成功！")
                print(f"📁 文件路径: {result_path}")
                print(f"📏 文件大小: {file_size / 1024:.2f} KB")
                
                # 如果生成了HTML文件，也尝试生成PDF
                if result_path.endswith('.html'):
                    print("🔄 尝试生成PDF文件...")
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
            print("❌ 内容抓取失败")
            
    except Exception as e:
        print(f"❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        print("\n5. 关闭浏览器...")
        try:
            await framework.close_browser()
            print("✅ 浏览器已关闭")
        except:
            pass

if __name__ == "__main__":
    asyncio.run(main()) 