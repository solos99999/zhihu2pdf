#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知乎Chrome浏览器爬虫框架
"""

import asyncio
import os
import json
import re
from datetime import datetime
from pathlib import Path
from playwright.async_api import async_playwright, Browser, Page
from bs4 import BeautifulSoup

class ZhihuChromeFramework:
    """知乎Chrome浏览器爬虫框架"""
    
    def __init__(self, headless=True, user_data_dir=None):
        self.headless = headless
        self.user_data_dir = user_data_dir or "chrome_user_data"
        self.browser = None
        self.page = None
        self.playwright = None
        
        # 确保目录存在
        os.makedirs(self.user_data_dir, exist_ok=True)
        os.makedirs("zhihu_outputs", exist_ok=True)
    
    async def __aenter__(self):
        """异步上下文管理器入口"""
        await self.start_browser()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """异步上下文管理器出口"""
        await self.close_browser()
    
    async def start_browser(self):
        """启动浏览器"""
        try:
            self.playwright = await async_playwright().start()
            
            # 启动Chromium浏览器，添加更多反检测参数
            self.browser = await self.playwright.chromium.launch(
                headless=self.headless,
                args=[
                    '--no-sandbox',
                    '--disable-setuid-sandbox',
                    '--disable-dev-shm-usage',
                    '--disable-gpu',
                    '--disable-web-security',
                    '--disable-features=VizDisplayCompositor',
                    '--disable-blink-features=AutomationControlled',
                    '--disable-extensions',
                    '--no-first-run',
                    '--no-default-browser-check',
                    '--disable-default-apps',
                    '--disable-popup-blocking',
                    '--disable-notifications',
                    '--disable-background-timer-throttling',
                    '--disable-backgrounding-occluded-windows',
                    '--disable-renderer-backgrounding',
                    '--disable-features=TranslateUI',
                    '--disable-ipc-flooding-protection',
                    '--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
                ]
            )
            
            # 创建新页面
            self.page = await self.browser.new_page()
            
            # 设置视口大小
            await self.page.set_viewport_size({"width": 1920, "height": 1080})
            
            # 设置额外的页面属性来绕过检测
            await self.page.add_init_script("""
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined,
                });
                Object.defineProperty(navigator, 'plugins', {
                    get: () => [1, 2, 3, 4, 5],
                });
                Object.defineProperty(navigator, 'languages', {
                    get: () => ['zh-CN', 'zh', 'en'],
                });
            """)
            
            print("✅ 浏览器启动成功")
            return True
            
        except Exception as e:
            print(f"❌ 浏览器启动失败: {e}")
            return False
    
    async def close_browser(self):
        """关闭浏览器"""
        try:
            if self.page:
                await self.page.close()
            if self.browser:
                await self.browser.close()
            if self.playwright:
                await self.playwright.stop()
            print("✅ 浏览器已关闭")
        except Exception as e:
            print(f"⚠️ 关闭浏览器时出错: {e}")
    
    async def load_cookies(self):
        """加载保存的Cookie"""
        try:
            cookie_file = "zhihu_cookies.json"
            if os.path.exists(cookie_file):
                with open(cookie_file, 'r', encoding='utf-8') as f:
                    cookies = json.load(f)
                
                await self.page.context.add_cookies(cookies)
                print("✅ Cookie加载成功")
                return True
            else:
                print("⚠️ 没有找到保存的Cookie文件")
                return False
        except Exception as e:
            print(f"❌ Cookie加载失败: {e}")
            return False
    
    async def save_cookies(self):
        """保存Cookie"""
        try:
            cookies = await self.page.context.cookies()
            with open("zhihu_cookies.json", 'w', encoding='utf-8') as f:
                json.dump(cookies, f, ensure_ascii=False, indent=2)
            print("✅ Cookie保存成功")
            return True
        except Exception as e:
            print(f"❌ Cookie保存失败: {e}")
            return False
    
    async def check_login_status(self):
        """检查登录状态"""
        try:
            await self.page.goto("https://www.zhihu.com", wait_until="networkidle")
            
            # 检查是否存在登录相关元素
            login_button = await self.page.query_selector('a[href*="signin"]')
            if login_button:
                return False
            
            # 检查是否存在用户头像等登录后元素
            avatar = await self.page.query_selector('.AppHeader-profileEntry')
            if avatar:
                return True
            
            return False
            
        except Exception as e:
            print(f"❌ 登录状态检查失败: {e}")
            return False
    
    async def login(self, username=None, password=None):
        """登录功能"""
        try:
            await self.page.goto("https://www.zhihu.com/signin", wait_until="networkidle")
            
            if username and password:
                # 自动登录逻辑
                print("⚠️ 自动登录功能暂未实现，请手动登录")
                return False
            else:
                # 手动登录
                print("请在浏览器中手动完成登录操作...")
                print("登录完成后，程序将自动检测登录状态")
                
                # 等待用户登录
                while True:
                    await asyncio.sleep(2)
                    if await self.check_login_status():
                        await self.save_cookies()
                        return True
                    
                    # 检查是否还在登录页面
                    current_url = self.page.url
                    if "signin" not in current_url:
                        break
                
                return await self.check_login_status()
                
        except Exception as e:
            print(f"❌ 登录失败: {e}")
            return False
    
    async def get_zhihu_content(self, url):
        """获取知乎内容"""
        max_retries = 3
        
        for attempt in range(max_retries):
            try:
                print(f"正在访问: {url} (尝试 {attempt + 1}/{max_retries})")
                
                # 访问页面
                await self.page.goto(url, wait_until="networkidle", timeout=30000)
                
                # 等待页面加载
                await asyncio.sleep(5)
                
                # 检查是否被重定向到错误页面
                current_url = self.page.url
                if "error" in current_url.lower() or "403" in current_url.lower():
                    print(f"⚠️ 检测到错误页面重定向: {current_url}")
                    if attempt < max_retries - 1:
                        print("等待后重试...")
                        await asyncio.sleep(10)
                        continue
                    else:
                        return "知乎内容获取失败：页面访问被限制", current_url
                
                # 检查页面内容是否包含错误信息
                page_content = await self.page.content()
                if "您当前请求存在异常" in page_content or "40362" in page_content:
                    print(f"⚠️ 检测到反爬虫限制 (尝试 {attempt + 1}/{max_retries})")
                    if attempt < max_retries - 1:
                        print("等待后重试...")
                        await asyncio.sleep(15)
                        continue
                    else:
                        return "知乎内容获取失败：请求被限制，请稍后重试", current_url
                
                # 滚动页面以加载所有内容
                await self._scroll_page()
                
                # 再次获取页面内容
                content = await self.page.content()
                
                # 提取主要内容
                soup = BeautifulSoup(content, 'html.parser')
                
                # 扩展的选择器列表，包含更多可能的知乎内容选择器
                content_selectors = [
                    # 新版知乎选择器
                    '[data-zop-itemid]',  # 新版知乎内容容器
                    '.QuestionAnswer-content',
                    '.RichContent-inner',
                    '.ContentItem-content',
                    '.AnswerItem-content',
                    '.Answer-content',
                    '.Question-content',
                    '.Post-content',
                    '.Article-content',
                    '.ArticleItem-content',
                    '.Feed-content',
                    '.Card-content',
                    '.ContentItem',
                    '.Answer',
                    '.Question',
                    '.Post',
                    '.Article',
                    'article',
                    '.main-content',
                    '.content',
                    '.answer-content',
                    '.question-content',
                    '.post-content',
                    '.article-content',
                    # 更具体的选择器
                    '[class*="content"]',
                    '[class*="Content"]',
                    '[class*="answer"]',
                    '[class*="Answer"]',
                    '[class*="question"]',
                    '[class*="Question"]',
                    '[class*="post"]',
                    '[class*="Post"]',
                    '[class*="article"]',
                    '[class*="Article"]'
                ]
                
                print("正在尝试提取内容...")
                main_content = None
                used_selector = None
                
                for selector in content_selectors:
                    try:
                        elements = soup.select(selector)
                        if elements:
                            print(f"找到选择器: {selector} (找到 {len(elements)} 个元素)")
                            # 选择最长的内容元素
                            main_content = max(elements, key=lambda x: len(str(x)))
                            used_selector = selector
                            break
                    except Exception as e:
                        print(f"选择器 {selector} 出错: {e}")
                        continue
                
                if main_content:
                    print(f"✅ 成功使用选择器: {used_selector}")
                    # 清理HTML
                    cleaned_content = self._clean_html(str(main_content))
                    
                    # 保存原始HTML用于调试
                    debug_file = f"zhihu_outputs/debug_content_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
                    os.makedirs(os.path.dirname(debug_file), exist_ok=True)
                    with open(debug_file, 'w', encoding='utf-8') as f:
                        f.write(str(main_content))
                    print(f"调试文件已保存: {debug_file}")
                    
                    return cleaned_content, self.page.url
                else:
                    # 如果所有选择器都失败，尝试获取整个页面内容
                    print("⚠️ 所有选择器都失败，尝试获取整个页面内容...")
                    
                    # 保存完整页面用于调试
                    debug_file = f"zhihu_outputs/debug_full_page_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
                    os.makedirs(os.path.dirname(debug_file), exist_ok=True)
                    with open(debug_file, 'w', encoding='utf-8') as f:
                        f.write(content)
                    print(f"完整页面已保存: {debug_file}")
                    
                    # 尝试提取body内容
                    body = soup.find('body')
                    if body:
                        cleaned_content = self._clean_html(str(body))
                        return cleaned_content, self.page.url
                    else:
                        return "知乎内容获取失败：无法找到内容元素", self.page.url
                
            except Exception as e:
                print(f"❌ 内容获取失败 (尝试 {attempt + 1}/{max_retries}): {e}")
                if attempt < max_retries - 1:
                    print("等待后重试...")
                    await asyncio.sleep(10)
                else:
                    import traceback
                    traceback.print_exc()
                    return f"知乎内容获取失败: {e}", url
        
        return "知乎内容获取失败：所有重试都失败了", url
    
    async def _scroll_page(self):
        """滚动页面以加载所有内容"""
        try:
            print("开始滚动页面以加载所有内容...")
            
            # 获取页面高度
            page_height = await self.page.evaluate("document.body.scrollHeight")
            print(f"页面总高度: {page_height}px")
            
            # 分步滚动，确保所有懒加载内容都被触发
            scroll_steps = 5
            step_size = page_height // scroll_steps
            
            for i in range(scroll_steps + 1):
                scroll_position = i * step_size
                await self.page.evaluate(f"window.scrollTo(0, {scroll_position})")
                await asyncio.sleep(1)
                print(f"滚动到位置: {scroll_position}px")
            
            # 滚动到底部
            await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            await asyncio.sleep(2)
            
            # 滚动到顶部
            await self.page.evaluate("window.scrollTo(0, 0)")
            await asyncio.sleep(1)
            
            # 再次滚动到底部
            await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            await asyncio.sleep(2)
            
            # 等待可能的动态内容加载
            await asyncio.sleep(3)
            
            print("页面滚动完成")
            
        except Exception as e:
            print(f"⚠️ 页面滚动失败: {e}")
            # 即使滚动失败，也继续执行
            pass
    
    def _clean_html(self, html_content):
        """清理HTML内容"""
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            
            # 移除脚本和样式
            for script in soup(["script", "style"]):
                script.decompose()
            
            # 移除不必要的属性
            for tag in soup.find_all(True):
                # 保留一些有用的属性
                allowed_attrs = ['href', 'src', 'alt', 'title']
                attrs = dict(tag.attrs)
                for attr in attrs:
                    if attr not in allowed_attrs:
                        del tag[attr]
            
            return str(soup)
            
        except Exception as e:
            print(f"⚠️ HTML清理失败: {e}")
            return html_content
    
    async def _extract_title(self):
        """提取页面标题"""
        try:
            title = await self.page.title()
            return title.replace(" - 知乎", "").replace("知乎 - ", "")
        except:
            return "知乎内容"
    
    async def _generate_pdf(self, html_content, output_path):
        """生成PDF文件和HTML文件"""
        try:
            # 创建完整的HTML文档
            full_html = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="utf-8">
                <title>知乎内容</title>
                <style>
                    body {{ 
                        font-family: 'Microsoft YaHei', 'SimSun', Arial, sans-serif; 
                        margin: 20px; 
                        line-height: 1.6;
                        color: #333;
                    }}
                    img {{ 
                        max-width: 100%; 
                        height: auto; 
                        display: block;
                        margin: 10px 0;
                    }}
                    pre {{ 
                        background-color: #f5f5f5; 
                        padding: 15px; 
                        border-radius: 5px; 
                        overflow-x: auto;
                        border-left: 4px solid #007acc;
                    }}
                    code {{ 
                        background-color: #f5f5f5; 
                        padding: 2px 6px; 
                        border-radius: 3px; 
                        font-family: 'Consolas', 'Monaco', monospace;
                    }}
                    h1, h2, h3, h4, h5, h6 {{
                        color: #2c3e50;
                        margin-top: 20px;
                        margin-bottom: 10px;
                    }}
                    p {{ 
                        margin-bottom: 15px; 
                    }}
                    blockquote {{ 
                        border-left: 4px solid #3498db; 
                        margin: 20px 0; 
                        padding: 10px 20px; 
                        background-color: #f8f9fa; 
                    }}
                    table {{
                        border-collapse: collapse;
                        width: 100%;
                        margin: 15px 0;
                    }}
                    th, td {{
                        border: 1px solid #ddd;
                        padding: 8px;
                        text-align: left;
                    }}
                    th {{
                        background-color: #f2f2f2;
                    }}
                    @media print {{
                        body {{ margin: 0; }}
                        img {{ page-break-inside: avoid; }}
                        pre, blockquote {{ page-break-inside: avoid; }}
                    }}
                </style>
            </head>
            <body>
                {html_content}
            </body>
            </html>
            """
            
            # 保存HTML文件
            html_path = output_path.replace('.pdf', '.html')
            os.makedirs(os.path.dirname(html_path), exist_ok=True)
            with open(html_path, 'w', encoding='utf-8') as f:
                f.write(full_html)
            
            print(f"✅ HTML文件已保存: {html_path}")
            
            # 尝试生成PDF
            pdf_path = await self._generate_pdf_with_chrome(html_path, output_path)
            
            if pdf_path and os.path.exists(pdf_path):
                print(f"✅ PDF文件已生成: {pdf_path}")
                return pdf_path
            else:
                print(f"⚠️ PDF生成失败，但HTML文件已保存: {html_path}")
                return html_path
            
        except Exception as e:
            print(f"❌ 文件生成失败: {e}")
            return None
    
    async def _generate_pdf_with_chrome(self, html_path, output_path):
        """使用Chrome浏览器生成PDF"""
        try:
            # 创建新的页面来加载HTML文件
            page = await self.browser.new_page()
            
            # 加载HTML文件
            file_url = f"file:///{os.path.abspath(html_path).replace(os.sep, '/')}"
            await page.goto(file_url, wait_until="networkidle")
            
            # 等待页面完全加载
            await asyncio.sleep(2)
            
            # 生成PDF - 使用Playwright支持的基本参数
            pdf_options = {
                'path': output_path,
                'format': 'A4',
                'margin': {
                    'top': '20mm',
                    'right': '20mm',
                    'bottom': '20mm',
                    'left': '20mm'
                }
            }
            
            await page.pdf(**pdf_options)
            await page.close()
            
            return output_path
            
        except Exception as e:
            print(f"❌ Chrome PDF生成失败: {e}")
            return None
    
    async def convert_zhihu_to_pdf(self, url):
        """将知乎页面转换为PDF（简化版本）"""
        try:
            # 获取内容
            content, final_url = await self.get_zhihu_content(url)
            
            if "知乎内容获取失败" in content:
                print("❌ 内容获取失败，无法生成PDF")
                return None
            
            # 提取标题
            title = await self._extract_title()
            
            # 生成输出路径
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            safe_title = re.sub(r'[<>:"/\\|?*]', '_', title)[:50]  # 清理文件名
            output_path = f"zhihu_outputs/zhihu_chrome_{safe_title}_{timestamp}.pdf"
            
            # 生成HTML文件
            html_path = await self._generate_pdf(content, output_path)
            
            if html_path and os.path.exists(html_path):
                print(f"✅ HTML文件生成成功: {html_path}")
                return html_path
            else:
                print("❌ HTML文件生成失败")
                return None
                
        except Exception as e:
            print(f"❌ 转换失败: {e}")
            return None 