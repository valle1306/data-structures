"""
Performance Testing Suite for Heap Implementations
This module provides comprehensive testing and benchmarking for Binary, Skew, and Pairing heaps.
"""

import time
import random
import sys
from binary_heap import BinaryHeap
from skew_heap import SkewHeap
from pairing_heap import PairingHeap


class PerformanceTester:
    """Test and benchmark heap implementations."""
    
    def __init__(self):
        """Initialize the performance tester."""
        self.results = {
            'Binary Heap': {},
            'Skew Heap': {},
            'Pairing Heap': {}
        }
    
    def create_heap(self, heap_type):
        """Create a heap instance of the specified type."""
        if heap_type == 'Binary Heap':
            return BinaryHeap()
        elif heap_type == 'Skew Heap':
            return SkewHeap()
        elif heap_type == 'Pairing Heap':
            return PairingHeap()
        else:
            raise ValueError(f"Unknown heap type: {heap_type}")
    
    def test_insert_operations(self, heap_type, data, description):
        """
        Test insert operations and measure performance.
        Returns: (time_taken, operations_per_second)
        """
        heap = self.create_heap(heap_type)
        
        start_time = time.perf_counter()
        for value in data:
            heap.insert(value)
        end_time = time.perf_counter()
        
        time_taken = end_time - start_time
        ops_per_sec = len(data) / time_taken if time_taken > 0 else 0
        
        return time_taken, ops_per_sec, heap
    
    def test_delete_min_operations(self, heap_type, data, description):
        """
        Test delete_min operations and measure performance.
        Returns: (time_taken, operations_per_second)
        """
        # First build the heap
        heap = self.create_heap(heap_type)
        for value in data:
            heap.insert(value)
        
        # Now test delete_min operations
        start_time = time.perf_counter()
        while not heap.is_empty():
            heap.delete_min()
        end_time = time.perf_counter()
        
        time_taken = end_time - start_time
        ops_per_sec = len(data) / time_taken if time_taken > 0 else 0
        
        return time_taken, ops_per_sec
    
    def test_mixed_operations(self, heap_type, data, description):
        """
        Test mixed operations (insert, delete_min, decrease_key).
        Returns: (time_taken, operations_count)
        """
        heap = self.create_heap(heap_type)
        operation_count = 0
        
        start_time = time.perf_counter()
        
        # Insert half of the data
        half = len(data) // 2
        for i in range(half):
            heap.insert(data[i])
            operation_count += 1
        
        # Perform some delete_min operations
        for _ in range(min(100, len(heap) // 4)):
            if not heap.is_empty():
                heap.delete_min()
                operation_count += 1
        
        # Insert the rest
        for i in range(half, len(data)):
            heap.insert(data[i])
            operation_count += 1
        
        # Perform decrease_key operations on some elements
        elements = heap.get_all_elements()
        for _ in range(min(100, len(elements) // 10)):
            if elements:
                try:
                    idx = random.randint(0, len(elements) - 1)
                    old_val = elements[idx]
                    new_val = old_val - random.randint(1, 10)
                    if new_val >= 0:
                        heap.decrease_key(old_val, new_val)
                        operation_count += 1
                        elements[idx] = new_val
                except (ValueError, IndexError):
                    pass
        
        # Delete remaining elements
        while not heap.is_empty():
            heap.delete_min()
            operation_count += 1
        
        end_time = time.perf_counter()
        
        time_taken = end_time - start_time
        ops_per_sec = operation_count / time_taken if time_taken > 0 else 0
        
        return time_taken, ops_per_sec
    
    def run_comprehensive_tests(self):
        """Run comprehensive performance tests on all heap types."""
        
        print("=" * 80)
        print("COMPREHENSIVE HEAP PERFORMANCE ANALYSIS")
        print("=" * 80)
        print()
        
        test_sizes = [100, 500, 1000, 5000, 10000]
        heap_types = ['Binary Heap', 'Skew Heap', 'Pairing Heap']
        
        # Test 1: Random data insertions
        print("\n" + "=" * 80)
        print("TEST 1: INSERT OPERATIONS - RANDOM DATA")
        print("=" * 80)
        for size in test_sizes:
            print(f"\n--- Testing with {size} elements ---")
            data = [random.randint(1, 10000) for _ in range(size)]
            
            for heap_type in heap_types:
                time_taken, ops_per_sec, _ = self.test_insert_operations(
                    heap_type, data, f"Random {size}"
                )
                print(f"{heap_type:15s}: {time_taken:.6f}s ({ops_per_sec:,.0f} ops/sec)")
                
                key = f"insert_random_{size}"
                if key not in self.results[heap_type]:
                    self.results[heap_type][key] = {}
                self.results[heap_type][key]['time'] = time_taken
                self.results[heap_type][key]['ops_per_sec'] = ops_per_sec
        
        # Test 2: Sorted data insertions
        print("\n" + "=" * 80)
        print("TEST 2: INSERT OPERATIONS - SORTED DATA")
        print("=" * 80)
        for size in test_sizes:
            print(f"\n--- Testing with {size} elements ---")
            data = list(range(size))
            
            for heap_type in heap_types:
                time_taken, ops_per_sec, _ = self.test_insert_operations(
                    heap_type, data, f"Sorted {size}"
                )
                print(f"{heap_type:15s}: {time_taken:.6f}s ({ops_per_sec:,.0f} ops/sec)")
                
                key = f"insert_sorted_{size}"
                if key not in self.results[heap_type]:
                    self.results[heap_type][key] = {}
                self.results[heap_type][key]['time'] = time_taken
                self.results[heap_type][key]['ops_per_sec'] = ops_per_sec
        
        # Test 3: Reverse-sorted data insertions
        print("\n" + "=" * 80)
        print("TEST 3: INSERT OPERATIONS - REVERSE-SORTED DATA")
        print("=" * 80)
        for size in test_sizes:
            print(f"\n--- Testing with {size} elements ---")
            data = list(range(size, 0, -1))
            
            for heap_type in heap_types:
                time_taken, ops_per_sec, _ = self.test_insert_operations(
                    heap_type, data, f"Reverse {size}"
                )
                print(f"{heap_type:15s}: {time_taken:.6f}s ({ops_per_sec:,.0f} ops/sec)")
                
                key = f"insert_reverse_{size}"
                if key not in self.results[heap_type]:
                    self.results[heap_type][key] = {}
                self.results[heap_type][key]['time'] = time_taken
                self.results[heap_type][key]['ops_per_sec'] = ops_per_sec
        
        # Test 4: Delete-min operations
        print("\n" + "=" * 80)
        print("TEST 4: DELETE-MIN OPERATIONS")
        print("=" * 80)
        for size in test_sizes:
            print(f"\n--- Testing with {size} elements ---")
            data = [random.randint(1, 10000) for _ in range(size)]
            
            for heap_type in heap_types:
                time_taken, ops_per_sec = self.test_delete_min_operations(
                    heap_type, data, f"Delete {size}"
                )
                print(f"{heap_type:15s}: {time_taken:.6f}s ({ops_per_sec:,.0f} ops/sec)")
                
                key = f"delete_min_{size}"
                if key not in self.results[heap_type]:
                    self.results[heap_type][key] = {}
                self.results[heap_type][key]['time'] = time_taken
                self.results[heap_type][key]['ops_per_sec'] = ops_per_sec
        
        # Test 5: Mixed operations
        print("\n" + "=" * 80)
        print("TEST 5: MIXED OPERATIONS (INSERT, DELETE-MIN, DECREASE-KEY)")
        print("=" * 80)
        for size in test_sizes:
            print(f"\n--- Testing with {size} elements ---")
            data = [random.randint(1, 10000) for _ in range(size)]
            
            for heap_type in heap_types:
                time_taken, ops_per_sec = self.test_mixed_operations(
                    heap_type, data, f"Mixed {size}"
                )
                print(f"{heap_type:15s}: {time_taken:.6f}s ({ops_per_sec:,.0f} ops/sec)")
                
                key = f"mixed_{size}"
                if key not in self.results[heap_type]:
                    self.results[heap_type][key] = {}
                self.results[heap_type][key]['time'] = time_taken
                self.results[heap_type][key]['ops_per_sec'] = ops_per_sec
        
        print("\n" + "=" * 80)
        print("TESTING COMPLETE")
        print("=" * 80)
        
        return self.results
    
    def save_results_to_file(self, filename='performance_results.txt'):
        """Save detailed results to a text file."""
        with open(filename, 'w') as f:
            f.write("=" * 80 + "\n")
            f.write("HEAP PERFORMANCE TEST RESULTS\n")
            f.write("=" * 80 + "\n\n")
            
            for heap_type in self.results:
                f.write(f"\n{heap_type}\n")
                f.write("-" * 80 + "\n")
                for test_name, metrics in sorted(self.results[heap_type].items()):
                    f.write(f"{test_name:30s}: ")
                    f.write(f"Time={metrics['time']:.6f}s, ")
                    f.write(f"Ops/sec={metrics['ops_per_sec']:,.0f}\n")
        
        print(f"\nResults saved to {filename}")


def main():
    """Main function to run performance tests."""
    print("Starting Heap Performance Analysis...")
    print("This will test Binary Heap, Skew Heap, and Pairing Heap implementations.")
    print()
    
    tester = PerformanceTester()
    results = tester.run_comprehensive_tests()
    tester.save_results_to_file('performance_results.txt')
    
    return results


if __name__ == "__main__":
    results = main()
