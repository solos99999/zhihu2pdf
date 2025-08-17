#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知乎内容抓取和PDF生成 - 最终演示
"""

import asyncio
import os
import sys
from datetime import datetime

async def demo_zhihu_to_pdf():
    """演示完整的知乎内容抓取和PDF生成功能"""
    print("=" * 70)
    print("知乎内容抓取和PDF生成 - 完整演示")
    print("=" * 70)
    
    # 目标URL
    target_url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096"
    
    try:
        # 导入Chrome框架
        from zhihu_chrome_framework import ZhihuChromeFramework
        
        # 创建框架实例（非无头模式，方便观察）
        framework = ZhihuChromeFramework(headless=False)
        
        print(f"🎯 目标URL: {target_url}")
        print("\n📋 功能演示步骤:")
        print("1. 启动Chrome浏览器")
        print("2. 检查登录状态")
        print("3. 抓取知乎内容")
        print("4. 生成高质量PDF")
        print("5. 验证生成结果")
        
        print("\n🚀 开始演示...")
        
        # 步骤1: 启动浏览器
        print("\n1️⃣ 启动Chrome浏览器...")
        await framework.start_browser()
        print("✅ 浏览器启动成功")
        
        # 步骤2: 检查登录状态
        print("\n2️⃣ 检查登录状态...")
        is_logged_in = await framework.check_login_status()
        
        if not is_logged_in:
            print("⚠️ 需要登录，请在浏览器中完成登录操作...")
            print("登录完成后按回车继续...")
            input()
            
            is_logged_in = await framework.check_login_status()
            if is_logged_in:
                print("✅ 登录成功")
            else:
                print("⚠️ 登录状态检查失败，但继续尝试抓取内容")
        else:
            print("✅ 已登录")
        
        # 步骤3: 抓取知乎内容
        print("\n3️⃣ 抓取知乎内容...")
        content, final_url = await framework.get_zhihu_content(target_url)
        
        if content and "知乎内容获取失败" not in content:
            print("✅ 内容抓取成功")
            
            # 提取标题
            title = await framework._extract_title()
            print(f"📝 标题: {title}")
            print(f"📊 内容长度: {len(content)} 字符")
            
            # 步骤4: 生成PDF
            print("\n4️⃣ 生成高质量PDF...")
            output_path = f"zhihu_outputs/知乎_{title}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            
            # 确保输出目录存在
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            pdf_path = await framework._generate_pdf(content, output_path)
            
            if pdf_path and os.path.exists(pdf_path):
                print("✅ PDF生成成功！")
                print(f"📁 文件路径: {pdf_path}")
                print(f"📏 文件大小: {os.path.getsize(pdf_path)} 字节 ({os.path.getsize(pdf_path)/1024:.1f} KB)")
                
                # 步骤5: 验证结果
                print("\n5️⃣ 验证生成结果...")
                
                # 检查PDF文件格式
                try:
                    with open(pdf_path, 'rb') as f:
                        header = f.read(4)
                        if header == b'%PDF':
                            print("✅ PDF文件格式正确")
                        else:
                            print("⚠️ 文件可能不是有效的PDF格式")
                except Exception as e:
                    print(f"⚠️ 无法读取PDF文件: {e}")
                
                # 显示文件信息
                print(f"\n📋 生成文件信息:")
                print(f"   - 文件名: {os.path.basename(pdf_path)}")
                print(f"   - 完整路径: {os.path.abspath(pdf_path)}")
                print(f"   - 文件大小: {os.path.getsize(pdf_path)} 字节")
                print(f"   - 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                
                print("\n🎉 演示完成！")
                print("💡 您现在可以打开生成的PDF文件查看结果")
                
            else:
                print("❌ PDF生成失败")
                print("💡 已保存为HTML文件作为备选方案")
        else:
            print("❌ 内容抓取失败")
            print(f"获取的内容: {content[:200]}...")
            
    except Exception as e:
        print(f"❌ 演示过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        print("\n🔚 关闭浏览器...")
        try:
            await framework.close_browser()
            print("✅ 浏览器已关闭")
        except:
            pass
        
        print("\n" + "=" * 70)
        print("演示结束")
        print("=" * 70)

if __name__ == "__main__":
    # 设置编码
    if sys.platform.startswith('win'):
        sys.stdout.reconfigure(encoding='utf-8')
    
    # 运行演示
    asyncio.run(demo_zhihu_to_pdf()) 