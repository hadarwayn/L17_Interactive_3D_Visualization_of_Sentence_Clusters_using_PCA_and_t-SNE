# PROJECT-GUIDELINES.md
# Professional AI Development - Complete Standards Guide

**Version:** 2.0  
**Last Updated:** November 2025  
**Target Audience:** AI Assistants (LLMs) & Students (15+ years old)

---

## 📋 Table of Contents

1. [Project Workflow - The Sacred Order](#project-workflow)
2. [Phase 1: Planning Documents](#phase-1-planning)
3. [Phase 2: Implementation](#phase-2-implementation)
4. [Directory Structure](#directory-structure)
5. [Code Requirements](#code-requirements)
6. [Required Files](#required-files)
7. [README.md Standards](#readme-standards)
8. [Results & Visualization](#results-visualization)
9. [Testing & Quality Assurance](#testing-qa)
10. [Git & Version Control](#git-version-control)
11. [Documentation Standards](#documentation-standards)
12. [Success Checklist](#success-checklist)

---

## 🔴 PROJECT WORKFLOW - THE SACRED ORDER {#project-workflow}

### **This order is MANDATORY. Never skip steps!**

```
┌─────────────────────────────────────────┐
│  PHASE 1: PLANNING (Documents Only)    │
│  1. Create PRD.md                       │
│  2. Create tasks.json                   │
│  3. ⚠️  STOP - Wait for approval        │
└─────────────────────────────────────────┘
                    ↓
┌─────────────────────────────────────────┐
│  PHASE 2: IMPLEMENTATION                │
│  1. Create directory structure          │
│  2. Write code (following all rules)    │
│  3. Generate results (minimum 3 runs)   │
│  4. Create visualizations & graphs      │
│  5. Write README.md                     │
│  6. Test everything                     │
│  7. Prepare for GitHub upload           │
└─────────────────────────────────────────┘
```

**WHY THIS ORDER?**
- Planning first = clear direction, no wasted effort
- Approval step = ensure we're building the right thing
- Implementation last = efficient, focused work

---

## 📝 PHASE 1: PLANNING DOCUMENTS {#phase-1-planning}

### **Document 1: PRD.md (Product Requirements Document)**

**Location:** `docs/PRD.md`

**Must include these exact sections:**

#### 1.1 Project Overview
```markdown
## Project Overview
- **Project Name:** [Clear, descriptive name]
- **One-Line Description:** What does this do?
- **Problem Statement:** What problem are we solving?
- **Why This Matters:** Real-world impact
```

#### 1.2 Target Users & Applications
```markdown
## Target Users
- **Primary Users:** Who will use this?
- **Use Cases:** 3-5 real-world scenarios
- **Example Applications:**
  1. Scenario 1: [Detailed description]
  2. Scenario 2: [Detailed description]
  3. Scenario 3: [Detailed description]
```

#### 1.3 Functional Requirements
```markdown
## Functional Requirements
1. **Core Features:**
   - Feature 1: [What it does]
   - Feature 2: [What it does]
   
2. **Input Requirements:**
   - What data/input does it need?
   - Format specifications
   
3. **Output Requirements:**
   - What results does it produce?
   - Format specifications
   
4. **User Interactions:**
   - How do users interact with it?
```

#### 1.4 Technical Requirements
```markdown
## Technical Requirements

### Environment
- **Python Version:** 3.10+ (specify exact version)
- **Virtual Environment:** UV (preferred) or miniconda
- **Operating Systems:** Windows (WSL), Linux, macOS

### Core Technologies
- **Primary Library:** NumPy (mandatory for array operations)
- **Additional Libraries:** [List with reasons]
- **No Basic Python Loops:** Use NumPy vectorization

### Performance Requirements
- **Speed:** Target execution time
- **Memory:** Maximum memory usage
- **Scalability:** How it handles larger inputs

### Security Requirements
- API key management (.env file)
- Input validation
- Safe file operations
- No hardcoded secrets
```

#### 1.5 Success Criteria
```markdown
## Success Criteria

### Functional Success
- [ ] All core features work correctly
- [ ] Handles edge cases gracefully
- [ ] Produces accurate results

### Performance Benchmarks
- Execution time: < [X] seconds for standard input
- Memory usage: < [X] MB
- Accuracy: > [X]% (if applicable)

### Quality Metrics
- Code coverage: > 80%
- Documentation completeness: 100%
- All files under 200 lines
```

#### 1.6 Constraints & Assumptions
```markdown
## Constraints
- Technical limitations
- Resource constraints
- Time constraints

## Assumptions
- What we're assuming about users
- What we're assuming about the environment
- Dependencies on external services
```

#### 1.7 Learning Objectives
```markdown
## Learning Objectives
This project demonstrates:
1. [Learning goal 1]
2. [Learning goal 2]
3. [Learning goal 3]

Parameter variations to explore:
- Parameter 1: [What happens when we change this?]
- Parameter 2: [What happens when we change this?]
- Parameter 3: [What happens when we change this?]
```

---

### **Document 2: tasks.json**

**Location:** `docs/tasks.json`

**Structure:**
```json
{
  "project_name": "Your Project Name",
  "total_estimated_hours": 0,
  "phases": [
    {
      "phase": "1_setup",
      "tasks": [
        {
          "id": "1.1",
          "name": "Create directory structure",
          "priority": "critical",
          "estimated_hours": 0.5,
          "dependencies": [],
          "files_to_create": [
            "README.md",
            "main.py",
            "requirements.txt",
            ".gitignore"
          ]
        }
      ]
    },
    {
      "phase": "2_core_implementation",
      "tasks": [
        {
          "id": "2.1",
          "name": "Implement main algorithm",
          "priority": "critical",
          "estimated_hours": 3,
          "dependencies": ["1.1"],
          "files_to_create": ["src/algorithm.py"]
        }
      ]
    },
    {
      "phase": "3_results_visualization",
      "tasks": [
        {
          "id": "3.1",
          "name": "Generate result graphs",
          "priority": "high",
          "estimated_hours": 2,
          "dependencies": ["2.1"],
          "files_to_create": ["src/visualizer.py"]
        }
      ]
    },
    {
      "phase": "4_documentation",
      "tasks": [
        {
          "id": "4.1",
          "name": "Write comprehensive README",
          "priority": "high",
          "estimated_hours": 2,
          "dependencies": ["3.1"]
        }
      ]
    },
    {
      "phase": "5_testing",
      "tasks": [
        {
          "id": "5.1",
          "name": "Run minimum 3 test cases",
          "priority": "critical",
          "estimated_hours": 1,
          "dependencies": ["4.1"]
        }
      ]
    }
  ],
  "file_structure": {
    "root": ["README.md", "main.py", "requirements.txt", ".gitignore"],
    "src": ["List all .py files here"],
    "docs": ["PRD.md", "tasks.json"],
    "results": ["examples/"],
    "config": ["List config files if needed"]
  }
}
```

---

## 🚀 PHASE 2: IMPLEMENTATION {#phase-2-implementation}

### **Only start this phase after PRD and tasks.json are approved!**

---

## 📁 DIRECTORY STRUCTURE {#directory-structure}

### **Standard Structure (MANDATORY)**

```
project-root/
├── README.md                 # The showcase document (explained below)
├── main.py                   # Single entry point to run everything
├── requirements.txt          # All dependencies with EXACT versions
├── .gitignore               # Protect secrets and cache
├── .env.example             # Template for environment variables
│
├── src/                     # ALL source code goes here
│   ├── __init__.py          # Makes it a Python package
│   ├── algorithm.py         # Core algorithm implementation
│   ├── data_processor.py    # Data handling
│   ├── visualizer.py        # Graph and chart generation
│   └── utils/               # Helper functions
│       ├── __init__.py
│       ├── validators.py    # Input validation
│       └── helpers.py       # Utility functions
│
├── docs/                    # ALL documentation
│   ├── PRD.md              # Product Requirements Document
│   ├── tasks.json          # Implementation tasks
│   └── API.md              # API documentation (if applicable)
│
├── results/                 # ALL output files
│   ├── examples/           # Example outputs (minimum 3)
│   │   ├── run_1/         # First test run
│   │   │   ├── output.png
│   │   │   ├── data.csv
│   │   │   └── metrics.json
│   │   ├── run_2/         # Second test run
│   │   └── run_3/         # Third test run
│   └── graphs/             # Generated visualizations
│       ├── parameter_comparison.png
│       └── performance_chart.png
│
├── tests/                   # Unit tests (optional but recommended)
│   ├── __init__.py
│   └── test_algorithm.py
│
└── config/                  # Configuration files (if needed)
    └── settings.yaml
```

### **Rules (STRICT)**

1. **Root directory contains ONLY:**
   - README.md
   - main.py
   - requirements.txt
   - .gitignore
   - .env.example (if needed)

2. **All code in `src/`**
3. **All documentation in `docs/`**
4. **All outputs in `results/`**
5. **Each file max 200 lines** - split if longer!

---

## 💻 CODE REQUIREMENTS {#code-requirements}

### **1. Technology Stack**

#### **MANDATORY: NumPy for Array Operations**
```python
# ❌ WRONG - Basic Python loop
total = 0
for i in range(len(data)):
    total += data[i]

# ✅ CORRECT - NumPy vectorization
import numpy as np
total = np.sum(data)
```

#### **Virtual Environment: UV (Preferred)**
```bash
# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create virtual environment
uv venv

# Activate (Linux/Mac)
source .venv/bin/activate

# Activate (Windows)
.venv\Scripts\activate

# Install dependencies
uv pip install -r requirements.txt
```

**Why UV?**
- Parallel package downloads (multi-processing)
- 10-100x faster than pip
- Better dependency resolution

---

### **2. Code Quality Standards**

#### **2.1 Type Hints (MANDATORY)**
```python
from typing import List, Tuple, Optional
import numpy as np

def process_data(
    input_array: np.ndarray,
    threshold: float = 0.5,
    normalize: bool = True
) -> Tuple[np.ndarray, dict]:
    """
    Process input data with specified parameters.
    
    Args:
        input_array: Input data as NumPy array
        threshold: Cutoff value for filtering (default: 0.5)
        normalize: Whether to normalize output (default: True)
    
    Returns:
        Tuple of (processed_array, metadata_dict)
    
    Example:
        >>> data = np.array([1, 2, 3, 4, 5])
        >>> result, info = process_data(data, threshold=2.5)
    """
    # Implementation here
    pass
```

#### **2.2 Comments (Explain like to a 15-year-old)**
```python
# ❌ BAD COMMENT
# Calculate mean
mean = np.mean(data)

# ✅ GOOD COMMENT
# Calculate the average value of all numbers in our data.
# For example, if data = [2, 4, 6], mean = (2+4+6)/3 = 4
mean = np.mean(data)

# ✅ EXCELLENT COMMENT WITH WHY
# We calculate the mean (average) because we need to center our data
# around zero. This makes it easier to compare different datasets.
# Think of it like adjusting everyone's height relative to the average height.
mean = np.mean(data)
```

#### **2.3 Error Handling**
```python
def safe_divide(a: float, b: float) -> Optional[float]:
    """
    Safely divide two numbers, handling division by zero.
    
    Returns None if division is not possible.
    """
    try:
        if b == 0:
            print("⚠️ Warning: Cannot divide by zero! Returning None.")
            return None
        return a / b
    except Exception as e:
        print(f"❌ Error during division: {e}")
        return None
```

#### **2.4 Modular Functions (Single Responsibility)**
```python
# ❌ BAD - One function does everything
def process_everything(data):
    # Load data
    # Clean data
    # Analyze data
    # Visualize data
    # Save results
    pass

# ✅ GOOD - Each function has one job
def load_data(filepath: str) -> np.ndarray:
    """Load data from file."""
    pass

def clean_data(data: np.ndarray) -> np.ndarray:
    """Remove outliers and handle missing values."""
    pass

def analyze_data(data: np.ndarray) -> dict:
    """Perform statistical analysis."""
    pass

def visualize_results(data: np.ndarray, output_path: str) -> None:
    """Create and save visualization."""
    pass
```

---

### **3. Performance Optimization**

#### **3.1 Use NumPy Vectorization**
```python
# ❌ SLOW - Python loop
def slow_calculation(data):
    result = []
    for i in range(len(data)):
        result.append(data[i] ** 2 + 2 * data[i] + 1)
    return result

# ✅ FAST - NumPy vectorization
def fast_calculation(data: np.ndarray) -> np.ndarray:
    return data**2 + 2*data + 1
```

#### **3.2 Measure Performance**
```python
import time

def benchmark_function(func, *args, **kwargs):
    """Measure how long a function takes to run."""
    start_time = time.time()
    result = func(*args, **kwargs)
    end_time = time.time()
    
    execution_time = end_time - start_time
    print(f"⏱️ Function '{func.__name__}' took {execution_time:.4f} seconds")
    
    return result, execution_time
```

---

### **4. Security Requirements**

#### **4.1 Environment Variables**
```python
# .env file (NEVER commit this!)
API_KEY=your_secret_key_here
DATABASE_URL=your_database_url

# .env.example (Safe to commit - template only)
API_KEY=your_api_key_here
DATABASE_URL=your_database_url_here
```

```python
# Load environment variables
from dotenv import load_dotenv
import os

load_dotenv()  # Load .env file

API_KEY = os.getenv('API_KEY')
if not API_KEY:
    raise ValueError("❌ API_KEY not found! Create a .env file.")
```

#### **4.2 Input Validation**
```python
def validate_input(data: np.ndarray, min_length: int = 1) -> bool:
    """
    Check if input data is valid.
    
    Args:
        data: Input array to validate
        min_length: Minimum required length
    
    Returns:
        True if valid, raises ValueError if invalid
    """
    if not isinstance(data, np.ndarray):
        raise TypeError("❌ Input must be a NumPy array!")
    
    if len(data) < min_length:
        raise ValueError(f"❌ Input too short! Need at least {min_length} elements.")
    
    if np.any(np.isnan(data)):
        raise ValueError("❌ Input contains NaN (missing) values!")
    
    return True
```

---

## 📄 REQUIRED FILES {#required-files}

### **1. requirements.txt**

**Format: package==exact.version.number**

```txt
# Core dependencies
numpy==1.24.3
matplotlib==3.7.1
pandas==2.0.2

# Visualization
seaborn==0.12.2
plotly==5.14.1

# Utilities
python-dotenv==1.0.0
pyyaml==6.0

# Optional but recommended
pytest==7.3.1
black==23.3.0
```

**How to generate:**
```bash
# After installing packages in your virtual environment
uv pip freeze > requirements.txt
```

---

### **2. .gitignore**

```gitignore
# Secrets & API Keys
.env
config/secrets.json
*.key
*api_key*
*secret*
*.pem

# Virtual Environments
venv/
env/
.venv/
.uv/
miniconda/
conda/

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~
.DS_Store

# Testing
.pytest_cache/
.coverage
htmlcov/

# Results (optional - decide based on file size)
results/temp/
results/large_outputs/

# Jupyter Notebooks
.ipynb_checkpoints/
*.ipynb

# Logs
*.log
logs/
```

---

### **3. .env.example**

```bash
# API Keys (Get these from [service name])
API_KEY=your_api_key_here

# Database (if applicable)
DATABASE_URL=your_database_url_here

# Configuration
DEBUG_MODE=False
LOG_LEVEL=INFO
```

---

### **4. main.py (Entry Point)**

```python
#!/usr/bin/env python3
"""
Project Name - Main Entry Point

This script runs the entire project pipeline:
1. Load and validate data
2. Process data
3. Generate results
4. Create visualizations
5. Save outputs

Usage:
    python main.py
    python main.py --config config/settings.yaml
"""

import sys
from pathlib import Path

# Add src directory to path
sys.path.append(str(Path(__file__).parent / "src"))

from src import algorithm, visualizer
import argparse


def main():
    """
    Main function - orchestrates the entire project workflow.
    """
    print("=" * 60)
    print("🚀 Starting Project Name")
    print("=" * 60)
    
    # Step 1: Setup
    print("\n📁 Step 1: Loading configuration...")
    # Your code here
    
    # Step 2: Process
    print("\n⚙️ Step 2: Processing data...")
    # Your code here
    
    # Step 3: Visualize
    print("\n📊 Step 3: Creating visualizations...")
    # Your code here
    
    # Step 4: Save
    print("\n💾 Step 4: Saving results...")
    # Your code here
    
    print("\n" + "=" * 60)
    print("✅ Project completed successfully!")
    print("📂 Check the results/ directory for outputs")
    print("=" * 60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the project")
    parser.add_argument(
        "--config",
        type=str,
        default="config/settings.yaml",
        help="Path to configuration file"
    )
    args = parser.parse_args()
    
    main()
```

---

## 📖 README.md STANDARDS {#readme-standards}

### **Structure (EXACT ORDER)**

```markdown
# Project Title

*One-line description that immediately tells what this does*

![Project Banner](results/banner.png) <!-- Optional but impressive -->

## 📋 Abstract

2-3 sentences explaining:
- What problem this solves
- How it solves it
- Why it matters

## 🎯 Applications & Use Cases

Real-world scenarios where this is useful:

1. **Use Case 1: [Name]**
   - Who uses it: [Target user]
   - Scenario: [Detailed description]
   - Benefit: [What they gain]

2. **Use Case 2: [Name]**
   - [Same structure]

3. **Use Case 3: [Name]**
   - [Same structure]

## ✨ Features

- 🔹 Feature 1: Brief description
- 🔹 Feature 2: Brief description
- 🔹 Feature 3: Brief description
- 🔹 What makes it unique

## 🖥️ Environment & Requirements

### System Requirements
- **Operating System:** Windows (WSL), Linux, or macOS
- **Python Version:** 3.10 or higher
- **Memory:** Minimum 4GB RAM
- **Storage:** 500MB free space

### Virtual Environment
This project uses **UV** for fast dependency management:
- UV is 10-100x faster than pip
- Uses parallel downloads
- Better dependency resolution

## 🚀 Installation Instructions

### Step 1: Install UV (if not already installed)

**Linux/Mac:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Step 2: Clone the Repository
```bash
git clone https://github.com/yourusername/project-name.git
cd project-name
```

### Step 3: Create Virtual Environment
```bash
uv venv
```

### Step 4: Activate Virtual Environment

**Linux/Mac:**
```bash
source .venv/bin/activate
```

**Windows:**
```bash
.venv\Scripts\activate
```

### Step 5: Install Dependencies
```bash
uv pip install -r requirements.txt
```

### Step 6: Set Up Environment Variables (if needed)
```bash
# Copy the example file
cp .env.example .env

# Edit .env with your actual values
nano .env  # or use any text editor
```

## 📂 How to Run

### Basic Usage
```bash
python main.py
```

### With Custom Configuration
```bash
python main.py --config config/custom_settings.yaml
```

### Expected Output
When you run the program, you should see:
1. Loading message with configuration details
2. Progress updates for each step
3. Final success message
4. Location of result files

Example output:
```
🚀 Starting Project Name
📁 Loading configuration...
⚙️ Processing data...
📊 Creating visualizations...
💾 Saving results...
✅ Project completed successfully!
```

## 📁 Project Structure

```
project-name/
├── README.md              # This file
├── main.py               # Run this to start the program
├── requirements.txt      # List of required packages
├── .gitignore           # Files Git should ignore
│
├── src/                 # All code files
│   ├── algorithm.py     # Core algorithm implementation
│   ├── visualizer.py    # Creates graphs and charts
│   └── utils/          # Helper functions
│
├── docs/               # Documentation
│   ├── PRD.md         # Project requirements
│   └── tasks.json     # Implementation plan
│
├── results/           # Output files
│   ├── examples/     # Example results from test runs
│   └── graphs/       # Generated visualizations
│
└── config/           # Configuration files
    └── settings.yaml # Project settings
```

### Key Files Explained

| File | Purpose |
|------|---------|
| `main.py` | The starting point - run this file |
| `src/algorithm.py` | Contains the main algorithm logic |
| `src/visualizer.py` | Creates all graphs and charts |
| `results/examples/` | Shows example outputs from 3 test runs |
| `requirements.txt` | Lists all required packages |

## 📊 Results & Examples

### Run 1: [Description]
**Parameters:** [List the parameters used]

![Result 1](results/examples/run_1/output.png)

**Explanation:**
This graph shows [detailed explanation]. The X-axis represents [what it means], and the Y-axis shows [what it means]. 

**Key Observations:**
- Observation 1: [Why is this interesting?]
- Observation 2: [What does this tell us?]
- Observation 3: [What can we learn?]

**Metrics:**
- Execution time: X.XX seconds
- Accuracy: XX%
- Memory used: XXX MB

---

### Run 2: [Description]
**Parameters:** [What changed from Run 1?]

![Result 2](results/examples/run_2/output.png)

**Explanation:**
[Same detailed structure]

**Comparison with Run 1:**
- Difference 1: [What changed and why?]
- Difference 2: [What's the impact?]

---

### Run 3: [Description]
**Parameters:** [What changed from Run 2?]

![Result 3](results/examples/run_3/output.png)

**Explanation:**
[Same detailed structure]

## 🔬 Learning Demonstration

### Experiment 1: Effect of Parameter X

![Parameter Comparison](results/graphs/parameter_x_comparison.png)

**What we tested:**
We changed parameter X from value A to value B to value C.

**Results:**
- When X = A: [What happened? Numbers + explanation]
- When X = B: [What happened? Numbers + explanation]  
- When X = C: [What happened? Numbers + explanation]

**Why does this happen?**
[Explain in simple terms - imagine explaining to a 15-year-old]

**Real-world analogy:**
[Use a comparison to everyday life]

---

### Experiment 2: Performance Comparison

![Performance Chart](results/graphs/performance_comparison.png)

**Setup:**
We tested the algorithm with:
- Small dataset (100 items)
- Medium dataset (1,000 items)
- Large dataset (10,000 items)

**Results:**

| Dataset Size | Time (seconds) | Memory (MB) |
|-------------|---------------|-------------|
| Small       | 0.05          | 10          |
| Medium      | 0.32          | 45          |
| Large       | 2.87          | 230         |

**Analysis:**
[Explain what these numbers mean and why they matter]

---

### Experiment 3: [Your Third Experiment]

[Same structure]

## 🎓 What I Learned

### Technical Insights
1. **Insight 1:** [What surprised you?]
2. **Insight 2:** [What was challenging?]
3. **Insight 3:** [What would you do differently?]

### Real-World Applications
- How this could be used in [Industry/Field 1]
- Potential improvements for [Specific use case]
- Future directions and enhancements

## 🐛 Troubleshooting

### Common Issues

**Issue 1: "Module not found" error**
```
Solution:
1. Make sure virtual environment is activated
2. Run: uv pip install -r requirements.txt
3. Check that you're in the project root directory
```

**Issue 2: "Permission denied" error**
```
Solution:
1. On Linux/Mac, you might need to run:
   chmod +x main.py
2. Or always use: python main.py
```

**Issue 3: Results don't match examples**
```
Solution:
1. Check your Python version (must be 3.10+)
2. Verify all dependencies installed correctly
3. Check if random seed is set (for reproducibility)
```

## 📞 Contact & Support

**Author:** [Your Name]
**Email:** [Your Email]
**GitHub:** [Your GitHub Profile]
**LinkedIn:** [Your LinkedIn] (optional)

**Project Repository:** [Link to this repo]

## 📄 License

This project is open source and available for anyone to use.

**Feel free to:**
- Use this code for your projects
- Modify it for your needs
- Learn from it
- Share it with others

**Attribution appreciated but not required!**

## 🙏 Acknowledgments

- Thanks to [mention any resources, tutorials, or people who helped]
- Built as part of the AI Developer Expert course
- Inspired by [mention any inspiration]

## 📚 References

1. [Reference 1]: Description
2. [Reference 2]: Description
3. [Reference 3]: Description

---

## 🔄 Version History

**Version 1.0.0** (Current)
- Initial release
- Features: [List main features]
- Last updated: [Date]

---

*Made with ❤️ and Python*
```

---

## 📊 RESULTS & VISUALIZATION {#results-visualization}

### **Critical Requirement: Explain Results Like to a 15-Year-Old**

#### **1. Graph Requirements**

Every graph/chart MUST include:

```python
import matplotlib.pyplot as plt
import numpy as np

def create_explanatory_graph(data, title, xlabel, ylabel, output_path):
    """
    Create a graph with comprehensive explanations.
    
    This function makes it easy to understand results by:
    - Using clear labels
    - Adding helpful annotations
    - Choosing appropriate colors
    - Saving high-quality images
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Plot data
    ax.plot(data, linewidth=2, color='#2E86AB', label='Our Results')
    
    # Add title and labels
    ax.set_title(title, fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel(xlabel, fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    
    # Add grid for easier reading
    ax.grid(True, alpha=0.3, linestyle='--')
    
    # Add legend
    ax.legend(fontsize=10)
    
    # Highlight important points
    max_idx = np.argmax(data)
    ax.annotate(
        f'Highest: {data[max_idx]:.2f}',
        xy=(max_idx, data[max_idx]),
        xytext=(10, 10),
        textcoords='offset points',
        fontsize=10,
        bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7),
        arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0')
    )
    
    # Save with high quality
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"✅ Graph saved to: {output_path}")
```

#### **2. Required Visualizations**

**Minimum 3 different types:**

1. **Line Graph** - Show trends over time/iterations
2. **Bar Chart** - Compare different parameters/runs
3. **Scatter Plot** - Show relationships between variables

**Example - Parameter Comparison:**
```python
def visualize_parameter_comparison(results_dict, output_path):
    """
    Compare results from different parameter settings.
    
    Args:
        results_dict: Dictionary with format:
            {'param_value_1': metrics_1, 'param_value_2': metrics_2, ...}
        output_path: Where to save the graph
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    params = list(results_dict.keys())
    accuracies = [r['accuracy'] for r in results_dict.values()]
    times = [r['time'] for r in results_dict.values()]
    
    # Accuracy comparison
    ax1.bar(params, accuracies, color='#A23B72', alpha=0.7)
    ax1.set_title('Accuracy vs Parameter Value', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Parameter Value', fontsize=12)
    ax1.set_ylabel('Accuracy (%)', fontsize=12)
    ax1.grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for i, v in enumerate(accuracies):
        ax1.text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold')
    
    # Time comparison
    ax2.plot(params, times, marker='o', linewidth=2, markersize=8, color='#F18F01')
    ax2.set_title('Execution Time vs Parameter Value', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Parameter Value', fontsize=12)
    ax2.set_ylabel('Time (seconds)', fontsize=12)
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
```

---

#### **3. Automatic Last 3 Runs Update**

**Create this utility function:**

```python
import json
import shutil
from pathlib import Path
from datetime import datetime

def save_run_results(run_number: int, results: dict, graphs: list):
    """
    Save results from a test run and update README automatically.
    
    Args:
        run_number: Which run is this (1, 2, or 3)
        results: Dictionary with metrics (time, accuracy, etc.)
        graphs: List of graph file paths to copy
    """
    # Create run directory
    run_dir = Path(f"results/examples/run_{run_number}")
    run_dir.mkdir(parents=True, exist_ok=True)
    
    # Save metrics
    metrics_file = run_dir / "metrics.json"
    with open(metrics_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    # Copy graphs
    for graph_path in graphs:
        dest = run_dir / Path(graph_path).name
        shutil.copy(graph_path, dest)
    
    # Update README automatically
    update_readme_with_results(run_number, results, run_dir)
    
    print(f"✅ Run {run_number} results saved to: {run_dir}")


def update_readme_with_results(run_number: int, results: dict, run_dir: Path):
    """
    Automatically update README.md with latest run results.
    
    This keeps the README always showing the last 3 runs.
    """
    readme_path = Path("README.md")
    
    # Read current README
    with open(readme_path, 'r') as f:
        lines = f.readlines()
    
    # Find the results section
    results_start = None
    for i, line in enumerate(lines):
        if f"### Run {run_number}:" in line:
            results_start = i
            break
    
    if results_start is None:
        print(f"⚠️ Warning: Run {run_number} section not found in README")
        return
    
    # Create new results section
    new_section = generate_results_section(run_number, results, run_dir)
    
    # Find end of this run section (next ### or end of file)
    results_end = results_start + 1
    for i in range(results_start + 1, len(lines)):
        if lines[i].startswith("### Run") or lines[i].startswith("## "):
            results_end = i
            break
        results_end = i + 1
    
    # Replace section
    lines[results_start:results_end] = new_section
    
    # Write updated README
    with open(readme_path, 'w') as f:
        f.writelines(lines)
    
    print(f"✅ README.md updated with Run {run_number} results")


def generate_results_section(run_number: int, results: dict, run_dir: Path) -> list:
    """
    Generate markdown text for a results section.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    section = [
        f"### Run {run_number}: {results.get('description', 'Test Run')}\n",
        f"**Last Updated:** {timestamp}\n\n",
        f"**Parameters:**\n",
    ]
    
    # Add parameters
    for key, value in results.get('parameters', {}).items():
        section.append(f"- {key}: {value}\n")
    
    section.append("\n")
    
    # Add graph
    graph_files = list(run_dir.glob("*.png"))
    if graph_files:
        section.append(f"![Run {run_number} Results]({graph_files[0]})\n\n")
    
    # Add explanation
    section.append("**Explanation:**\n")
    section.append(f"{results.get('explanation', 'Results from test run.')}\n\n")
    
    # Add metrics
    section.append("**Metrics:**\n")
    section.append(f"- Execution time: {results.get('time', 'N/A')} seconds\n")
    section.append(f"- Accuracy: {results.get('accuracy', 'N/A')}%\n")
    section.append(f"- Memory used: {results.get('memory', 'N/A')} MB\n\n")
    
    section.append("---\n\n")
    
    return section
```

**Usage in main.py:**
```python
def main():
    # ... your code ...
    
    # After generating results
    results = {
        'description': 'Testing with parameter X = 10',
        'parameters': {
            'learning_rate': 0.01,
            'epochs': 100,
            'batch_size': 32
        },
        'explanation': 'This run shows how the algorithm performs with standard settings...',
        'time': 2.34,
        'accuracy': 95.6,
        'memory': 128
    }
    
    graphs = [
        'results/graphs/output.png',
        'results/graphs/comparison.png'
    ]
    
    # Save and auto-update README
    save_run_results(run_number=1, results=results, graphs=graphs)
```

---

#### **4. Result Explanation Template**

For EVERY result, include:

```markdown
## Result [Number]: [Descriptive Title]

### Quick Summary
In one sentence: [What did we find?]

### The Graph Explained
![Graph](path/to/graph.png)

**What you're looking at:**
- **X-axis (horizontal):** [What this represents - use simple words]
- **Y-axis (vertical):** [What this represents - use simple words]
- **The line/bars/points:** [What the visual elements show]

### Breaking It Down (Like You're 15)

**Imagine this scenario:** [Use a real-world analogy]
For example: "Imagine you're testing how fast different cars go. The X-axis is the car model, and the Y-axis is the speed."

**What we did:**
1. Step 1: [Simple explanation]
2. Step 2: [Simple explanation]
3. Step 3: [Simple explanation]

**What happened:**
- First observation: [What did you see? Include numbers]
  - Why is this interesting? [Explain significance]
  
- Second observation: [What did you see? Include numbers]
  - Why does this matter? [Explain significance]
  
- Third observation: [What did you see? Include numbers]
  - What can we learn? [Explain significance]

### The Numbers

| Metric | Value | What This Means |
|--------|-------|-----------------|
| Execution Time | 2.34 seconds | How long it took to run |
| Accuracy | 95.6% | How correct the results were |
| Memory Used | 128 MB | How much RAM it needed |

### Real-World Connection

**Where could you use this?**
- Application 1: [Specific example]
- Application 2: [Specific example]
- Application 3: [Specific example]

### Unexpected Findings

**What surprised us:**
[Describe anything unexpected and why it matters]

### If You Want to Try This Yourself

```bash
# Command to reproduce this exact result
python main.py --parameter1 value1 --parameter2 value2
```
```

---

## 🧪 TESTING & QUALITY ASSURANCE {#testing-qa}

### **1. Minimum Testing Requirements**

**MUST have at least:**
- 3 complete test runs with different parameters
- 3 different visualizations
- Performance benchmarks
- Edge case testing

### **2. Test Cases to Include**

```python
# tests/test_algorithm.py

import pytest
import numpy as np
from src.algorithm import your_main_function

def test_basic_functionality():
    """Test that the function works with normal input."""
    input_data = np.array([1, 2, 3, 4, 5])
    result = your_main_function(input_data)
    assert result is not None
    assert len(result) > 0

def test_edge_case_empty():
    """Test handling of empty input."""
    input_data = np.array([])
    with pytest.raises(ValueError):
        your_main_function(input_data)

def test_edge_case_single_value():
    """Test with just one value."""
    input_data = np.array([42])
    result = your_main_function(input_data)
    assert result is not None

def test_negative_values():
    """Test with negative numbers."""
    input_data = np.array([-5, -2, 0, 2, 5])
    result = your_main_function(input_data)
    assert result is not None

def test_large_dataset():
    """Test performance with large dataset."""
    input_data = np.random.rand(100000)
    import time
    start = time.time()
    result = your_main_function(input_data)
    duration = time.time() - start
    assert duration < 5.0  # Should complete in under 5 seconds
```

### **3. Manual Testing Checklist**

Before calling the project complete:

```markdown
## Testing Checklist

### Functionality Tests
- [ ] Program runs without errors
- [ ] All features work as described
- [ ] Results are accurate and reproducible
- [ ] Error messages are helpful

### Performance Tests
- [ ] Runs in acceptable time (document actual time)
- [ ] Memory usage is reasonable (document actual usage)
- [ ] Can handle expected input sizes

### Documentation Tests
- [ ] README instructions work on fresh system
- [ ] All file paths are correct
- [ ] All graphs display correctly
- [ ] Installation steps are complete

### Code Quality Tests
- [ ] All files under 200 lines
- [ ] No hardcoded secrets
- [ ] Type hints present
- [ ] Comments are clear
- [ ] Functions are modular

### Results Tests
- [ ] 3 runs completed successfully
- [ ] Results saved in results/examples/
- [ ] README automatically updated
- [ ] Graphs explain results clearly
- [ ] Explanations are 15-year-old friendly
```

---

## 🔧 GIT & VERSION CONTROL {#git-version-control}

### **1. Initial Git Setup**

```bash
# Step 1: Initialize repository
cd project-root
git init

# Step 2: Add all files
git add .

# Step 3: Make first commit
git commit -m "Initial commit: Project structure and documentation"

# Step 4: Connect to GitHub
# First, create a new repository on GitHub (via web interface)
# Then connect it:
git remote add origin https://github.com/yourusername/your-repo-name.git

# Step 5: Push to GitHub
git branch -M main
git push -u origin main
```

### **2. Commit Message Standards**

```bash
# Good commit messages follow this format:
# <type>: <subject>
#
# Types:
# - feat: New feature
# - fix: Bug fix
# - docs: Documentation changes
# - style: Code formatting
# - refactor: Code restructuring
# - test: Adding tests
# - chore: Maintenance

# Examples:
git commit -m "feat: Add parameter comparison visualization"
git commit -m "fix: Correct NumPy array dimension handling"
git commit -m "docs: Update README with Run 3 results"
git commit -m "refactor: Split main.py into smaller modules"
```

### **3. Before Pushing Checklist**

```markdown
## Pre-Push Checklist

- [ ] All secrets removed (.env in .gitignore)
- [ ] All tests pass
- [ ] README is up to date
- [ ] No large files (> 100MB)
- [ ] No unnecessary files (__pycache__, etc.)
- [ ] requirements.txt is current
- [ ] All relative paths work
```

### **4. GitHub Repository Setup Guide**

```markdown
## How to Upload Your Project to GitHub

### Step 1: Create GitHub Account (if needed)
1. Go to https://github.com
2. Click "Sign up"
3. Follow the instructions

### Step 2: Create New Repository
1. Click the "+" icon (top right)
2. Select "New repository"
3. Fill in:
   - Repository name: your-project-name
   - Description: Brief project description
   - Public or Private: Choose based on preference
   - Don't initialize with README (we already have one)
4. Click "Create repository"

### Step 3: Connect Local Project to GitHub

Open terminal in your project folder:

```bash
# Initialize git (if not done)
git init

# Add all files
git add .

# Make first commit
git commit -m "Initial commit: Complete project"

# Add GitHub as remote
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Step 4: Verify Upload
1. Go to your repository on GitHub
2. Check that all files are present
3. Verify README displays correctly
4. Check that images load in README

### Step 5: Share Your Project
Your project URL will be:
`https://github.com/YOUR_USERNAME/YOUR_REPO_NAME`
```

---

## 📚 DOCUMENTATION STANDARDS {#documentation-standards}

### **1. Code Documentation**

**Every function must have:**

```python
def function_name(param1: type, param2: type) -> return_type:
    """
    One-line summary of what this function does.
    
    Longer explanation if needed. Explain:
    - What problem does this solve?
    - How does it work (high level)?
    - When should you use it?
    
    Args:
        param1: What is this parameter? What values are valid?
        param2: What is this parameter? What values are valid?
    
    Returns:
        What does this function return? What format?
    
    Raises:
        ValueError: When does this happen?
        TypeError: When does this happen?
    
    Example:
        >>> data = np.array([1, 2, 3, 4, 5])
        >>> result = function_name(data, threshold=2.5)
        >>> print(result)
        array([3, 4, 5])
    
    Note:
        Any important information or warnings.
    """
    # Implementation
    pass
```

### **2. README Documentation Rules**

**Language:**
- Write for someone with NO technical background
- Avoid jargon; if you must use it, explain it
- Use analogies and real-world examples
- Break complex ideas into simple steps

**Structure:**
- Use headers (##, ###) to organize
- Use bullet points for lists
- Use code blocks for commands
- Use tables for comparisons
- Use images for visual explanations

**Tone:**
- Friendly and encouraging
- Assume the reader wants to learn
- Explain WHY, not just WHAT
- Celebrate successes ("Great job!")

### **3. Documentation Checklist**

```markdown
## Documentation Quality Check

### Completeness
- [ ] Every function has docstring
- [ ] Every parameter explained
- [ ] Every return value explained
- [ ] Examples provided
- [ ] Edge cases documented

### Clarity
- [ ] No unexplained jargon
- [ ] Technical terms defined
- [ ] Acronyms spelled out first use
- [ ] Analogies used where helpful
- [ ] Complex ideas broken down

### Accuracy
- [ ] Code examples work
- [ ] Commands tested
- [ ] File paths correct
- [ ] Version numbers accurate
- [ ] Links work

### Completeness
- [ ] Installation steps complete
- [ ] Troubleshooting section included
- [ ] All features documented
- [ ] Results explained
- [ ] Learning outcomes described
```

---

## ✅ SUCCESS CHECKLIST {#success-checklist}

### **Phase 1: Planning (Before Coding)**

```markdown
- [ ] PRD.md created with all sections
- [ ] PRD reviewed and makes sense
- [ ] tasks.json created with all tasks
- [ ] File structure planned
- [ ] Dependencies identified
- [ ] Student/instructor approval received
```

### **Phase 2: Implementation**

```markdown
### Directory Structure
- [ ] Correct folder structure created
- [ ] README.md in root
- [ ] main.py in root
- [ ] requirements.txt in root
- [ ] .gitignore in root
- [ ] src/ directory with all code
- [ ] docs/ directory with documentation
- [ ] results/ directory with outputs
- [ ] config/ directory (if needed)

### Code Quality
- [ ] All files under 200 lines
- [ ] NumPy used (no basic Python loops)
- [ ] Type hints on all functions
- [ ] Docstrings on all functions
- [ ] Comments explain WHY, not just WHAT
- [ ] Error handling implemented
- [ ] Input validation included
- [ ] No hardcoded secrets

### Files
- [ ] requirements.txt with exact versions
- [ ] .gitignore protects secrets
- [ ] .env.example provided (if needed)
- [ ] main.py runs entire project
- [ ] All imports work correctly

### Testing
- [ ] 3 test runs completed
- [ ] Different parameters each run
- [ ] All results saved
- [ ] Results reproducible
- [ ] Edge cases tested
- [ ] Performance measured

### Results & Visualization
- [ ] Minimum 3 different graphs
- [ ] All graphs have clear labels
- [ ] X and Y axes explained
- [ ] Graphs saved in results/
- [ ] README automatically updated with last 3 runs
- [ ] Each result explained thoroughly
- [ ] Explanations are 15-year-old friendly
- [ ] Real-world analogies provided

### Documentation
- [ ] README.md complete (all sections)
- [ ] Installation instructions tested
- [ ] Run instructions clear
- [ ] File structure explained
- [ ] Results section complete with graphs
- [ ] Learning demonstration included
- [ ] Parameter variations shown
- [ ] Troubleshooting section included
- [ ] All images load correctly
- [ ] No broken links

### Security
- [ ] No API keys in code
- [ ] .env file in .gitignore
- [ ] Input validation implemented
- [ ] Safe file operations
- [ ] No SQL injection vulnerabilities (if applicable)

### Git & GitHub
- [ ] Git initialized
- [ ] .gitignore working
- [ ] First commit made
- [ ] Connected to GitHub
- [ ] Pushed successfully
- [ ] README displays correctly on GitHub
- [ ] All images visible on GitHub
```

### **Phase 3: Final Review**

```markdown
### Quality Assurance
- [ ] Ran on fresh system (or fresh virtual environment)
- [ ] All installation steps work
- [ ] Project runs without errors
- [ ] Results match documentation
- [ ] Performance meets requirements
- [ ] Memory usage acceptable

### Professional Standards
- [ ] Code is clean and organized
- [ ] Documentation is comprehensive
- [ ] Project looks professional
- [ ] Ready to share publicly
- [ ] Proud to put in portfolio

### Learning Goals
- [ ] Project demonstrates learning
- [ ] Parameter variations explored
- [ ] Results analyzed thoroughly
- [ ] Insights documented
- [ ] Real-world applications explained
```

---

## 🎯 FINAL WORDS

### **For AI Assistants (LLMs)**

When working on a project using these guidelines:

1. **ALWAYS follow the two-phase workflow**
   - Phase 1: Create PRD and tasks.json, then STOP
   - Phase 2: Only after approval, implement everything

2. **NEVER compromise on quality**
   - Every file under 200 lines (split if needed)
   - Every function documented
   - Every result explained thoroughly

3. **ASSUME the student is learning**
   - Explain everything in simple terms
   - Provide context and WHY
   - Use analogies and examples
   - Be patient and thorough

4. **AUTOMATE where possible**
   - Auto-update README with latest 3 runs
   - Generate graphs programmatically
   - Create reusable utility functions

5. **TEST everything**
   - Run the code yourself (if possible)
   - Verify all instructions work
   - Check all file paths
   - Ensure reproducibility

### **For Students**

When starting a new project:

1. **Save these guidelines**
   - Keep this file accessible
   - Reference it throughout development
   - Follow it step by step

2. **Don't skip planning**
   - PRD and tasks.json save time later
   - Planning prevents problems
   - Clear goals = better results

3. **Document as you go**
   - Don't wait until the end
   - Capture insights immediately
   - Update README incrementally

4. **Experiment and learn**
   - Try different parameters
   - Document what happens
   - Understand WHY results occur

5. **Ask for help**
   - If stuck, ask for clarification
   - If confused, request examples
   - If unsure, seek guidance

---

## 📖 APPENDIX: Quick Reference

### **Essential Commands**

```bash
# Virtual Environment (UV)
uv venv                          # Create environment
source .venv/bin/activate        # Activate (Linux/Mac)
.venv\Scripts\activate           # Activate (Windows)
uv pip install -r requirements.txt  # Install dependencies

# Run Project
python main.py                   # Basic run
python main.py --config config.yaml  # With config

# Git Commands
git init                         # Initialize
git add .                        # Stage all files
git commit -m "message"          # Commit
git push origin main             # Push to GitHub

# Testing
pytest tests/                    # Run all tests
python -m pytest -v              # Verbose output
```

### **File Size Limits**

| Item | Maximum Size | Why |
|------|-------------|-----|
| Python file | 200 lines | Maintainability |
| Single function | 50 lines | Single responsibility |
| README.md | No limit | More = better |
| Git commit | 100 MB | GitHub restriction |
| Image file | 5 MB | Loading speed |

### **Priority Levels**

| Level | When to Use |
|-------|------------|
| **Critical** | Core functionality, must work |
| **High** | Important features, high value |
| **Medium** | Nice to have, adds value |
| **Low** | Future enhancements |

---

**END OF GUIDELINES**

*Remember: Quality over speed. Professional over quick. Learning over finishing.*

*These guidelines ensure every project is portfolio-worthy and demonstrates true mastery.*

---

**Version:** 2.0  
**Last Updated:** November 2025  
**Maintained by:** AI Developer Expert Course  
**License:** Open for educational use