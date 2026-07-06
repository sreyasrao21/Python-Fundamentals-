# packages -> related modules organized in directories, they help in structuring large projects and code reusability
# package = python files(modules) + __init__.py file 
# we can install external packages using pip, i.e python package installer
# __init__.py is a special file which runs when a package runs (package initialization file), although no longer mandated by modern python
#pip installs packages from python package index (PyPI)
#sys.modules holds packages and modules, pip verifies existince with sys.modules
#import runs the code present in the module once from top to down, then the methods and variables get cached which can be called later
'''
relative imports
 . => same directory
 .. => parent directory
 ... => grandparent directory
so instead of
from day-3.modules_prac import add
we can just write
from .module_prac import add

Absolute import is preferred over relative import since it enhances readability
'''