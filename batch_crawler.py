#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知乎内容抓取与PDF生成工具 - 批量处理脚本
"""

import asyncio
import os
import sys
from datetime import datetime

async def process_url(framework, url, index, total):
    """处理单个URL"""
    print(f"\n{'='*60}")
    print(f"处理第 {index}/{total} 个URL")
    print(f"{'='*60}")
    print(f"URL: {url}")
    
    try:
        # 抓取内容
        content, final_url = await framework.get_zhihu_content(url)
        
        if content and "知乎内容获取失败" not in content:
            print("✅ 内容抓取成功")
            
            # 提取标题
            title = await framework._extract_title()
            print(f"📝 标题: {title}")
            print(f"📊 内容长度: {len(content)} 字符")
            
            # 生成PDF
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_path = f"zhihu_outputs/知乎_{title}_{timestamp}.pdf"
            
            # 确保输出目录存在
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            pdf_path = await framework._generate_pdf(content, output_path)
            
            if pdf_path and os.path.exists(pdf_path):
                print("✅ PDF生成成功！")
                print(f"📁 文件路径: {pdf_path}")
                print(f"📏 文件大小: {os.path.getsize(pdf_path)} 字节")
                return True
            else:
                print("❌ PDF生成失败")
                return False
        else:
            print("❌ 内容抓取失败")
            return False
            
    except Exception as e:
        print(f"❌ 处理过程中发生错误: {e}")
        return False

async def batch_process():
    """批量处理主函数"""
    if sys.platform.startswith('win'):
        sys.stdout.reconfigure(encoding='utf-8')
    
    print("=" * 60)
    print("知乎内容抓取与PDF生成工具 - 批量处理")
    print("=" * 60)
    
    try:
        from zhihu_chrome_framework import ZhihuChromeFramework
        
        # 获取URL列表
        print("请输入知乎链接列表（每行一个，输入空行结束）:")
        urls = []
        while True:
            url = input().strip()
            if not url:
                break
            if url.startswith('http'):
                urls.append(url)
            else:
                print(f"⚠️ 跳过无效链接: {url}")
        
        if not urls:
            print("❌ 没有输入有效的链接")
            return
        
        print(f"\n📋 共收集到 {len(urls)} 个有效链接")
        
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
        
        print(f"\n3. 开始批量处理 {len(urls)} 个链接...")
        
        # 批量处理
        results = []
        for i, url in enumerate(urls, 1):
            success = await process_url(framework, url, i, len(urls))
            results.append((url, success))
            
            # 添加延迟避免被反爬
            if i < len(urls):
                print("⏳ 等待5秒后处理下一个链接...")
                await asyncio.sleep(5)
        
        # 显示结果统计
        print(f"\n{'='*60}")
        print("批量处理结果统计")
        print(f"{'='*60}")
        
        success_count = sum(1 for _, success in results if success)
        print(f"✅ 成功: {success_count}/{len(urls)}")
        print(f"❌ 失败: {len(urls) - success_count}/{len(urls)}")
        
        print("\n详细结果:")
        for url, success in results:
            status = "✅ 成功" if success else "❌ 失败"
            print(f"{status}: {url}")
        
        print(f"\n🎉 批量处理完成！")
        print(f"📁 生成的PDF文件保存在 zhihu_outputs/ 目录中")
        
    except Exception as e:
        print(f"❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        print("\n4. 关闭浏览器...")
        try:
            await framework.close_browser()
            print("✅ 浏览器已关闭")
        except:
            pass

if __name__ == "__main__":
    asyncio.run(batch_process()) 