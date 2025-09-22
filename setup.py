"""
Zoom会議自動作成システムのセットアップファイル
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="zoom-meeting-app",
    version="1.0.0",
    author="Zoom Meeting App Team",
    author_email="contact@example.com",
    description="Zoom APIを使用してZoom会議を自動作成するPythonアプリケーション",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/zoom-meeting-app",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Communications :: Conferencing",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.4.3",
            "pytest-cov>=4.1.0",
            "pytest-asyncio>=0.21.1",
            "flake8>=6.1.0",
            "bandit>=1.7.5",
            "safety>=2.3.5",
        ],
    },
    entry_points={
        "console_scripts": [
            "zoom-meeting-app=main:main",
        ],
    },
    keywords="zoom, api, meeting, automation, oauth, python",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/zoom-meeting-app/issues",
        "Source": "https://github.com/yourusername/zoom-meeting-app",
        "Documentation": "https://github.com/yourusername/zoom-meeting-app#readme",
    },
)
