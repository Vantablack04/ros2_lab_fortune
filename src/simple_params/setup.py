import os
from glob import glob
from setuptools import setup

package_name = 'simple_params'

setup(
    name=package_name,
    version='1.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # Install launch files
        (os.path.join('share', package_name, 'launch'),
         glob('launch/*.launch.py')),
        # Install config files
        (os.path.join('share', package_name, 'config'),
         glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Fortune NGOMA',
    maintainer_email='Vantablack04@users.noreply.github.com',
    description='Capteur de température simulé, réglé par paramètres ROS 2 et fichiers YAML (profils intérieur et extérieur).',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'temp_publisher = simple_params.temp_publisher:main',
        ],
    },
)
