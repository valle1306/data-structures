"""
Pairing Heap Implementation for Priority Queue Operations
This module implements a min-heap using a pairing heap structure.
"""

class PairingNode:
    """Node class for Pairing Heap."""
    
    def __init__(self, value, node_id):
        """Initialize a node with a value and unique ID."""
        self.value = value
        self.node_id = node_id
        self.children = []
        self.parent = None


class PairingHeap:
    """
    Pairing Heap implementation with support for:
    - insert: Add a new element
    - delete_min: Remove and return the minimum element
    - decrease_key: Decrease the value of an element
    
    Pairing heaps use a two-phase pairing process during delete operations,
    providing excellent practical performance with amortized O(log n) complexity.
    """
    
    def __init__(self):
        """Initialize an empty pairing heap."""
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
        Merge two pairing heaps.
        Time Complexity: O(1)
        """
        if h1 is None:
            return h2
        if h2 is None:
            return h1
        
        # Make the node with smaller value the root
        if h1.value <= h2.value:
            h2.parent = h1
            h1.children.append(h2)
            return h1
        else:
            h1.parent = h2
            h2.children.append(h1)
            return h2
    
    def insert(self, value):
        """
        Insert a new value into the heap.
        Time Complexity: O(1)
        """
        new_node = PairingNode(value, self.next_id)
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
        
        # Merge children using two-pass pairing
        self.root = self._merge_pairs(self.root.children)
        if self.root is not None:
            self.root.parent = None
        
        self.size -= 1
        return min_val
    
    def _merge_pairs(self, children):
        """
        Merge a list of children using two-pass pairing strategy.
        Time Complexity: O(log n) amortized
        """
        if not children:
            return None
        
        if len(children) == 1:
            children[0].parent = None
            return children[0]
        
        # First pass: pair adjacent children from left to right
        merged = []
        i = 0
        while i < len(children):
            if i + 1 < len(children):
                merged.append(self._merge(children[i], children[i + 1]))
                i += 2
            else:
                merged.append(children[i])
                i += 1
        
        # Second pass: merge all pairs from right to left
        result = merged[-1]
        for i in range(len(merged) - 2, -1, -1):
            result = self._merge(merged[i], result)
        
        return result
    
    def decrease_key(self, old_value, new_value):
        """
        Decrease the value of an element in the heap.
        For simplicity, we remove and reinsert with the new value.
        Time Complexity: O(n) for finding, O(log n) for operations
        """
        if new_value > old_value:
            raise ValueError("New value must be less than old value")
        
        # Find and remove the node with old_value
        node_id = None
        for nid, node in self.node_map.items():
            if node.value == old_value:
                node_id = nid
                break
        
        if node_id is None:
            raise ValueError(f"Value {old_value} not found in heap")
        
        node = self.node_map[node_id]
        
        # If it's the root, just update the value
        if node.parent is None and node == self.root:
            node.value = new_value
            return
        
        # Otherwise, cut from parent and update value
        if node.parent is not None:
            parent = node.parent
            parent.children.remove(node)
            node.parent = None
        
        # Update the value
        node.value = new_value
        
        # Merge back to root
        self.root = self._merge(self.root, node)
    
    def peek(self):
        """Return the minimum element without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty heap")
        return self.root.value
    
    def get_all_elements(self):
        """Return a list of all elements in the heap."""
        elements = []
        self._collect_all(self.root, elements)
        return elements
    
    def _collect_all(self, node, elements):
        """Collect all elements from the heap."""
        if node is None:
            return
        
        elements.append(node.value)
        for child in node.children:
            self._collect_all(child, elements)
