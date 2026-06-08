"""
APIDocForge-CLI Setup Configuration
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="apidocforge-cli",
    version="1.0.0",
    author="APIDocForge Team",
    author_email="apidocforge@example.com",
    description="Lightweight Terminal API Documentation Intelligent Generation Engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/gitstq/APIDocForge-CLI",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Documentation",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    entry_points={
        "console_scripts": [
            "apidocforge=apidocforge.cli:main",
        ],
    },
    keywords="api documentation openapi swagger markdown cli terminal",
    project_urls={
        "Bug Reports": "https://github.com/gitstq/APIDocForge-CLI/issues",
        "Source": "https://github.com/gitstq/APIDocForge-CLI",
    },
)
