from setuptools import setup
from wheel.bdist_wheel import bdist_wheel

setup(
       name='mao',
       version='1',
       packages=['your_package'],
       package_data={'': ['*.py']},
       include_package_data=True,
   )

class bdist_wheel_no_egg(bdist_wheel):
    def finalize_options(self):
        bdist_wheel.finalize_options(self)
        self.root_is_pure = False

bdist_wheel_no_egg()