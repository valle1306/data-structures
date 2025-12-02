"""
Binary Heap Implementation for Priority Queue Operations
This module implements a min-heap using a binary heap structure.
"""

class BinaryHeap:
    """
    Binary Min-Heap implementation with support for:
    - insert: Add a new element
    - delete_min: Remove and return the minimum element
    - decrease_key: Decrease the value of an element
    """
    
    def __init__(self):
        """Initialize an empty binary heap."""
        self.heap = []
        self.ids = []  # Parallel array storing unique IDs
        self.next_id = 0
        self.position_map = {}  # Maps IDs to their positions for decrease_key
        self.value_to_id = {}  # Maps values to their IDs
        
    def __len__(self):
        """Return the number of elements in the heap."""
        return len(self.heap)
    
    def is_empty(self):
        """Check if the heap is empty."""
        return len(self.heap) == 0
    
    def _parent(self, i):
        """Return the parent index of node at index i."""
        return (i - 1) // 2
    
    def _left_child(self, i):
        """Return the left child index of node at index i."""
        return 2 * i + 1
    
    def _right_child(self, i):
        """Return the right child index of node at index i."""
        return 2 * i + 2
    
    def _swap(self, i, j):
        """Swap elements at indices i and j."""
        # Update position map
        self.position_map[self.ids[i]] = j
        self.position_map[self.ids[j]] = i
        # Swap in heap and ids
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.ids[i], self.ids[j] = self.ids[j], self.ids[i]
    
    def _bubble_up(self, i):
        """Move element at index i up to maintain heap property."""
        while i > 0:
            parent = self._parent(i)
            if self.heap[i] < self.heap[parent]:
                self._swap(i, parent)
                i = parent
            else:
                break
    
    def _bubble_down(self, i):
        """Move element at index i down to maintain heap property."""
        n = len(self.heap)
        while True:
            smallest = i
            left = self._left_child(i)
            right = self._right_child(i)
            
            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left
            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right
            
            if smallest != i:
                self._swap(i, smallest)
                i = smallest
            else:
                break
    
    def insert(self, value):
        """
        Insert a new value into the heap.
        Time Complexity: O(log n)
        """
        node_id = self.next_id
        self.next_id += 1
        
        self.heap.append(value)
        self.ids.append(node_id)
        index = len(self.heap) - 1
        self.position_map[node_id] = index
        self.value_to_id[value] = node_id
        self._bubble_up(index)
    
    def delete_min(self):
        """
        Remove and return the minimum element from the heap.
        Time Complexity: O(log n)
        """
        if self.is_empty():
            raise IndexError("delete_min from empty heap")
        
        min_val = self.heap[0]
        min_id = self.ids[0]
        del self.position_map[min_id]
        if min_val in self.value_to_id and self.value_to_id[min_val] == min_id:
            del self.value_to_id[min_val]
        
        if len(self.heap) == 1:
            self.heap.pop()
            self.ids.pop()
        else:
            # Move last element to root
            self.heap[0] = self.heap.pop()
            self.ids[0] = self.ids.pop()
            self.position_map[self.ids[0]] = 0
            self._bubble_down(0)
        
        return min_val
    
    def decrease_key(self, old_value, new_value):
        """
        Decrease the value of an element in the heap.
        Time Complexity: O(log n)
        """
        if old_value not in self.value_to_id:
            raise ValueError(f"Value {old_value} not found in heap")
        
        if new_value > old_value:
            raise ValueError("New value must be less than old value")
        
        # Get the ID and position of old value
        node_id = self.value_to_id[old_value]
        pos = self.position_map[node_id]
        
        # Remove old value from value_to_id map
        del self.value_to_id[old_value]
        
        # Update heap with new value
        self.heap[pos] = new_value
        self.value_to_id[new_value] = node_id
        
        # Bubble up the decreased value
        self._bubble_up(pos)
    
    def peek(self):
        """Return the minimum element without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty heap")
        return self.heap[0]
    
    def get_all_elements(self):
        """Return a copy of all elements in the heap."""
        return self.heap.copy()
