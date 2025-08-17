#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
终极版知乎爬虫测试
"""

import asyncio
import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

async def test_ultimate_zhihu():
    try:
        from zhihu_ultimate import ZhihuUltimate
        
        print("=" * 60)
        print("终极版知乎爬虫测试")
        print("=" * 60)
        
        url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
        
        print(f"测试URL: {url}")
        print("正在初始化终极版爬虫...")
        
        # 使用非无头模式以便观察
        converter = ZhihuUltimate(headless=False)
        print("开始抓取知乎内容...")
        
        result = await converter.convert_zhihu_to_pdf(url)
        
        if result:
            print(f"✅ 终极版测试成功: {result}")
            
            # 检查文件大小
            if os.path.exists(result):
                file_size = os.path.getsize(result) / 1024
                print(f"📁 文件大小: {file_size:.2f} KB")
                
                # 如果是HTML文件，显示内容预览
                if result.endswith('.html'):
                    with open(result, 'r', encoding='utf-8') as f:
                        content = f.read()
                        print(f"📝 内容长度: {len(content)} 字符")
                        
                        # 检查是否包含错误信息
                        if "知乎内容获取失败" in content:
                            print("⚠️ 检测到错误页面")
                        elif "40362" in content:
                            print("⚠️ 检测到40362错误")
                        else:
                            print("✅ 成功获取到知乎内容")
                
                # 如果是PDF文件
                elif result.endswith('.pdf'):
                    print("✅ 成功生成PDF文件")
        else:
            print("❌ 终极版测试失败")
            
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        print("请确保 zhihu_ultimate.py 文件存在")
    except Exception as e:
        print(f"❌ 测试失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_ultimate_zhihu()) 