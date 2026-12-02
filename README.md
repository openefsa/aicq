# efsa.artifacts.python.aicq-common

Python package for EFSA AICQ Common

## 📦 Package Information

- **Name**: `efsa.artifacts.python.aicq-common`
- **Type**: Python Package
- **Feed**: EFSA Artifacts Feed

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://efsa-devops@dev.azure.com/efsa-devops/EFSA%20Artifacts/_git/efsa.artifacts.python.aicq-common
cd efsa.artifacts.python.aicq-common
```

### 2. Set Up Development Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On Linux/Mac:
source .venv/bin/activate

# Install dependencies
pip install -e ".[dev]"
```

### 3. Verify Installation

```bash
# Run tests
pytest

# Run linting
flake8 src/
black --check src/

# Check types
mypy src/
```

## 📁 Project Structure

```
efsa.artifacts.python.aicq-common/
├── src/
│   └── python_aicq_common/        # Main package
│       ├── __init__.py          # Package version defined here
│       ├── core.py              # Core functionality
│       ├── config.py            # Configuration
│       ├── exceptions.py        # Custom exceptions
│       └── utils.py             # Utility functions
├── tests/                       # Test suite
│   ├── __init__.py
│   └── test_core.py
├── pyproject.toml               # Project metadata & dependencies
├── .gitignore                   # Git ignore patterns
└── README.md                    # This file
```

## 🛠️ Development Workflow

### Step 1: Create a Feature Branch

```bash
# Create and checkout a new branch
git checkout -b feature/my-new-feature
```

### Step 2: Make Changes

```bash
# Edit files
# Add new functionality to src/python_aicq_common/

# Run tests frequently
pytest
```

### Step 3: Commit Changes

```bash
# Stage changes
git add .

# Commit with descriptive message
git commit -m "Add new feature: description"

# Push to remote
git push origin feature/my-new-feature
```

### Step 4: Create Pull Request

```bash
# In Azure DevOps:
# 1. Go to Repos → Pull Requests
# 2. Click "New Pull Request"
# 3. Select your feature branch
# 4. Add description
# 5. Create PR

# The CI pipeline will automatically:
# - Run linting checks
# - Run unit tests
# - Validate code quality
```

### Step 5: Merge Pull Request

```bash
# After approval from repository owners:
# 1. Complete the pull request
# 2. Delete the feature branch
# 3. CI pipeline runs on main branch
```

## 📦 Creating Releases

### Understanding Versioning

This project uses **semantic versioning** (MAJOR.MINOR.PATCH) with **PEP 440 pre-release versions**:
- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes

**Version is defined ONLY in Git tags** - no manual version editing needed!

#### Version Types

| Tag | Package Version | Environment | Purpose |
|-----|----------------|-------------|---------|
| `0.1.0-accept` | `0.1.0a<number>` | Accept | Testing (pre-release with commit ID as decimal) |
| `0.1.0-publish` | `0.1.0` | Publish | Production (stable) |
| `0.1.0-hotfix` | `0.1.0` | Publish | Emergency fix (stable) |

**Note**: Accept deployments create **pre-release versions** with commit hash converted to decimal (e.g., `0.1.0a9910150`) to:
- Avoid conflicts with stable Publish versions (`0.1.0`)
- Make each Accept deployment unique and traceable
- Ensure PEP 440 compliance (alpha versions must have numeric identifiers)

### Release Process

#### Option 1: Deploy to Accept Environment (Testing)

```bash
# Ensure you're on main branch with latest changes
git checkout main
git pull

# Create accept tag (replace X.Y.Z with your version)
git tag 0.1.0-accept
git push origin 0.1.0-accept

# This triggers the Accept pipeline:
# 1. Builds package with version 0.1.0a<number> (pre-release with unique numeric identifier from commit)
# 2. Runs all tests
# 3. Publishes to EFSA feed
# 4. Promotes to Publish view
# 5. Deploys to Accept environment (requires gatekeeper approval)
```

#### Option 2: Deploy to Publish Environment (Production)

