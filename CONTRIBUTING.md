# 贡献指南

感谢您考虑为 BackendAcademy 项目做出贡献！本指南将帮助您了解如何有效地参与本项目的开发和维护。

## 目录

- [行为准则](#行为准则)
- [开始贡献](#开始贡献)
- [开发环境搭建](#开发环境搭建)
- [代码规范](#代码规范)
- [提交PR](#提交pr)
- [提交Issue](#提交issue)
- [文档规范](#文档规范)
- [问题反馈](#问题反馈)

## 行为准则

本项目致力于为所有参与者提供友好和包容的环境。我们期望所有贡献者：

- 尊重他人，无论是项目维护者还是其他贡献者
- 接受建设性批评，提供有帮助的反馈
- 专注于最有利于社区的事情
- 对其他社区成员表示同理心

不尊重或不专业的行为将不会被容忍。

## 开始贡献

### 1. 准备工作

- 确保您已经安装了 Git
- 创建 GitHub 账户（如果还没有）
- Fork [BackendAcademy](https://github.com/username/BackendAcademy) 仓库到您的个人账户
- 将 Fork 后的仓库克隆到本地

```bash
git clone https://github.com/YOUR-USERNAME/BackendAcademy.git
cd BackendAcademy
git remote add upstream https://github.com/username/BackendAcademy.git
```

### 2. 开发流程

1. 确保您的分支与上游仓库同步

```bash
git checkout main
git pull upstream main
git push origin main
```

2. 创建新的功能分支

```bash
git checkout -b feature/your-feature-name
```

3. 实现您的功能或修复 bug

4. 提交您的更改

```bash
git add .
git commit -m "描述性的提交信息"
```

5. 将您的更改推送到您的 Fork 仓库

```bash
git push origin feature/your-feature-name
```

6. 创建 Pull Request (PR) 到原始仓库

## 开发环境搭建

根据您要贡献的语言部分，您需要安装相应的开发工具：

### Java 开发

- JDK 1.8 或更高版本
- Maven 或 Gradle
- 推荐 IDE：IntelliJ IDEA、Eclipse

### Python 开发

- Python 3.8 或更高版本
- pip 包管理器
- 虚拟环境（推荐）：venv、virtualenv 或 conda
- 推荐 IDE：PyCharm、VS Code

### Go 开发

- Go 1.16 或更高版本
- 推荐 IDE：GoLand、VS Code + Go 扩展

## 代码规范

### Java 代码规范

- 遵循 [Google Java 风格指南](https://google.github.io/styleguide/javaguide.html) 或 [Oracle Java 编码规范](https://www.oracle.com/java/technologies/javase/codeconventions-contents.html)
- 使用 4 个空格进行缩进
- 每行不超过 100 个字符
- 使用有意义的变量和方法名称
- 为公共类和方法添加 JavaDoc 注释

### Python 代码规范

- 遵循 [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- 使用 4 个空格进行缩进（不要使用制表符）
- 每行不超过 79 个字符
- 使用 snake_case 命名函数和变量
- 使用 CamelCase 命名类
- 为模块、类和函数添加文档字符串

### Go 代码规范

- 遵循 [Go 官方代码审查评论](https://github.com/golang/go/wiki/CodeReviewComments)
- 使用 gofmt 自动格式化代码
- 使用 8 个空格进行缩进（或 1 个制表符）
- 每行不超过 100 个字符
- 所有公共函数和类型都应该有文档注释

## 提交PR

提交 Pull Request 时，请遵循以下指南：

1. **标题**：使用清晰、描述性的标题，简明扼要地说明您的更改

2. **描述**：
   - 详细说明您的更改内容
   - 解释为什么需要这些更改
   - 提及相关的 Issue（如果有）
   - 包含任何必要的测试信息

3. **格式**：使用 Markdown 格式增强可读性

4. **关联 Issue**：如果 PR 是针对特定 Issue 的，请在描述中引用它（例如：Fixes #123）

5. **测试**：确保您的更改已经过测试，不会破坏现有功能

## 提交Issue

提交 Issue 时，请选择合适的模板（如果有的话）并提供以下信息：

### Bug 报告

- **标题**：简洁描述 bug
- **描述**：详细说明 bug 表现
- **复现步骤**：清晰列出如何复现问题
- **期望行为**：描述预期的正确行为
- **环境信息**：操作系统、语言版本、相关依赖版本等
- **截图**：如有必要，提供相关截图

### 功能请求

- **标题**：简洁描述功能
- **描述**：详细说明所需功能
- **用例**：解释此功能将如何帮助用户
- **建议实现**：如有可能，提供您对实现方式的建议

### 文档改进

- **标题**：描述需要改进的文档部分
- **描述**：详细说明问题或建议的改进
- **位置**：指出文档中的具体文件和部分
- **建议内容**：提供您建议的内容或格式

## 文档规范

本项目的文档应遵循以下规范：

1. **格式**：使用 Markdown 格式

2. **结构**：每个主题目录应有一个 README.md 文件，包含以下部分：
   - 核心概念速查
   - 代码示例
   - 常见面试问题
   - 最佳实践
   - 快速入门提示

3. **代码示例**：
   - 提供可运行的代码
   - 添加详细的注释
   - 解释代码的关键部分和工作原理
   - 确保代码风格符合语言规范

4. **语言**：使用清晰、简洁的中文编写文档（因为项目主要面向中文用户）

5. **更新时间**：在文档中包含最后更新日期

## 问题反馈

如果您在贡献过程中遇到任何问题，请通过以下方式寻求帮助：

- 在 GitHub 上提交 Issue
- 联系项目维护者

## 结语

再次感谢您的贡献！您的参与对 BackendAcademy 项目的成功至关重要。我们期待看到您的创意和改进！