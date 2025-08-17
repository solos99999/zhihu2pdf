#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
现代化爬虫框架安装脚本
安装Puppeteer和Playwright
"""

import os
import sys
import subprocess
import platform
import json
from pathlib import Path

def run_command(command, description=""):
    """运行命令"""
    print(f"正在{description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description}成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description}失败: {e}")
        print(f"错误输出: {e.stderr}")
        return False

def check_nodejs():
    """检查Node.js是否安装"""
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Node.js已安装: {result.stdout.strip()}")
            return True
        else:
            print("❌ Node.js未安装")
            return False
    except FileNotFoundError:
        print("❌ Node.js未安装")
        return False

def check_npm():
    """检查npm是否安装"""
    try:
        result = subprocess.run(['npm', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ npm已安装: {result.stdout.strip()}")
            return True
        else:
            print("❌ npm未安装")
            return False
    except FileNotFoundError:
        print("❌ npm未安装")
        return False

def install_playwright():
    """安装Playwright"""
    print("\n" + "=" * 50)
    print("安装Playwright")
    print("=" * 50)
    
    # 安装Playwright Python包
    if not run_command("pip install playwright", "安装Playwright Python包"):
        return False
    
    # 安装Playwright浏览器
    if not run_command("playwright install", "安装Playwright浏览器"):
        return False
    
    # 测试Playwright
    test_code = '''
import asyncio
from playwright.async_api import async_playwright

async def test_playwright():
    try:
        playwright = await async_playwright().start()
        browser = await playwright.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto('https://www.google.com')
        title = await page.title()
        print(f"✅ Playwright测试成功，页面标题: {title}")
        await browser.close()
        await playwright.stop()
        return True
    except Exception as e:
        print(f"❌ Playwright测试失败: {e}")
        return False

asyncio.run(test_playwright())
'''
    
    try:
        result = subprocess.run([sys.executable, '-c', test_code], 
                              capture_output=True, text=True, timeout=30)
        print(result.stdout)
        if result.returncode == 0:
            print("✅ Playwright安装和测试完成")
            return True
        else:
            print(f"❌ Playwright测试失败: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print("❌ Playwright测试超时")
        return False
    except Exception as e:
        print(f"❌ Playwright测试异常: {e}")
        return False

def install_puppeteer():
    """安装Puppeteer"""
    print("\n" + "=" * 50)
    print("安装Puppeteer")
    print("=" * 50)
    
    # 检查Node.js和npm
    if not check_nodejs():
        print("请先安装Node.js: https://nodejs.org/")
        return False
    
    if not check_npm():
        print("npm未安装，请检查Node.js安装")
        return False
    
    # 创建package.json
    package_json = {
        "name": "zhihu-puppeteer",
        "version": "1.0.0",
        "description": "知乎爬虫工具 - Puppeteer版本",
        "main": "zhihu_puppeteer.js",
        "scripts": {
            "start": "node zhihu_puppeteer.js",
            "test": "node test_puppeteer.js"
        },
        "dependencies": {
            "puppeteer": "^21.0.0"
        },
        "keywords": ["zhihu", "puppeteer", "crawler"],
        "author": "Your Name",
        "license": "MIT"
    }
    
    with open('package.json', 'w', encoding='utf-8') as f:
        json.dump(package_json, f, indent=2, ensure_ascii=False)
    
    print("✅ 创建package.json")
    
    # 安装Puppeteer
    if not run_command("npm install", "安装Puppeteer依赖"):
        return False
    
    # 创建测试脚本
    test_script = '''
const puppeteer = require('puppeteer');

async function testPuppeteer() {
    try {
        console.log('正在测试Puppeteer...');
        const browser = await puppeteer.launch({ headless: true });
        const page = await browser.newPage();
        await page.goto('https://www.google.com');
        const title = await page.title();
        console.log(`✅ Puppeteer测试成功，页面标题: ${title}`);
        await browser.close();
        return true;
    } catch (error) {
        console.error(`❌ Puppeteer测试失败: ${error.message}`);
        return false;
    }
}

testPuppeteer();
'''
    
    with open('test_puppeteer.js', 'w', encoding='utf-8') as f:
        f.write(test_script)
    
    # 测试Puppeteer
    if not run_command("node test_puppeteer.js", "测试Puppeteer"):
        return False
    
    print("✅ Puppeteer安装和测试完成")
    return True

def create_test_script():
    """创建测试脚本"""
    print("\n" + "=" * 50)
    print("创建测试脚本")
    print("=" * 50)
    
    # 创建Playwright测试脚本
    playwright_test = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Playwright测试脚本
"""

