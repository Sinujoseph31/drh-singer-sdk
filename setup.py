
from setuptools import setup, find_packages

setup(
    name="drh-singer-sdk",
    version="0.1.0",
    description="Standardized Singer Protocol SDK for Diabetes Research Hub (DRH) data ingestion.",
    author="DRH Project",
    packages=find_packages(include=['drh_sdk', 'drh_sdk.*']),
    install_requires=[
        "jsonschema>=4.0.0",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)
