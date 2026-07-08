from setuptools import setup, find_packages

setup(
    name="rugpull-detector",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        
    ],
    author="Kabutoxyz",
    description="Detect potential rug pulls in token contracts. Check for honeypot, hidden mint, and ownership risks.",
    python_requires=">=3.9",
    license="MIT",
    keywords="security, rugpull, detector, token",
)
