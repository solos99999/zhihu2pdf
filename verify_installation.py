#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
验证知乎Chrome框架安装
"""

import sys
import os

def check_python_version():
    """检查Python版本"""
    print("检查Python版本...")
    version = sys.version_info
    print(f"当前Python版本: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python版本过低，需要Python 3.7或更高版本")
        return False
    
    print("✅ Python版本符合要求")
    return True

def check_dependencies():
    """检查依赖包"""
    print("\n检查Python依赖包...")
    
    dependencies = [
        ("playwright", "Playwright浏览器自动化框架"),
        ("bs4", "HTML解析库"),  # beautifulsoup4的导入名是bs4
        ("requests", "HTTP请求库"),
        ("lxml", "XML/HTML解析器"),
    ]
    
    all_ok = True
    for package, description in dependencies:
        try:
            __import__(package)
            print(f"✅ {package} - {description}")
        except ImportError:
            print(f"❌ {package} - {description} (未安装)")
            all_ok = False
    
    # 检查weasyprint（可选，但不导入）
    try:
        import importlib.util
        spec = importlib.util.find_spec("weasyprint")
        if spec is not None:
            print("✅ weasyprint - PDF生成库 (已安装)")
        else:
            print("⚠️ weasyprint - PDF生成库 (未安装，PDF功能将不可用)")
    except:
        print("⚠️ weasyprint - PDF生成库 (检查失败，PDF功能可能不可用)")
    
    return all_ok

def check_chrome_browser():
    """检查Chrome浏览器"""
    print("\n检查Chrome浏览器...")
    
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
    ]
    
    for path in chrome_paths:
        if os.path.exists(path):
            print(f"✅ 找到Chrome浏览器: {path}")
            return True
    
    print("⚠️ 未找到Chrome浏览器，但Playwright会自动下载Chromium")
    return True

def test_playwright():
    """测试Playwright功能"""
    print("\n测试Playwright功能...")
    
    try:
        import asyncio
        from playwright.async_api import async_playwright
        
        async def test():
            async with async_playwright() as p:
                browser = await p.chromium.launch(headless=True)
                page = await browser.new_page()
                await page.goto("https://www.zhihu.com")
                title = await page.title()
                await browser.close()
                return title
        
        title = asyncio.run(test())
        print(f"✅ Playwright测试成功，页面标题: {title}")
        return True
        
    except Exception as e:
        print(f"❌ Playwright测试失败: {e}")
        return False

def test_framework():
    """测试框架功能"""
    print("\n测试框架功能...")
    
    try:
        from zhihu_chrome_framework import ZhihuChromeFramework
        print("✅ 框架导入成功")
        
        # 测试框架实例化
        framework = ZhihuChromeFramework(headless=True)
        print("✅ 框架实例化成功")
        
        return True
        
    except Exception as e:
        print(f"❌ 框架测试失败: {e}")
        return False

def main():
    """主函数"""
    print("=" * 60)
    print("知乎Chrome框架安装验证")
    print("=" * 60)
    
    checks = [
        ("Python版本检查", check_python_version),
        ("依赖包检查", check_dependencies),
        ("Chrome浏览器检查", check_chrome_browser),
        ("Playwright功能测试", test_playwright),
        ("框架功能测试", test_framework)
    ]
    
    all_passed = True
    for check_name, check_func in checks:
        try:
            result = check_func()
            if result is False:  # 明确检查False
                print(f"❌ {check_name} 失败")
                all_passed = False
            else:
                print(f"✅ {check_name} 通过")
        except Exception as e:
            print(f"❌ {check_name} 失败: {e}")
            all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✅ 所有检查通过！安装成功！")
        print("\n现在可以运行以下命令来使用框架:")
        print("python test_chrome_framework.py")
        print("python main.py")
    else:
        print("❌ 部分检查失败，请检查错误信息")
        print("\n可以尝试重新运行安装脚本:")
        print("python install_chrome_framework.py")
    print("=" * 60)

if __name__ == "__main__":
    main() 