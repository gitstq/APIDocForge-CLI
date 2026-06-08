<div align="center">

# 🦞 APIDocForge-CLI

**Lightweight Terminal API Documentation Intelligent Generation Engine**

*轻量级终端API文档智能生成引擎*

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-None-brightgreen.svg)]()
[![Platform](https://img.shields.io/badge/Platform-Cross--Platform-lightgrey.svg)]()

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

<a name="english"></a>
## 🎉 Introduction

APIDocForge-CLI is a **zero-dependency, pure Python** terminal tool that automatically generates professional API documentation from your source code comments. It supports multiple programming languages, multiple output formats, and AI-enhanced descriptions — all without requiring any external libraries.

### 💡 Why APIDocForge?

- **Zero Dependencies**: Built entirely with Python standard library — no pip install nightmares
- **Multi-Language Support**: Parse comments from Python, JavaScript, TypeScript, Java, Go, and Rust
- **Multiple Output Formats**: Generate OpenAPI 3.0, Markdown, HTML, and Postman collections
- **AI Enhancement**: Integrates with GLM-5.1, OpenAI, DeepSeek, and Qwen for intelligent description generation
- **Interactive TUI**: Browse your API docs with a beautiful terminal interface
- **Watch Mode**: Auto-regenerate docs when your code changes

### ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🔍 **Smart Parsing** | Extract API endpoints from docstrings and JSDoc comments |
| 📄 **OpenAPI Export** | Generate fully compliant OpenAPI 3.0 specifications |
| 🎨 **HTML Documentation** | Beautiful standalone HTML pages with syntax highlighting |
| 📝 **Markdown Support** | GitHub-flavored Markdown for easy wiki integration |
| 📮 **Postman Collections** | One-click import into Postman for testing |
| 🤖 **AI Enhancement** | Smart description generation when your docs are sparse |
| 🖥️ **TUI Browser** | Navigate APIs with keyboard in the terminal |
| 👁️ **Watch Mode** | Live regeneration as you code |

---

## 🚀 Quick Start

### Requirements

- **Python 3.8+** (standard library only)

### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/APIDocForge-CLI.git
cd APIDocForge-CLI

# Install (optional - can also run directly)
pip install -e .
```

### Basic Usage

```bash
# Scan a directory and generate all formats
python -m apidocforge.cli scan ./src --output ./docs

# Generate specific format
python -m apidocforge.cli scan ./src --format openapi --output ./docs

# Enable AI enhancement
python -m apidocforge.cli scan ./src --ai --api-key YOUR_KEY --provider glm-5.1

# Browse docs in terminal
python -m apidocforge.cli browse ./docs/openapi.json

# Watch mode for live updates
python -m apidocforge.cli scan ./src --watch
```

---

## 📖 Detailed Usage Guide

### Comment Format

**Python (Docstring):**
```python
def get_users():
    """
    @api GET /users
    Get all users
    @description Retrieve a list of all registered users
    @param {integer} page Page number
    @param {integer} limit Items per page
    @response 200 {array} List of users
    @response 401 {object} Authentication required
    @tags User
    @auth
    """
    pass
```

**JavaScript/TypeScript (JSDoc):**
```javascript
/**
 * @api POST /users
 * Create a new user
 * @param {string} username - Unique username
 * @param {string} email - Valid email address
 * @response 201 {object} Created user
 * @tags User
 */
function createUser() {}
```

### Supported Annotations

| Annotation | Description | Example |
|------------|-------------|---------|
| `@api METHOD PATH` | Define endpoint | `@api GET /users` |
| `@description` | Detailed description | `@description Get all users` |
| `@param {type} name desc` | Parameter definition | `@param {string} id User ID` |
| `@response CODE {type} desc` | Response definition | `@response 200 {array} Success` |
| `@tags tag1,tag2` | Categorization | `@tags User,Admin` |
| `@auth` | Requires authentication | `@auth` |
| `@deprecated` | Mark as deprecated | `@deprecated` |

### CLI Commands

```bash
# Initialize config
apidocforge init --path ./my-project

# Scan and generate
apidocforge scan ./src -o ./docs --title "My API" --version "1.0.0"

# Browse interactively
apidocforge browse ./docs/openapi.json

# Validate OpenAPI spec
apidocforge validate ./docs/openapi.json
```

---

## 💡 Design Philosophy

APIDocForge was designed with these principles:

1. **Zero Dependencies**: No external packages to install or maintain
2. **Universal Compatibility**: Works with any Python 3.8+ environment
3. **Developer Experience**: Minimal configuration, maximum output
4. **Extensibility**: Easy to add new language parsers and output formats

### Tech Stack

- **Language**: Python 3.8+
- **Dependencies**: None (stdlib only)
- **Architecture**: Modular parser → generator pipeline

### Roadmap

- [ ] GraphQL schema support
- [ ] gRPC protobuf parsing
- [ ] Custom theme templates for HTML output
- [ ] CI/CD GitHub Action
- [ ] Plugin system for custom parsers

---

## 📦 Packaging & Deployment

### As a Python Package

```bash
# Install from source
pip install -e .

# Use globally
apidocforge --help
```

### Standalone Script

```bash
# Run without installation
python -m apidocforge.cli scan ./src
```

---

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'feat: add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Commit Convention

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test additions/changes

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<a name="简体中文"></a>
## 🎉 项目介绍

APIDocForge-CLI 是一款**零依赖、纯 Python** 的终端工具，能够从源代码注释中自动生成专业的 API 文档。它支持多种编程语言、多种输出格式，以及 AI 智能描述增强——所有功能均无需任何外部库。

### 💡 为什么选择 APIDocForge？

- **零依赖**：完全基于 Python 标准库构建——告别 pip 安装噩梦
- **多语言支持**：解析 Python、JavaScript、TypeScript、Java、Go 和 Rust 的注释
- **多种输出格式**：生成 OpenAPI 3.0、Markdown、HTML 和 Postman 集合
- **AI 增强**：集成 GLM-5.1、OpenAI、DeepSeek 和通义千问，实现智能描述生成
- **交互式 TUI**：在终端中使用键盘浏览 API 文档
- **监视模式**：代码变更时自动重新生成文档

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🔍 **智能解析** | 从文档字符串和 JSDoc 注释中提取 API 端点 |
| 📄 **OpenAPI 导出** | 生成完全兼容的 OpenAPI 3.0 规范 |
| 🎨 **HTML 文档** | 美观的独立 HTML 页面，支持语法高亮 |
| 📝 **Markdown 支持** | GitHub 风格的 Markdown，便于集成到 Wiki |
| 📮 **Postman 集合** | 一键导入 Postman 进行测试 |
| 🤖 **AI 增强** | 当文档稀疏时智能生成描述 |
| 🖥️ **TUI 浏览器** | 在终端中使用键盘导航 API |
| 👁️ **监视模式** | 编码时实时重新生成 |

---

## 🚀 快速开始

### 环境要求

- **Python 3.8+**（仅需标准库）

### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/APIDocForge-CLI.git
cd APIDocForge-CLI

# 安装（可选 - 也可以直接运行）
pip install -e .
```

### 基本用法

```bash
# 扫描目录并生成所有格式
python -m apidocforge.cli scan ./src --output ./docs

# 生成特定格式
python -m apidocforge.cli scan ./src --format openapi --output ./docs

# 启用 AI 增强
python -m apidocforge.cli scan ./src --ai --api-key YOUR_KEY --provider glm-5.1

# 在终端中浏览文档
python -m apidocforge.cli browse ./docs/openapi.json

# 监视模式实时更新
python -m apidocforge.cli scan ./src --watch
```

---

## 📖 详细使用指南

### 注释格式

**Python（文档字符串）：**
```python
def get_users():
    """
    @api GET /users
    获取所有用户
    @description 检索所有已注册用户的列表
    @param {integer} page 页码
    @param {integer} limit 每页条数
    @response 200 {array} 用户列表
    @response 401 {object} 需要认证
    @tags 用户
    @auth
    """
    pass
```

**JavaScript/TypeScript（JSDoc）：**
```javascript
/**
 * @api POST /users
 * 创建新用户
 * @param {string} username - 唯一用户名
 * @param {string} email - 有效邮箱地址
 * @response 201 {object} 已创建的用户
 * @tags 用户
 */
function createUser() {}
```

### 支持的注解

| 注解 | 描述 | 示例 |
|------|------|------|
| `@api METHOD PATH` | 定义端点 | `@api GET /users` |
| `@description` | 详细描述 | `@description 获取所有用户` |
| `@param {type} name desc` | 参数定义 | `@param {string} id 用户ID` |
| `@response CODE {type} desc` | 响应定义 | `@response 200 {array} 成功` |
| `@tags tag1,tag2` | 分类 | `@tags 用户,管理员` |
| `@auth` | 需要认证 | `@auth` |
| `@deprecated` | 标记为已弃用 | `@deprecated` |

### CLI 命令

```bash
# 初始化配置
apidocforge init --path ./my-project

# 扫描并生成
apidocforge scan ./src -o ./docs --title "我的API" --version "1.0.0"

# 交互式浏览
apidocforge browse ./docs/openapi.json

# 验证 OpenAPI 规范
apidocforge validate ./docs/openapi.json
```

---

## 💡 设计思路

APIDocForge 遵循以下设计原则：

1. **零依赖**：无需安装或维护外部包
2. **通用兼容**：兼容任何 Python 3.8+ 环境
3. **开发者体验**：最小配置，最大输出
4. **可扩展性**：轻松添加新的语言解析器和输出格式

### 技术栈

- **语言**：Python 3.8+
- **依赖**：无（仅标准库）
- **架构**：模块化解析器 → 生成器管道

### 迭代规划

- [ ] GraphQL 模式支持
- [ ] gRPC protobuf 解析
- [ ] HTML 输出的自定义主题模板
- [ ] CI/CD GitHub Action
- [ ] 自定义解析器插件系统

---

## 📦 打包与部署

### 作为 Python 包

```bash
# 从源码安装
pip install -e .

# 全局使用
apidocforge --help
```

### 独立脚本

```bash
# 无需安装直接运行
python -m apidocforge.cli scan ./src
```

---

## 🤝 贡献指南

欢迎贡献！请遵循以下规范：

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/ amazing-feature`)
3. 提交更改 (`git commit -m 'feat: 添加 amazing 功能'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 发起 Pull Request

### 提交规范

- `feat:` 新功能
- `fix:` Bug 修复
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试增改

---

## 📄 开源协议

本项目采用 MIT 协议开源 - 详见 [LICENSE](LICENSE) 文件。

---

<a name="繁體中文"></a>
## 🎉 專案介紹

APIDocForge-CLI 是一款**零依賴、純 Python** 的終端工具，能夠從原始碼註解中自動生成專業的 API 文件。它支援多種程式語言、多種輸出格式，以及 AI 智慧描述增強——所有功能均無需任何外部函式庫。

### 💡 為什麼選擇 APIDocForge？

- **零依賴**：完全基於 Python 標準函式庫建置——告別 pip 安裝噩夢
- **多語言支援**：解析 Python、JavaScript、TypeScript、Java、Go 和 Rust 的註解
- **多種輸出格式**：生成 OpenAPI 3.0、Markdown、HTML 和 Postman 集合
- **AI 增強**：整合 GLM-5.1、OpenAI、DeepSeek 和通義千問，實現智慧描述生成
- **互動式 TUI**：在終端中使用鍵盤瀏覽 API 文件
- **監視模式**：程式碼變更時自動重新生成文件

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🔍 **智慧解析** | 從文件字串和 JSDoc 註解中提取 API 端點 |
| 📄 **OpenAPI 匯出** | 生成完全相容的 OpenAPI 3.0 規範 |
| 🎨 **HTML 文件** | 美觀的獨立 HTML 頁面，支援語法高亮 |
| 📝 **Markdown 支援** | GitHub 風格的 Markdown，便於整合到 Wiki |
| 📮 **Postman 集合** | 一鍵匯入 Postman 進行測試 |
| 🤖 **AI 增強** | 當文件稀疏時智慧生成描述 |
| 🖥️ **TUI 瀏覽器** | 在終端中使用鍵盤導航 API |
| 👁️ **監視模式** | 編碼時即時重新生成 |

---

## 🚀 快速開始

### 環境要求

- **Python 3.8+**（僅需標準函式庫）

### 安裝

```bash
# 克隆倉庫
git clone https://github.com/gitstq/APIDocForge-CLI.git
cd APIDocForge-CLI

# 安裝（可選 - 也可以直接執行）
pip install -e .
```

### 基本用法

```bash
# 掃描目錄並生成所有格式
python -m apidocforge.cli scan ./src --output ./docs

# 生成特定格式
python -m apidocforge.cli scan ./src --format openapi --output ./docs

# 啟用 AI 增強
python -m apidocforge.cli scan ./src --ai --api-key YOUR_KEY --provider glm-5.1

# 在終端中瀏覽文件
python -m apidocforge.cli browse ./docs/openapi.json

# 監視模式即時更新
python -m apidocforge.cli scan ./src --watch
```

---

## 📖 詳細使用指南

### 註解格式

**Python（文件字串）：**
```python
def get_users():
    """
    @api GET /users
    獲取所有使用者
    @description 檢索所有已註冊使用者的列表
    @param {integer} page 頁碼
    @param {integer} limit 每頁條數
    @response 200 {array} 使用者列表
    @response 401 {object} 需要認證
    @tags 使用者
    @auth
    """
    pass
```

**JavaScript/TypeScript（JSDoc）：**
```javascript
/**
 * @api POST /users
 * 建立新使用者
 * @param {string} username - 唯一使用者名稱
 * @param {string} email - 有效郵箱地址
 * @response 201 {object} 已建立的使用者
 * @tags 使用者
 */
function createUser() {}
```

### 支援的註解

| 註解 | 描述 | 範例 |
|------|------|------|
| `@api METHOD PATH` | 定義端點 | `@api GET /users` |
| `@description` | 詳細描述 | `@description 獲取所有使用者` |
| `@param {type} name desc` | 參數定義 | `@param {string} id 使用者ID` |
| `@response CODE {type} desc` | 響應定義 | `@response 200 {array} 成功` |
| `@tags tag1,tag2` | 分類 | `@tags 使用者,管理員` |
| `@auth` | 需要認證 | `@auth` |
| `@deprecated` | 標記為已棄用 | `@deprecated` |

### CLI 命令

```bash
# 初始化配置
apidocforge init --path ./my-project

# 掃描並生成
apidocforge scan ./src -o ./docs --title "我的API" --version "1.0.0"

# 互動式瀏覽
apidocforge browse ./docs/openapi.json

# 驗證 OpenAPI 規範
apidocforge validate ./docs/openapi.json
```

---

## 💡 設計理念

APIDocForge 遵循以下設計原則：

1. **零依賴**：無需安裝或維護外部套件
2. **通用相容**：相容任何 Python 3.8+ 環境
3. **開發者體驗**：最小配置，最大輸出
4. **可擴展性**：輕鬆添加新的語言解析器和輸出格式

### 技術棧

- **語言**：Python 3.8+
- **依賴**：無（僅標準函式庫）
- **架構**：模組化解析器 → 生成器管道

### 迭代規劃

- [ ] GraphQL 模式支援
- [ ] gRPC protobuf 解析
- [ ] HTML 輸出的自定義主題模板
- [ ] CI/CD GitHub Action
- [ ] 自定義解析器插件系統

---

## 📦 打包與部署

### 作為 Python 套件

```bash
# 從原始碼安裝
pip install -e .

# 全域使用
apidocforge --help
```

### 獨立腳本

```bash
# 無需安裝直接執行
python -m apidocforge.cli scan ./src
```

---

## 🤝 貢獻指南

歡迎貢獻！請遵循以下規範：

1. Fork 本倉庫
2. 建立功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: 添加 amazing 功能'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 發起 Pull Request

### 提交規範

- `feat:` 新功能
- `fix:` Bug 修復
- `docs:` 文件更新
- `refactor:` 程式碼重構
- `test:` 測試增改

---

## 📄 開源協議

本專案採用 MIT 協議開源 - 詳見 [LICENSE](LICENSE) 文件。

---

<div align="center">

Made with 🦞 by APIDocForge Team

</div>
