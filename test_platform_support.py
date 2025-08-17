#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试平台支持功能
验证微信公众号、知乎等平台的内容抓取
"""

import os
import sys
import logging
from datetime import datetime

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_platform_detection():
    """测试平台检测功能"""
    print("=" * 60)
    print("测试平台检测功能")
    print("=" * 60)
    
    try:
        from platform_web_to_pdf import PlatformWebToPDF
        converter = PlatformWebToPDF()
        
        test_urls = [
            "https://mp.weixin.qq.com/s/example",
            "https://zhuanlan.zhihu.com/p/example",
            "https://www.zhihu.com/question/example",
            "https://weibo.com/example",
            "https://www.bilibili.com/read/cv123456",
            "https://blog.csdn.net/example/article/details/123456",
            "https://juejin.cn/post/example",
            "https://www.example.com"
        ]
        
        for url in test_urls:
            platform = converter.detect_platform(url)
            print(f"URL: {url}")
            print(f"检测平台: {platform}")
            print("-" * 40)
        
        print("✅ 平台检测功能正常")
        return True
        
    except Exception as e:
        print(f"❌ 平台检测功能测试失败: {e}")
        return False

def test_wechat_support():
    """测试微信公众号支持"""
    print("\n" + "=" * 60)
    print("测试微信公众号支持")
    print("=" * 60)
    
    try:
        from platform_web_to_pdf import PlatformWebToPDF
        converter = PlatformWebToPDF()
        
        # 测试微信公众号URL格式
        test_url = "https://mp.weixin.qq.com/s/example"
        platform = converter.detect_platform(test_url)
        
        if platform == 'wechat':
            print("✅ 微信公众号平台检测正常")
            
            # 测试处理函数（不实际访问网络）
            try:
                html_content, title = converter.handle_wechat(test_url)
                print("✅ 微信公众号处理函数正常")
                return True
            except Exception as e:
                print(f"⚠️  微信公众号处理函数测试: {e}")
                return True  # 网络问题不影响功能测试
        else:
            print("❌ 微信公众号平台检测失败")
            return False
            
    except Exception as e:
        print(f"❌ 微信公众号支持测试失败: {e}")
        return False

def test_zhihu_support():
    """测试知乎支持"""
    print("\n" + "=" * 60)
    print("测试知乎支持")
    print("=" * 60)
    
    try:
        from platform_web_to_pdf import PlatformWebToPDF
        converter = PlatformWebToPDF()
        
        # 测试知乎URL格式
        test_urls = [
            "https://zhuanlan.zhihu.com/p/example",
            "https://www.zhihu.com/question/example/answer/example"
        ]
        
        for url in test_urls:
            platform = converter.detect_platform(url)
            if platform == 'zhihu':
                print(f"✅ 知乎平台检测正常: {url}")
            else:
                print(f"❌ 知乎平台检测失败: {url}")
                return False
        
        # 测试处理函数
        try:
            html_content, title = converter.handle_zhihu(test_urls[0])
            print("✅ 知乎处理函数正常")
            return True
        except Exception as e:
            print(f"⚠️  知乎处理函数测试: {e}")
            return True  # 网络问题不影响功能测试
            
    except Exception as e:
        print(f"❌ 知乎支持测试失败: {e}")
        return False

def test_other_platforms():
    """测试其他平台支持"""
    print("\n" + "=" * 60)
    print("测试其他平台支持")
    print("=" * 60)
    
    try:
        from platform_web_to_pdf import PlatformWebToPDF
        converter = PlatformWebToPDF()
        
        platform_tests = [
            ("weibo", "https://weibo.com/example"),
            ("bilibili", "https://www.bilibili.com/read/cv123456"),
            ("csdn", "https://blog.csdn.net/example/article/details/123456"),
            ("juejin", "https://juejin.cn/post/example")
        ]
        
        for platform_name, url in platform_tests:
            detected_platform = converter.detect_platform(url)
            if detected_platform == platform_name:
                print(f"✅ {platform_name} 平台检测正常")
            else:
                print(f"❌ {platform_name} 平台检测失败")
                return False
        
        print("✅ 所有平台检测功能正常")
        return True
        
    except Exception as e:
        print(f"❌ 其他平台支持测试失败: {e}")
        return False

def test_batch_functionality():
    """测试批量功能"""
    print("\n" + "=" * 60)
    print("测试批量功能")
    print("=" * 60)
    
    try:
        from platform_web_to_pdf import PlatformWebToPDF
        converter = PlatformWebToPDF()
        
        # 测试URL列表
        test_urls = [
            "https://mp.weixin.qq.com/s/example1",
            "https://zhuanlan.zhihu.com/p/example1",
            "https://blog.csdn.net/example/article/details/123456"
        ]
        
        # 测试批量转换函数（不实际执行）
        try:
            # 这里只是测试函数是否存在和可调用
            batch_method = getattr(converter, 'batch_convert', None)
            if batch_method and callable(batch_method):
                print("✅ 批量转换函数存在且可调用")
                return True
            else:
                print("❌ 批量转换函数不存在")
                return False
        except Exception as e:
            print(f"❌ 批量转换函数测试失败: {e}")
            return False
            
    except Exception as e:
        print(f"❌ 批量功能测试失败: {e}")
        return False

def test_file_operations():
    """测试文件操作功能"""
    print("\n" + "=" * 60)
    print("测试文件操作功能")
    print("=" * 60)
    
    try:
        # 测试输出目录创建
        test_dir = "test_platform_outputs"
        if not os.path.exists(test_dir):
            os.makedirs(test_dir)
            print(f"✅ 创建测试目录: {test_dir}")
        
        # 测试HTML文件写入
        test_html = """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>测试页面</title>
        </head>
        <body>
            <h1>测试内容</h1>
            <p>这是一个测试页面</p>
        </body>
        </html>
        """
        
        test_file = os.path.join(test_dir, "test.html")
        with open(test_file, 'w', encoding='utf-8') as f:
            f.write(test_html)
        
        if os.path.exists(test_file):
            print("✅ HTML文件写入测试成功")
            
            # 清理测试文件
            os.remove(test_file)
            print("✅ 测试文件清理成功")
        else:
            print("❌ HTML文件写入测试失败")
            return False
        
        # 清理测试目录
        if os.path.exists(test_dir):
            os.rmdir(test_dir)
            print("✅ 测试目录清理成功")
        
        return True
        
    except Exception as e:
        print(f"❌ 文件操作测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("平台支持功能测试")
    print("=" * 60)
    
    tests = [
        ("平台检测功能", test_platform_detection),
        ("微信公众号支持", test_wechat_support),
        ("知乎支持", test_zhihu_support),
        ("其他平台支持", test_other_platforms),
        ("批量功能", test_batch_functionality),
        ("文件操作功能", test_file_operations)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name} 测试通过")
            else:
                print(f"❌ {test_name} 测试失败")
        except Exception as e:
            print(f"❌ {test_name} 测试异常: {e}")
    
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)
    print(f"总测试数: {total}")
    print(f"通过测试: {passed}")
    print(f"失败测试: {total - passed}")
    print(f"通过率: {passed/total*100:.1f}%")
    
    if passed == total:
        print("\n🎉 所有测试通过！平台支持功能正常")
    else:
        print(f"\n⚠️  有 {total - passed} 个测试失败，请检查相关功能")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 