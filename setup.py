from setuptools import setup, find_packages

setup(
    name="decor-ai-studio",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        # Dependencies will be installed from requirements.txt
    ],
    author="Decor AI Studio Team",
    author_email="example@example.com",
    description="AI-powered interior decoration image generator",
    keywords="ai, stable-diffusion, interior-design",
    url="https://github.com/yourusername/decor-ai-studio",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Designers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
    python_requires=">=3.8",
)