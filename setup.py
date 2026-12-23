from setuptools import setup, find_packages

setup(
    name="amesio",
    version="1.0.8",
    description="Python SDK for the Amesio API",
    author="Amesio",
    author_email="support+open-source@amesio.com",
    url="https://github.com/amesio/amesio-python",
    project_urls={
        "Documentation": "https://amesio.com/business/docs/sdks/python",
        "Source": "https://github.com/amesio/amesio-python",
        "Issues": "https://github.com/amesio/amesio-python/issues",
    },
    license="Apache-2.0",
    packages=find_packages(),
    python_requires=">=3.11",
    # h11 is httpx's HTTP/1.1 parser (through httpcore); below 0.16.0 it accepts
    # malformed chunked bodies (CVE-2025-43859). httpx 1.0 will break the API
    # (review DEPX-15).
    install_requires=[
        "httpx>=0.28.1,<1",
        "h11>=0.16.0",
    ],
)
