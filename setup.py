from setuptools import setup,find_packages
setup(name="thermal-eye",version="2.0.0",author="bad-antics",description="Thermal imaging analysis and heat signature detection",packages=find_packages(where="src"),package_dir={"":"src"},python_requires=">=3.8")
