#!/usr/bin/env python3
"""
Tests unitaires pour la calculatrice
"""

import unittest
from calculator import add, subtract, multiply, divide, power

class TestCalculator(unittest.TestCase):
    """Tests pour les fonctions de la calculatrice"""
    
    def test_add(self):
        """Test addition"""
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(2.5, 3.5), 6.0)
    
    def test_subtract(self):
        """Test soustraction"""
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 5), -5)
        self.assertEqual(subtract(-1, -1), 0)
    
    def test_multiply(self):
        """Test multiplication"""
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(0, 5), 0)
        self.assertEqual(multiply(-2, 3), -6)
        self.assertEqual(multiply(2.5, 2), 5.0)
    
    def test_divide(self):
        """Test division"""
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(5, 2), 2.5)
        self.assertEqual(divide(0, 5), 0)
        
        # Test division par zéro
        with self.assertRaises(ValueError):
            divide(5, 0)
    
    def test_power(self):
        """Test puissance"""
        self.assertEqual(power(2, 3), 8)
        self.assertEqual(power(5, 0), 1)
        self.assertEqual(power(3, 2), 9)
        self.assertEqual(power(4, 0.5), 2)

if __name__ == '__main__':
    unittest.main()