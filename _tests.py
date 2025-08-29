# tests.py

import unittest
from functions.get_files_info import get_files_info

class TestGetFilesInfo(unittest.TestCase):
    def setUp(self):
        self.get_files_info = get_files_info

    def test_calculator_root_dir(self):
        result = self.get_files_info("calculator", "lorem.txt")
        expected = f"- tests.py: file_size=1343 bytes, is_dir=False\n- main.py: file_size=576 bytes, is_dir=False\n- pkg: file_size=160 bytes, is_dir=True"
        print("Result for current directory:")
        print(result)
        self.assertEqual(result, expected)

    def test_calculator_pkg_dir(self):
        result = self.get_files_info("calculator", "pkg")
        expected = f"- render.py: file_size=768 bytes, is_dir=False\n- __pycache__: file_size=96 bytes, is_dir=True\n- calculator.py: file_size=1739 bytes, is_dir=False"
        print("Result for 'pkg' directory:")
        print(result)
        self.assertEqual(result, expected)

    def test_invalid_bin_dir(self):
        result = self.get_files_info("calculator", "/bin")
        print("Result for '/bin' directory:")
        print(result)
        self.assertEqual(result, 'Error: Cannot list "/bin" as it is outside the permitted working directory')

    def test_invalid_parent_dir(self):
        result = self.get_files_info("calculator", "../")
        print("Result for '../' directory:")
        print(result)
        self.assertEqual(result, 'Error: Cannot list "../" as it is outside the permitted working directory')

if __name__ == "__main__":
    unittest.main()
    