"""
Skew Heap Implementation for Priority Queue Operations
This module implements a min-heap using a skew heap structure (self-adjusting heap).
"""

class SkewNode:
    """Node class for Skew Heap."""
    
    def __init__(self, value, node_id):
        """Initialize a node with a value and unique ID."""
        self.value = value
        self.node_id = node_id
        self.left = None
        self.right = None


class SkewHeap:
    """
    Skew Heap implementation (self-adjusting heap) with support for:
    - insert: Add a new element
    - delete_min: Remove and return the minimum element
    - decrease_key: Decrease the value of an element
    
    Skew heaps achieve balance through subtree swapping during merges,
    providing amortized O(log n) performance.
    """
    
    def __init__(self):
        """Initialize an empty skew heap."""
        self.root = None
        self.size = 0
        self.next_id = 0
        self.node_map = {}  # Maps node_id to nodes for decrease_key
    
    def __len__(self):
        """Return the number of elements in the heap."""
        return self.size
    
    def is_empty(self):
        """Check if the heap is empty."""
        return self.root is None
    
    def _merge(self, h1, h2):
        """
        Merge two skew heaps.
        Time Complexity: O(log n) amortized
        """
        if h1 is None:
            return h2
        if h2 is None:
            return h1
        
        # Ensure h1 has the smaller root
        if h1.value > h2.value:
            h1, h2 = h2, h1
        
        # Merge h2 with the right subtree of h1
        h1.right = self._merge(h1.right, h2)
        
        # Swap left and right children (skew heap property)
        h1.left, h1.right = h1.right, h1.left
        
        return h1
    
    def insert(self, value):
        """
        Insert a new value into the heap.
        Time Complexity: O(log n) amortized
        """
        new_node = SkewNode(value, self.next_id)
        self.node_map[self.next_id] = new_node
        self.next_id += 1
        self.root = self._merge(self.root, new_node)
        self.size += 1
    
    def delete_min(self):
        """
        Remove and return the minimum element from the heap.
        Time Complexity: O(log n) amortized
        """
        if self.is_empty():
            raise IndexError("delete_min from empty heap")
        
        min_val = self.root.value
        min_id = self.root.node_id
        del self.node_map[min_id]
        
        # Merge left and right subtrees
        self.root = self._merge(self.root.left, self.root.right)
        self.size -= 1
        
        return min_val
    
    def decrease_key(self, old_value, new_value):
        """
        Decrease the value of an element in the heap.
        For skew heap, we remove the old value and insert the new value.
        Time Complexity: O(n) for finding and removing, O(log n) for insert
        """
        if new_value > old_value:
            raise ValueError("New value must be less than old value")
        
        # Collect all elements except the one to decrease
        elements = []
        found = self._collect_and_remove(self.root, elements, old_value)
        
        if not found:
            raise ValueError(f"Value {old_value} not found in heap")
        
        # Rebuild heap
        self.root = None
        self.size = 0
        self.node_map.clear()
        self.next_id = 0
        
        # Insert all collected elements plus the new value
        for elem in elements:
            self.insert(elem)
        self.insert(new_value)
    
    def _collect_and_remove(self, node, elements, exclude_value):
        """Collect all elements from the heap except exclude_value (removes first occurrence)."""
        if node is None:
            return False
        
        found = False
        if node.value == exclude_value and not found:
            found = True
        else:
            elements.append(node.value)
        
        if not found:
            found = self._collect_and_remove(node.left, elements, exclude_value)
        else:
            self._collect_all_helper(node.left, elements)
            
        if not found:
            found = found or self._collect_and_remove(node.right, elements, exclude_value)
        else:
            self._collect_all_helper(node.right, elements)
            
        return found
    
    def _collect_all_helper(self, node, elements):
        """Helper to collect all elements from a subtree."""
        if node is None:
            return
        elements.append(node.value)
        self._collect_all_helper(node.left, elements)
        self._collect_all_helper(node.right, elements)
    
    def peek(self):
        """Return the minimum element without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty heap")
        return self.root.value
    
    def get_all_elements(self):
        """Return a list of all elements in the heap."""
        elements = []
        self._inorder_collect(self.root, elements)
        return elements
    
    def _inorder_collect(self, node, elements):
        """Collect all elements from the heap (inorder traversal)."""
        if node is None:
            return
        
        self._inorder_collect(node.left, elements)
        elements.append(node.value)
        self._inorder_collect(node.right, elements)