```bash
# After Accept testing is successful
git tag 0.1.0-publish
git push origin 0.1.0-publish

# This triggers the Publish pipeline:
# 1. Validates Accept pipeline succeeded
# 2. Builds package with version 0.1.0 (stable)
# 3. Publishes to EFSA feed
# 4. Promotes to Publish view
# 5. Deploys to Publish environment (requires gatekeeper approval)
```

#### Option 3: Emergency Hotfix

```bash
# For critical production fixes only!
git tag 0.1.1-hotfix
git push origin 0.1.1-hotfix

# This triggers the Hotfix pipeline:
# 1. Validates CI succeeded
# 2. Builds package
# 3. Publishes to EFSA feed
# 4. Fast-tracks to Publish environment (bypasses Accept)
```

### Version Increment Examples

```bash
# Current version: 0.1.0

# Bug fix (patch):
git tag 0.1.1-accept

# New feature (minor):
git tag 0.2.0-accept

# Breaking change (major):
git tag 1.0.0-accept
```

## 🔄 CI/CD Pipelines

### CI Pipeline (Continuous Integration)
- **Trigger**: Pull request merge to main
- **Actions**: Lint, test, validate
- **Purpose**: Ensure code quality

### Accept Pipeline
- **Trigger**: Tag `X.Y.Z-accept`
- **Actions**: Build, test, publish, deploy to Accept
- **Approval**: Gatekeeper required

### Publish Pipeline
- **Trigger**: Tag `X.Y.Z-publish`
- **Actions**: Build, test, publish, deploy to Publish
- **Approval**: Gatekeeper required

### Hotfix Pipeline
- **Trigger**: Tag `X.Y.Z-hotfix`
- **Actions**: Build, test, publish, emergency deploy
- **Approval**: Gatekeeper required

## 📥 Installing the Package

### For End Users

```bash
# Configure Azure Artifacts
pip config set global.index-url https://pkgs.dev.azure.com/efsa-devops/_packaging/EFSA/pypi/simple/

# Install the package
pip install efsa.artifacts.python.aicq-common
```

### In requirements.txt

```txt
# Add to your requirements.txt
efsa.artifacts.python.aicq-common==0.1.0
```

### In pyproject.toml

```toml
[project]
dependencies = [
    "efsa.artifacts.python.aicq-common>=0.1.0",
]
```

## 🧪 Running Tests

### Run All Tests

```bash
pytest
```

### Run with Coverage

```bash
pytest --cov=src --cov-report=html
```

### Run Specific Test

```bash
pytest tests/test_core.py::test_specific_function
```

### Run Linting

```bash
# Check formatting
black --check src/

# Auto-format
black src/

# Check code style
flake8 src/

# Type checking
mypy src/
```

## 🔧 Common Tasks

## 🏗️ Building Your Package Logic

### Package Structure

Your package follows the **src-layout** pattern:

```
efsa.artifacts.python.aicq-common/
├── src/
│   └── python_aicq_common/          # Your main package
│       ├── __init__.py            # Package initialization (contains __version__)
│       ├── core.py                # Core business logic (example)
│       ├── utils.py               # Utility functions (example)
│       └── models/                # Data models/classes (example)
│           ├── __init__.py
│           └── data_model.py
├── tests/
│   ├── __init__.py
│   ├── test_core.py               # Tests for core.py
│   └── test_utils.py              # Tests for utils.py
├── pyproject.toml                 # Project configuration
└── README.md                      # This file
```

### Step 1: Define Your Module Structure

Create modules based on your functionality:

```python
# src/python_aicq_common/core.py
"""Core business logic for efsa.artifacts.python.aicq-common"""

def process_data(input_data):
    """
    Process input data according to business rules.
    
    Args:
        input_data: Raw input data
        
    Returns:
        Processed data
    """
    # Your logic here
    return processed_data


class DataProcessor:
    """Main data processing class"""
    
    def __init__(self, config):
        self.config = config
    
    def run(self):
        """Execute the data processing pipeline"""
        # Your implementation
        pass
```

### Step 2: Add Utility Functions

