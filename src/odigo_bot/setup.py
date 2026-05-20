from setuptools import find_packages, setup
import os
from glob import glob
package_name = 'odigo_bot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/odigo_bot']),
        ('share/odigo_bot', ['package.xml']),
        (os.path.join('share','odigo_bot','launch'),glob('launch/*.py')),
        (os.path.join('share','odigo_bot','urdf'),glob('urdf/*')),
        (os.path.join('share', package_name, 'config'), glob('config/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='adyy',
    maintainer_email='adityadahake04@outlook.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
