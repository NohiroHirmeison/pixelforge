from setuptools import find_packages, setup

setup(
    name="pixelforge",
    version="0.1.4",
    description="Batch image pipeline for design teams",
    packages=find_packages(exclude=["tests"]),
    package_data={"pixelforge": ["assets/*.hex"]},
    include_package_data=True,
    python_requires=">=3.9",
    install_requires=[],
    entry_points={"console_scripts": ["pixelforge=pixelforge.cli:main"]},
    license="BSD-3-Clause",
)
