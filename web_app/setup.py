from setuptools import setup, find_packages

setup(
    name='apk-malware-detector',
    version='1.0.0',
    description='Web application for detecting malicious Android applications',
    author='Your Name',
    author_email='your.email@example.com',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'Flask>=2.3.2',
        'Werkzeug>=2.3.6',
    ],
    entry_points={
        'console_scripts': [
            'apk-detector=web_app.app:main',
        ],
    },
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'Intended Audience :: Education',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
    ],
    python_requires='>=3.8',
)