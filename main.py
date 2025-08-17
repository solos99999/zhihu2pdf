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
            output_path = f"zhihu_outputs/知乎_{title}_{timestamp}.pdf"
            
            # 确保输出目录存在
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            pdf_path = await framework._generate_pdf(content, output_path)
            
            if pdf_path and os.path.exists(pdf_path):
                print("✅ PDF生成成功！")
                print(f"📁 文件路径: {pdf_path}")
                print(f"📏 文件大小: {os.path.getsize(pdf_path)} 字节")
            else:
                print("❌ PDF生成失败")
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