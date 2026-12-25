# test_indigomesh.py
"""
Tests for IndigoMesh module.
"""

import unittest
from indigomesh import IndigoMesh

class TestIndigoMesh(unittest.TestCase):
    """Test cases for IndigoMesh class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = IndigoMesh()
        self.assertIsInstance(instance, IndigoMesh)
        
    def test_run_method(self):
        """Test the run method."""
        instance = IndigoMesh()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