```python
# src/python_aicq_common/utils.py
"""Utility functions for efsa.artifacts.python.aicq-common"""

import logging

logger = logging.getLogger(__name__)


def validate_input(data):
    """Validate input data format"""
    if not data:
        raise ValueError("Data cannot be empty")
    return True


def format_output(result):
    """Format processing results"""
    return {
        "status": "success",
        "data": result,
        "timestamp": datetime.now().isoformat()
    }
```

### Step 3: Create Data Models

```python
# src/python_aicq_common/models/data_model.py
"""Data models for efsa.artifacts.python.aicq-common"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class InputData:
    """Represents input data structure"""
    id: str
    value: float
    timestamp: str
    metadata: Optional[dict] = None


@dataclass
class ProcessedData:
    """Represents processed data structure"""
    id: str
    result: float
    status: str
    error: Optional[str] = None
```

### Step 4: Write Tests

```python
# tests/test_core.py
"""Tests for core module"""

import pytest
from python_aicq_common.core import process_data, DataProcessor


def test_process_data():
    """Test data processing function"""
    input_data = {"key": "value"}
    result = process_data(input_data)
    assert result is not None


def test_data_processor_initialization():
    """Test DataProcessor initialization"""
    config = {"setting": "value"}
    processor = DataProcessor(config)
    assert processor.config == config


def test_data_processor_run():
    """Test DataProcessor.run method"""
    processor = DataProcessor({})
    result = processor.run()
    assert result is not None
```

### Step 5: Add Configuration

```python
# src/python_aicq_common/config.py
"""Configuration management"""

import os
from typing import Dict, Any


class Config:
    """Application configuration"""
    
    def __init__(self):
        self.env = os.getenv("ENVIRONMENT", "dev")
        self.debug = os.getenv("DEBUG", "false").lower() == "true"
        
    @classmethod
    def from_dict(cls, config_dict: Dict[str, Any]):
        """Create config from dictionary"""
        config = cls()
        for key, value in config_dict.items():
            setattr(config, key, value)
        return config
```

### Step 6: Add Logging

```python
# src/python_aicq_common/logger.py
"""Logging configuration"""

import logging
import sys


def setup_logging(level=logging.INFO):
    """Configure logging for the package"""
    
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )
    
    return logging.getLogger(__name__)


# Usage in your modules:
# from python_aicq_common.logger import setup_logging
# logger = setup_logging()
```

### Step 7: Create Entry Points (Optional)

```python
# src/python_aicq_common/__main__.py
"""Command-line interface"""

import sys
from .core import DataProcessor
from .config import Config
from .logger import setup_logging


def main():
    """Main entry point"""
    logger = setup_logging()
    logger.info("Starting efsa.artifacts.python.aicq-common")
    
    config = Config()
    processor = DataProcessor(config)
    
    try:
        result = processor.run()
        logger.info(f"Processing completed: {result}")
        return 0
    except Exception as e:
        logger.error(f"Processing failed: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

Now you can run your package as a module:
```bash
python -m python_aicq_common
```

### Step 8: Update Dependencies

Add your required packages to `pyproject.toml`:

```toml
[project]
dependencies = [
    "pandas>=2.0.0",
    "requests>=2.28.0",
    "pydantic>=2.0.0",
]
```

Then reinstall:
```bash
pip install -e ".[dev]"
```

### Best Practices

1. **Keep modules focused**: Each module should have a single responsibility
2. **Write docstrings**: Document all public functions and classes
3. **Add type hints**: Use Python type hints for better code clarity
4. **Write tests first**: Follow Test-Driven Development (TDD) when possible
5. **Use logging**: Don't use print statements in production code
6. **Handle errors**: Use proper exception handling with meaningful messages
7. **Keep it simple**: Start simple and refactor as needed

### Example: Complete Implementation

```python
# src/python_aicq_common/__init__.py
"""efsa.artifacts.python.aicq-common - Main package"""

__version__ = "0.0.1"  # Updated by pipeline

from .core import DataProcessor, process_data
from .config import Config

__all__ = ["DataProcessor", "process_data", "Config"]


# src/python_aicq_common/core.py
"""Core business logic"""

import logging
from typing import Any, Dict

logger = logging.getLogger(__name__)


