from setuptools import find_packages, setup

package_name = 'harisaki_pi'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='teruyukif0126',
    maintainer_email='339880182+teruyukif0126@users.noreply.github.com',
    description='Raspberry Pi hardware interface and real-robot control nodes for Harisaki robot',
    license='Apache-2.0',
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
