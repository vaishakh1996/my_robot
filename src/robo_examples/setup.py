import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'robo_examples'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='vaishakh',
    maintainer_email='pvaishakh96@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': ['simple_service_server = robo_examples.simple_service_server:main','simple_service_client = robo_examples.simple_service_client:main','simple_moveit_interface = robo_examples.simple_moveit_interface:main',],
    },
)