def process_data(input_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Process input data.
    
    Args:
        input_data: Dictionary containing input data
        
    Returns:
        Dictionary containing processed results
        
    Raises:
        ValueError: If input data is invalid
    """
    logger.info("Processing data...")
    
    if not input_data:
        raise ValueError("Input data cannot be empty")
    
    # Your business logic here
    result = {
        "status": "success",
        "processed": True,
        "data": input_data
    }
    
    logger.info("Data processed successfully")
    return result


class DataProcessor:
    """Main data processor class"""
    
    def __init__(self, config: 'Config'):
        """
        Initialize the data processor.
        
        Args:
            config: Configuration object
        """
        self.config = config
        self.logger = logging.getLogger(__name__)
        
    def run(self) -> Dict[str, Any]:
        """
        Execute the data processing pipeline.
        
        Returns:
            Processing results
        """
        self.logger.info("Starting data processor...")
        
        try:
            # Step 1: Validate
            self._validate()
            
            # Step 2: Process
            result = self._process()
            
            # Step 3: Return
            return result
            
        except Exception as e:
            self.logger.error(f"Processing failed: {e}")
            raise
    
    def _validate(self):
        """Validate configuration"""
        self.logger.debug("Validating configuration...")
        # Your validation logic
        
    def _process(self) -> Dict[str, Any]:
        """Execute processing logic"""
        self.logger.debug("Processing...")
        # Your processing logic
        return {"status": "completed"}


# tests/test_core.py
"""Tests for core module"""

import pytest
from python_aicq_common.core import process_data, DataProcessor
from python_aicq_common.config import Config


def test_process_data_success():
    """Test successful data processing"""
    input_data = {"key": "value"}
    result = process_data(input_data)
    
    assert result["status"] == "success"
    assert result["processed"] is True


def test_process_data_empty_input():
    """Test processing with empty input"""
    with pytest.raises(ValueError, match="Input data cannot be empty"):
        process_data({})


def test_data_processor_run():
    """Test DataProcessor.run method"""
    config = Config()
    processor = DataProcessor(config)
    
    result = processor.run()
    
    assert result is not None
    assert result["status"] == "completed"
```

## 🔧 Common Tasks

### Adding Dependencies

```bash
# Edit pyproject.toml and add to [project] dependencies:
dependencies = [
    "requests>=2.28.0",
    "pandas>=1.5.0",
]

# Reinstall
pip install -e ".[dev]"
```

### Updating Version

**Don't edit version manually!** Version comes from Git tags.

The `__version__` in `__init__.py` is automatically updated during pipeline execution.

### Building Locally (Testing)

```bash
# Clean previous builds
rm -rf dist/ build/ *.egg-info

# Build package
python -m build

# Check dist/ folder for .whl and .tar.gz files
ls dist/
```

## 🐛 Troubleshooting

### Import Error After Installation

```bash
# Make sure you're in editable mode
pip install -e ".[dev]"
```

### Tests Failing Locally

```bash
# Ensure all dev dependencies installed
pip install -e ".[dev]"

# Clear pytest cache
pytest --cache-clear
```

### Version Mismatch

```bash
# Version is controlled by Git tags only
# Check your tag:
git describe --tags
```

### CI Pipeline Failing

```bash
# Check pipeline logs in Azure DevOps
# Common issues:
# 1. Linting errors (run: black src/ && flake8 src/)
# 2. Test failures (run: pytest)
# 3. Type errors (run: mypy src/)
```

## 📚 Additional Resources

- [Azure DevOps Pipelines](https://dev.azure.com/efsa-devops/EFSA%20Artifacts/_build)
- [Azure Artifacts Feed](https://dev.azure.com/efsa-devops/EFSA%20Artifacts/_artifacts)
- [Python Packaging Guide](https://packaging.python.org/)
- [Semantic Versioning](https://semver.org/)

## 👥 Team

- **Owners**: Repository owners (can approve PRs, create tags)
- **Users**: All developers (can create PRs)
- **Gatekeepers**: Release managers (approve deployments)

## 📝 License

Internal EFSA project - All rights reserved

---

**Need help?** Contact the repository owners or check the Azure DevOps documentation.
