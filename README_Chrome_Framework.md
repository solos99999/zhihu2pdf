# 知乎Chrome浏览器爬虫框架

这是一个基于Chrome浏览器的知乎爬虫框架，支持登录功能、内容抓取和PDF生成。

## 功能特点

- ✅ **Chrome浏览器自动化**: 使用Playwright框架控制Chrome浏览器
- ✅ **登录支持**: 支持手动登录和自动登录，保存登录状态
- ✅ **Cookie管理**: 自动保存和加载登录Cookie
- ✅ **内容抓取**: 智能提取知乎页面内容，支持滚动加载
- ✅ **PDF生成**: 将抓取的内容转换为PDF文件
- ✅ **反爬虫绕过**: 模拟真实浏览器行为，绕过反爬虫机制
- ✅ **错误处理**: 完善的错误处理和日志记录

## 安装依赖

### 1. 运行安装脚本

```bash
python install_chrome_framework.py
```

这个脚本会自动：
- 检查Python版本（需要3.7+）
- 安装必要的Python包（playwright, beautifulsoup4, requests, lxml, weasyprint）
- 安装Playwright浏览器
- 检查Chrome浏览器
- 运行安装测试

### 2. 手动安装（可选）

如果自动安装失败，可以手动安装：

```bash
# 安装Python包
pip install playwright beautifulsoup4 requests lxml weasyprint

# 安装Playwright浏览器
playwright install
```

## 使用方法

### 1. 基本使用

```python
import asyncio
from zhihu_chrome_framework import ZhihuChromeFramework

async def main():
    # 创建框架实例
    async with ZhihuChromeFramework(headless=False) as framework:
        # 加载Cookie
        await framework.load_cookies()
        
        # 检查登录状态
        if not await framework.check_login_status():
            # 如果需要登录
            await framework.login()
        
        # 转换页面为PDF
        url = "https://www.zhihu.com/question/426658242/answer/1934767918454928096"
        pdf_path = await framework.convert_zhihu_to_pdf(url)
        print(f"PDF生成成功: {pdf_path}")

# 运行
asyncio.run(main())
```

### 2. 测试框架

运行测试脚本：

```bash
python test_chrome_framework.py
```

测试脚本提供三种模式：
1. **完整测试**: 包含登录和内容获取
2. **仅测试登录**: 只测试登录功能
3. **仅测试内容获取**: 只测试内容获取（需要已登录）

### 3. 高级使用

#### 自定义浏览器配置

```python
# 自定义用户数据目录
async with ZhihuChromeFramework(
    headless=False,
    user_data_dir="/path/to/custom/chrome/data"
) as framework:
    # 使用框架
    pass
```

#### 手动登录

```python
async with ZhihuChromeFramework(headless=False) as framework:
    # 不提供用户名密码，等待手动登录
    success = await framework.login()
    if success:
        print("登录成功")
    else:
        print("登录失败")
```

#### 自动登录

```python
async with ZhihuChromeFramework(headless=False) as framework:
    # 提供用户名密码进行自动登录
    success = await framework.login(
        username="your_username",
        password="your_password"
    )
```

## 文件结构

```
├── zhihu_chrome_framework.py    # 主框架文件
├── test_chrome_framework.py     # 测试脚本
├── install_chrome_framework.py  # 安装脚本
├── README_Chrome_Framework.md   # 使用说明
├── zhihu_cookies.json          # 保存的Cookie文件
├── chrome_user_data/           # Chrome用户数据目录
└── zhihu_outputs/              # 输出目录
    ├── zhihu_chrome_*.html     # HTML内容文件
    └── zhihu_chrome_*.pdf      # PDF文件
```

## 配置说明

### 浏览器配置

框架会自动配置以下Chrome启动参数：
- `--no-sandbox`: 禁用沙盒模式
- `--disable-setuid-sandbox`: 禁用setuid沙盒
- `--disable-dev-shm-usage`: 禁用/dev/shm使用
- `--disable-gpu`: 禁用GPU加速
- `--user-agent`: 设置用户代理

### Cookie管理

- Cookie文件位置: `zhihu_cookies.json`
- 自动保存: 登录成功后自动保存
- 自动加载: 启动时自动加载

### 输出配置

- HTML文件: 保存到 `zhihu_outputs/zhihu_chrome_*.html`
- PDF文件: 保存到 `zhihu_outputs/zhihu_chrome_*.pdf`
- 文件名格式: `zhihu_chrome_{answer_id}.pdf`

## 错误处理

### 常见错误及解决方案

1. **Playwright未安装**
   ```
   错误: Playwright未安装
   解决: 运行 python install_chrome_framework.py
   ```

2. **Chrome浏览器未找到**
   ```
   错误: 未找到Chrome浏览器
   解决: 安装Chrome浏览器或使用Playwright自动下载的Chromium
   ```

3. **登录失败**
   ```
   错误: 登录失败
   解决: 检查用户名密码，或使用手动登录模式
   ```

4. **内容获取失败**
   ```
   错误: 内容获取失败
   解决: 检查URL是否正确，确认已登录
   ```

### 日志文件

框架会生成详细的日志文件：`zhihu_chrome.log`

## 技术原理

### 反爬虫绕过策略

1. **浏览器模拟**: 使用真实Chrome浏览器，完全模拟用户行为
2. **Cookie管理**: 保存和复用登录状态
3. **用户代理**: 设置真实的浏览器用户代理
4. **页面滚动**: 模拟用户滚动行为，触发懒加载
5. **等待机制**: 智能等待页面元素加载完成

### 内容提取策略

1. **多选择器**: 使用多个CSS选择器确保内容提取
2. **动态等待**: 等待页面完全加载
3. **滚动加载**: 滚动页面触发所有内容加载
4. **HTML清理**: 提取干净的HTML内容

## 注意事项

1. **登录安全**: 不要在代码中硬编码用户名密码
2. **使用频率**: 避免过于频繁的请求，遵守网站使用条款
3. **内容版权**: 仅用于个人学习和研究，遵守版权法律
4. **浏览器资源**: 非无头模式会打开浏览器窗口，需要图形界面

## 更新日志

### v1.0.0
- 初始版本发布
- 支持Chrome浏览器自动化
- 支持登录功能
- 支持内容抓取和PDF生成
- 支持Cookie管理

## 许可证

本项目仅供学习和研究使用，请遵守相关法律法规和网站使用条款。 