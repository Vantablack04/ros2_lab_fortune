import os
from glob import glob
from setuptools import setup

package_name = 'fleet_manager'

setup(
    name=package_name,
    version='1.0.0',
    packages=[package_name],
    data_files=[
        # Register package with ROS2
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
    description='Flotte multi-robots simulée : robots paramétrables (éclaireur, transporteur, nettoyeur), supervision, tableau de bord et arrêt d\'urgence.',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            # Format: 'command_name = package.module:function'
            'robot_simulator = fleet_manager.robot_simulator:main',
            'fleet_monitor = fleet_manager.fleet_monitor:main',
            'emergency_stop = fleet_manager.emergency_stop:main',
            'fleet_dashboard = fleet_manager.fleet_dashboard:main',
        ],
    },
)
