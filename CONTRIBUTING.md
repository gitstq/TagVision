# 🤝 Contributing to TagVision

Thank you for your interest in contributing to TagVision! This guide will help you get started.

## 📋 Development Setup

### Prerequisites

- Python 3.8+
- Git
- pip

### Steps

1. **Fork & Clone**
   ```bash
   git clone https://github.com/<your-username>/TagVision.git
   cd TagVision
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/macOS
   # or
   venv\Scripts\activate     # Windows
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -e ".[dev]"
   ```

4. **Run Tests**
   ```bash
   pytest tests/ -v
   ```

## 📝 Commit Convention

We follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

| Type | Description |
|------|-------------|
| `feat:` | New feature |
| `fix:` | Bug fix |
| `docs:` | Documentation update |
| `style:` | Code style (formatting, etc.) |
| `refactor:` | Code refactoring |
| `test:` | Adding or updating tests |
| `chore:` | Build process or tooling |

## 🐛 Reporting Bugs

Please use [GitHub Issues](https://github.com/gitstq/TagVision/issues) to report bugs. Include:

1. OS and Python version
2. Steps to reproduce
3. Expected vs actual behavior
4. Error logs (if any)

## 💡 Feature Requests

Feel free to open an issue with the `[Feature Request]` tag. Please describe:

1. The problem you want to solve
2. Your proposed solution
3. Any alternatives you've considered

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.
