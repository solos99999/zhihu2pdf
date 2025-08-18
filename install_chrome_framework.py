#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
安装知乎Chrome浏览器爬虫框架依赖
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """运行命令并返回是否成功"""
    print(f"\n{description}...")
    print(f"执行命令: {command}")
    
    try:
        # 在Windows上使用不同的编码处理方式
        if sys.platform.startswith('win'):
            # Windows系统：使用系统默认编码，不指定encoding参数
            # 如果command是字符串，需要处理路径中的空格
            if isinstance(command, str):
                result = subprocess.run(command, shell=True, check=True, 
                                      capture_output=True, text=True)
            else:
                result = subprocess.run(command, shell=False, check=True, 
                                      capture_output=True, text=True)
        else:
            # 非Windows系统：使用UTF-8编码
            result = subprocess.run(command, shell=True, check=True, 
                                  capture_output=True, text=True, encoding='utf-8')
        
        print(f"✅ {description}成功")
        if result.stdout:
            print(f"输出: {result.stdout}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description}失败")
        print(f"错误: {e}")
        if e.stdout:
            print(f"标准输出: {e.stdout}")
        if e.stderr:
            print(f"错误输出: {e.stderr}")
        return False
    except Exception as e:
        print(f"❌ {description}出错: {e}")
        return False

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

def check_pip():
    """检查pip是否可用"""
    print("检查pip...")
    try:
        # 在Windows上使用不同的编码处理方式
        if sys.platform.startswith('win'):
            result = subprocess.run([sys.executable, "-m", "pip", "--version"], 
                                  capture_output=True, text=True, check=True)
        else:
            result = subprocess.run([sys.executable, "-m", "pip", "--version"], 
                                  capture_output=True, text=True, encoding='utf-8', check=True)
        print(f"✅ pip可用: {result.stdout.strip()}")
        return True
    except Exception as e:
        print(f"❌ pip不可用: {e}")
        return False

def install_python_packages():
    """安装Python包"""
    packages = [
        "playwright",
        "beautifulsoup4",
        "requests",
        "lxml",
        "weasyprint"
    ]
    
    print("\n安装Python包...")
    for package in packages:
        # 使用列表形式传递命令，避免路径空格问题
        command = [sys.executable, "-m", "pip", "install", package]
        if not run_command(command, f"安装{package}"):
            return False
    
    return True

#def install_playwright_browsers():
#    """安装Playwright浏览器"""
#    return run_command("playwright install", "安装Playwright浏览器")

def check_chrome():
    """检查Chrome浏览器"""
    print("检查Chrome浏览器...")
    
    system = platform.system().lower()
    
    if system == "windows":
        chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
        ]
    elif system == "darwin":  # macOS
        chrome_paths = [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        ]
    else:  # Linux
        chrome_paths = [
            "/usr/bin/google-chrome",
            "/usr/bin/google-chrome-stable",
            "/usr/bin/chromium-browser"
        ]
    
    for path in chrome_paths:
        if os.path.exists(path):
            print(f"✅ 找到Chrome浏览器: {path}")
            return True
    
    print("❌ 未找到Chrome浏览器")
    print("请安装Chrome浏览器:")
    print("- Windows: https://www.google.com/chrome/")
    print("- macOS: https://www.google.com/chrome/")
    print("- Linux: sudo apt-get install google-chrome-stable")
    return False

def create_test_script():
    """创建测试脚本"""
    test_script = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试Chrome框架安装
"""

import asyncio
import sys
from playwright.async_api import async_playwright

async def test_playwright():
    """测试Playwright是否正常工作"""
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            await page.goto("https://www.zhihu.com")
            title = await page.title()
            await browser.close()
            print(f"[SUCCESS] Playwright测试成功，页面标题: {title}")
            return True
    except Exception as e:
        print(f"[ERROR] Playwright测试失败: {e}")
        return False

if __name__ == "__main__":
    # 设置控制台编码为UTF-8
    if sys.platform.startswith('win'):
        import os
        os.environ['PYTHONIOENCODING'] = 'utf-8'
    
    asyncio.run(test_playwright())
'''
    
    try:
        with open("test_playwright_install.py", "w", encoding="utf-8") as f:
            f.write(test_script)
        print("✅ 测试脚本创建成功: test_playwright_install.py")
        return True
    except Exception as e:
        print(f"❌ 创建测试脚本失败: {e}")
        return False

def run_installation_test():
    """运行安装测试"""
    print("\n运行安装测试...")
    # 使用列表形式传递命令，避免路径空格问题
    command = [sys.executable, "test_playwright_install.py"]
    return run_command(command, "测试Playwright安装")

def main():
    """主安装函数"""
    print("=" * 60)
    print("知乎Chrome浏览器爬虫框架依赖安装")
    print("=" * 60)
    
    # 检查Python版本
    if not check_python_version():
        return False
    
    # 检查pip
    if not check_pip():
        return False
    
    # 安装Python包
    if not install_python_packages():
        return False
    
    # 安装Playwright浏览器
   # if not install_playwright_browsers():
   #     return False
    
    # 检查Chrome浏览器
    if not check_chrome():
        print("⚠️ Chrome浏览器未找到，但Playwright会自动下载Chromium")
    
    # 创建测试脚本
    if not create_test_script():
        return False
    
    # 运行安装测试
    if not run_installation_test():
        return False
    
    print("\n" + "=" * 60)
    print("✅ 安装完成！")
    print("=" * 60)
    print("现在可以运行以下命令来测试:")
    print("python test_chrome_framework.py")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        if not success:
            print("\n❌ 安装过程中出现问题，请检查错误信息")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n安装被用户中断")
        sys.exit(1)
    except Exception as e:
        print(f"\n安装过程中出现未知错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1) 