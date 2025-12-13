import unittest
from fs_functions import directory_builder

class TestFSFunctions(unittest.TestCase):

    def test_eq(self):
        
        files = directory_builder("static/", "/home/arranc/workspace/github.com/arranchilles/static-site-generator/public/")
        self.assertEqual(files , None)

    def test_not_eq(self):

        pass

    def test_raise_error(self):
  
        pass
