#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="biaodian",
    version="1.0.0",
    author="Jeffrey",
    author_email="",
    description="零依賴、純規則的中文標點符號自動恢復工具",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Jeffrey0117/biaodian",
    packages=find_packages(),
    py_modules=["biaodian"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Text Processing :: Linguistic",
        "Natural Language :: Chinese (Simplified)",
        "Natural Language :: Chinese (Traditional)",
    ],
    keywords="chinese punctuation nlp asr speech-to-text 中文 標點 標點符號",
    python_requires=">=3.7",
    install_requires=[],  # 零依賴！
    entry_points={
        "console_scripts": [
            "biaodian=biaodian:interactive_mode",
        ],
    },
)
