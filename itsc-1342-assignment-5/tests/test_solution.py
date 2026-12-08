# [Stacy Frady] - Assignment 5 Unit Tests
import sys, os
from typing import Literal
import unittest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'code')))
from solution import sanitize_ip_list

class TestSanitizeIpList(unittest.TestCase):
	def test_single_blocked_and_invalid_ip(self) -> None:
		"""Test that a single blocked IP and an invalid IP are handled correctly."""
		sample1 = ["192.168.1.1", "10.0.0.1", "invalid", "172.16.0.4"]
		expected1: list[str] = ["192.168.1.1", "10.0.0.1", "0.0.0.0", "172.16.0.4"] 
		self.assertEqual(sanitize_ip_list(sample1, "10.0.0.99"), expected1, "Failed Test 1: Check sanitizing logic")
	def test_consecutive_duplicate_blocked_ip(self) -> None:
		sample2 = ["10.0.0.1", "10.0.0.1", "192.168.1.50"]
		expected2: list[str] = ["192.168.1.50"]
		self.assertEqual(sanitize_ip_list(sample2, "10.0.0.1"), expected2, "Failed Test 2: Did all blocked entries get caught?")

	def test_original_list_unchanged(self) -> None:
		sample3 = ["10.0.0.5", "10.0.0.6"]
		original_sample3: tuple[Literal['10.0.0.5'], Literal['10.0.0.6']] = sample3 
		expected3: list[str] = ["10.0.0.5", "10.0.0.6"]    
		result = sanitize_ip_list(sample3, "10.0.0.99")
		self.assertEqual(result, expected3, "Failed Test 3: Check the sanitized result.")
		self.assertEqual(sample3, original_sample3, "Failed Test 3: Check that the original list is unchanged.")    
		
if __name__ == "__main__":
	unittest.main() 


    