import asyncio
import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

async def test_playwright_zhihu():
    try:
        from zhihu_playwright_simple import ZhihuPlaywrightSimple
        
        print("=" * 60)
        print("Playwright知乎爬虫测试")
        print("=" * 60)
        
        url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918"
        
        converter = ZhihuPlaywrightSimple(headless=True)
        result = await converter.convert_zhihu_to_pdf(url)
        
        if result:
            print(f"✅ Playwright测试成功: {result}")
        else:
            print("❌ Playwright测试失败")
            
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
    except Exception as e:
        print(f"❌ 测试失败: {e}")

if __name__ == "__main__":
    asyncio.run(test_playwright_zhihu())
'''
    
    with open('test_playwright.py', 'w', encoding='utf-8') as f:
        f.write(playwright_test)
    
    # 创建Puppeteer测试脚本
    puppeteer_test = '''
const ZhihuPuppeteer = require('./zhihu_puppeteer.js');

async function testPuppeteerZhihu() {
    try {
        console.log('='.repeat(60));
        console.log('Puppeteer知乎爬虫测试');
        console.log('='.repeat(60));
        
        const url = 'https://www.zhihu.com/question/426658242/answer/1934767918454928096?share_code=1nNk5umiUlkyg&utm_psn=1940135929865049918';
        
        const converter = new ZhihuPuppeteer(true);
        const result = await converter.convertZhihuToPdf(url);
        
        if (result) {
            console.log(`✅ Puppeteer测试成功: ${result}`);
        } else {
            console.log('❌ Puppeteer测试失败');
        }
        
    } catch (error) {
        console.error(`❌ 测试失败: ${error.message}`);
    }
}

testPuppeteerZhihu();
'''
    
    with open('test_puppeteer_zhihu.js', 'w', encoding='utf-8') as f:
        f.write(puppeteer_test)
    
    print("✅ 测试脚本创建完成")

def main():
    """主函数"""
    print("=" * 60)
    print("现代化爬虫框架安装脚本")
    print("=" * 60)
    
    print("\n请选择要安装的框架:")
    print("1. 安装Playwright")
    print("2. 安装Puppeteer")
    print("3. 安装两个框架")
    print("4. 退出")
    
    choice = input("\n请输入选择 (1-4): ").strip()
    
    success_count = 0
    
    if choice in ['1', '3']:
        if install_playwright():
            success_count += 1
    
    if choice in ['2', '3']:
        if install_puppeteer():
            success_count += 1
    
    if choice == '4':
        print("退出安装")
        return
    
    # 创建测试脚本
    if success_count > 0:
        create_test_script()
    
    print("\n" + "=" * 60)
    print("安装结果")
    print("=" * 60)
    
    if choice in ['1', '3']:
        print("Playwright: ✅ 安装完成")
    if choice in ['2', '3']:
        print("Puppeteer: ✅ 安装完成")
    
    print("\n使用方法:")
    if choice in ['1', '3']:
        print("Playwright: python zhihu_playwright_simple.py")
        print("测试: python test_playwright.py")
    
    if choice in ['2', '3']:
        print("Puppeteer: node zhihu_puppeteer.js")
        print("测试: node test_puppeteer_zhihu.js")
    
    print("\n安装完成！")

if __name__ == "__main__":
    main() 