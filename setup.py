from setuptools import setup, find_packages

setup(
    name="s3exploiy",
    version="0.1.0",
    py_modules=["s3exploiy"],
    install_requires=[
        "requests",
    ],
    entry_points={
        "console_scripts": [
            "s3exploiy=s3exploiy:main",
        ],
    },
    author="Arul N V",
    description="Simple S3 bucket recon CLI tool",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
    ],
    python_requires=">=3.7",
)
