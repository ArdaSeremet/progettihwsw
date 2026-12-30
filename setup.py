import os
import sys

import setuptools


def read_file(file):
    with open(os.path.join(os.path.dirname(__file__), file)) as readable:
        return readable.read()


README = read_file("README.md")

DEFAULT_VERSION = "0.1.4"
VERSION = os.environ.get("VERSION", DEFAULT_VERSION)
if VERSION.startswith("v"):
    VERSION = VERSION[1:]

DOWNLOAD_URL = f"http://github.com/ardaseremet/progettihwsw/tarball/{VERSION}"

setuptools.setup(
    name="ProgettiHWSW",
    version=VERSION,
    long_description="\n\n".join([README]),
    long_description_content_type="text/markdown",
    description="Controls ProgettiHWSW relay boards.",
    url="http://github.com/ardaseremet/progettihwsw",
    download_url=DOWNLOAD_URL,
    author="Arda Seremet",
    author_email="ardaseremet@outlook.com",
    license="MIT",
    packages=setuptools.find_packages(),
    install_requires=["aiohttp", "lxml"],
    python_requires=">=3.11",
    zip_safe=False,
    classifiers=[
        "License :: OSI Approved :: MIT License",
        "Development Status :: 5 - Production/Stable",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
        "Intended Audience :: Telecommunications Industry",
        "Intended Audience :: Information Technology",
        "Intended Audience :: End Users/Desktop",
        "Intended Audience :: Legal Industry",
    ],
)
