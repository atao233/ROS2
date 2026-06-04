from setuptools import find_packages, setup

package_name = 'my_first_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
 (
    'share/my_first_pkg/launch',
    ['launch/my_launch.py']
),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='taotao',
    maintainer_email='taotao@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [ 'publisher = my_first_pkg.publisher:main',
        'subscriber = my_first_pkg.subscriber:main',
        ],
    },
)
