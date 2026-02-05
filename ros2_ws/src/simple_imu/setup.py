from setuptools import find_packages, setup

package_name = 'simple_imu'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # --- 여기부터 추가 ---
        ('share/' + package_name + '/launch', ['launch/imu_ekf_launch.py']),
        ('share/' + package_name + '/simple_imu', ['simple_imu/ekf.yaml']),
        # -------------------
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='d201',
    maintainer_email='d201@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'driver = simple_imu.driver:main',
        ],
    },
)
