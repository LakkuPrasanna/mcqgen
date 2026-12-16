from setuptools import find_packages,setup

setup(
    name="mcqgenerator",
    version="0.0.1",
    author='prasanna lakku',
    author_email="prasannalakku27@gmail.com",
    install_requires=["openai","langchain","streamlit","python-dotenv","PyPDF2"],
    packages=find_packages()
    )