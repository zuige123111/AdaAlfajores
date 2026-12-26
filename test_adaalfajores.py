# test_adaalfajores.py
"""
Tests for AdaAlfajores module.
"""

import unittest
from adaalfajores import AdaAlfajores

class TestAdaAlfajores(unittest.TestCase):
    """Test cases for AdaAlfajores class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AdaAlfajores()
        self.assertIsInstance(instance, AdaAlfajores)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AdaAlfajores()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
