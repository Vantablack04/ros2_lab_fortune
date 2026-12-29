from setuptools import find_packages, setup

package_name = 'service_practice'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Fortune NGOMA',
    maintainer_email='Vantablack04@users.noreply.github.com',
    description='Services ROS 2 autour de turtlesim : calcul, gestion des tortues (spawn, list, delete), lecture de pose, validation de mouvement et arrêt d\'urgence.',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'add_server = service_practice.add_server:main',
            'add_client = service_practice.add_client:main',
            'turtle_validator = service_practice.turtle_validator_server:main',
            'turtle_control = service_practice.turtle_control_client:main',
            'turtle_pose_server = service_practice.turtle_pose_server:main',
            'turtle_pose_client = service_practice.turtle_pose_client:main',
            'turtle_manager_server = service_practice.turtle_manager_server:main',
            'turtle_manager_client = service_practice.turtle_manager_client:main',
            'emergency_stop_server = service_practice.emergency_stop_server:main',
            'emergency_stop_client = service_practice.emergency_stop_client:main',


        ],
    },
)
