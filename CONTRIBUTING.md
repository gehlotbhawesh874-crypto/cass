# Contributing to Aviator Analysis

Thank you for your interest in contributing to this educational project! This guide will help you understand how you can contribute.

## 🎯 Project Goals

This project aims to:
1. **Educate** people about the mathematics behind crash games
2. **Demonstrate** why prediction is mathematically impossible
3. **Expose** prediction scams and fraudulent services
4. **Promote** responsible gaming understanding
5. **Provide** accurate, verifiable information

## 🚫 What We Don't Accept

Please **do not** contribute:
- Actual prediction algorithms or strategies
- Tools designed for gambling exploitation
- Content that promotes irresponsible gambling
- Claims that contradict established mathematics
- Anything that could be used for illegal purposes

## ✅ What We Welcome

We welcome contributions in these areas:

### Documentation Improvements
- Clearer explanations of mathematical concepts
- Additional examples and visualizations
- Corrections to errors or typos
- Translations to other languages
- Better organization of information

### Code Enhancements
- Additional statistical tests
- Better data visualization
- Performance improvements
- Bug fixes
- Code refactoring for clarity
- Additional unit tests

### Educational Content
- More detailed probability explanations
- Additional examples of fallacies
- Real-world case studies (anonymized)
- Educational games or interactive demos
- Jupyter notebooks with visualizations

### Analysis Tools
- New statistical analysis methods
- Better reporting formats
- Data export features
- Comparison tools
- Historical data analysis

## 🔧 Getting Started

### 1. Fork the Repository

Click the "Fork" button on GitHub to create your own copy.

### 2. Clone Your Fork

```bash
git clone https://github.com/YOUR_USERNAME/aviator-analysis.git
cd aviator-analysis
```

### 3. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

### 4. Make Your Changes

- Follow the existing code style
- Add comments for complex logic
- Update documentation as needed
- Test your changes thoroughly

### 5. Test Your Code

```bash
# Test individual scripts
python src/rng_simulator.py -r 100
python src/house_edge_calculator.py --all
python src/statistical_analysis.py -n 500
python src/pattern_analyzer.py --all
python src/complete_analysis.py -r 1000

# Test the main entry point
python analyze.py --help
```

### 6. Commit Your Changes

```bash
git add .
git commit -m "Brief description of your changes"
```

Use clear, descriptive commit messages:
- ✅ "Add chi-square test to statistical analysis"
- ✅ "Fix typo in probability theory documentation"
- ✅ "Improve visualization in RNG simulator"
- ❌ "Update code"
- ❌ "Fix stuff"

### 7. Push to Your Fork

```bash
git push origin feature/your-feature-name
```

### 8. Create a Pull Request

Go to the original repository on GitHub and click "New Pull Request".

## 📝 Code Style Guidelines

### Python Code

- Use Python 3.8+ features
- Follow PEP 8 style guide
- Use descriptive variable names
- Add docstrings to all functions
- Keep functions focused and single-purpose
- Prefer readability over cleverness

Example:
```python
def calculate_crash_point(server_seed: str, client_seed: str, nonce: int) -> float:
    """
    Calculate crash point using provably fair algorithm.
    
    Args:
        server_seed: Server's secret seed
        client_seed: Client's public seed
        nonce: Round number
    
    Returns:
        Crash point multiplier (e.g., 2.48)
    """
    # Implementation here
    pass
```

### Documentation

- Use clear, simple language
- Provide examples where appropriate
- Explain the "why" not just the "what"
- Use proper markdown formatting
- Include warnings where necessary

### Comments

- Explain complex algorithms
- Add educational notes
- Reference mathematical formulas
- Clarify non-obvious decisions

## 🧪 Testing

### Manual Testing

Test your changes with various inputs:
```bash
# Test with different round counts
python src/rng_simulator.py -r 10
python src/rng_simulator.py -r 1000
python src/rng_simulator.py -r 10000

# Test with different house edges
python src/rng_simulator.py -r 100 -e 0.01  # 1%
python src/rng_simulator.py -r 100 -e 0.05  # 5%
```

### Edge Cases

Consider:
- Very small sample sizes (n=1, n=2)
- Very large sample sizes (n=100,000)
- Different house edge values
- Extreme multipliers
- Invalid inputs

## 📚 Documentation Standards

### Markdown Files

- Use proper heading hierarchy (h1, h2, h3)
- Include table of contents for long documents
- Use code blocks with language specification
- Add examples and visualizations where helpful
- Keep paragraphs short and readable

### Code Documentation

- Every module should have a docstring explaining its purpose
- Every public function should have a docstring
- Use type hints where appropriate
- Explain mathematical formulas in comments

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Description**: Clear description of the issue
2. **Steps to Reproduce**: Exact steps to trigger the bug
3. **Expected Behavior**: What should happen
4. **Actual Behavior**: What actually happens
5. **Environment**: Python version, OS, etc.
6. **Code Sample**: Minimal code to reproduce the issue

Example:
```markdown
### Bug: RNG simulator crashes with house edge of 0

**Steps to Reproduce:**
1. Run `python src/rng_simulator.py -r 100 -e 0`
2. Error occurs during crash point calculation

**Expected:** Should handle 0% house edge gracefully
**Actual:** ZeroDivisionError

**Environment:** Python 3.9, Ubuntu 20.04
```

## 💡 Feature Requests

For feature requests, please include:

1. **Use Case**: Why is this feature needed?
2. **Proposed Solution**: How should it work?
3. **Alternatives**: Other approaches considered
4. **Educational Value**: How does it help education?

## 🔍 Review Process

Pull requests will be reviewed for:

1. **Correctness**: Code works as intended
2. **Educational Value**: Contributes to project goals
3. **Code Quality**: Follows style guidelines
4. **Documentation**: Properly documented
5. **Testing**: Adequately tested
6. **Responsibility**: Doesn't promote irresponsible gambling

## 🎓 Mathematical Accuracy

This project deals with probability and statistics. All mathematical claims must be:

- **Accurate**: Based on established mathematics
- **Verifiable**: Backed by formulas and proofs
- **Reproducible**: Others can verify the results
- **Well-Sourced**: Academic sources cited where appropriate

If you're unsure about mathematical accuracy, ask! We're happy to help.

## 📖 Resources for Contributors

### Mathematics
- "The Theory of Gambling and Statistical Logic" by Richard Epstein
- "Probability Theory: The Logic of Science" by E. T. Jaynes
- Khan Academy - Probability and Statistics

### Python
- PEP 8 - Style Guide for Python Code
- Python Official Documentation
- Real Python Tutorials

### Responsible Gaming
- National Council on Problem Gambling
- Gambling Commission Research
- Academic studies on gambling psychology

## 🤝 Community Guidelines

- Be respectful and professional
- Assume good intentions
- Provide constructive feedback
- Help others learn
- Focus on education, not gambling success

## 📧 Questions?

If you have questions about contributing:

1. Check existing documentation
2. Look at previous issues and PRs
3. Open a new issue with your question
4. Be specific about what you need help with

## 🙏 Thank You!

Every contribution, no matter how small, helps make this educational resource better. Thank you for being part of this project!

---

**Remember**: The goal is education, not gambling success. All contributions should align with this mission.
