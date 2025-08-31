"""
Setup script for Lead Extraction Tool
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="lead-extraction-tool",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A powerful tool for extracting structured data from unstructured text",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/lead-extraction-tool",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Text Processing",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "lead-extractor=main:main",
        ],
    },
    include_package_data=True,
    keywords="lead extraction, data mining, text processing, contact extraction, email extraction, phone extraction",
)
