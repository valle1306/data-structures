# Analyzing Binary Heap, Skew Heap, and Pairing Heap for Priority Queue Operations

## Project Overview

This project implements and empirically analyzes three heap-based priority queue data structures: Binary Heap, Skew Heap, and Pairing Heap. Through comprehensive performance testing across various workloads and data distributions, the project evaluates practical efficiency and compares empirical results with theoretical time complexity predictions.

## Project Structure

```
data-structures/
├── src/
│   ├── binary_heap.py          # Binary heap implementation
│   ├── skew_heap.py            # Skew heap implementation
│   ├── pairing_heap.py         # Pairing heap implementation
│   ├── performance_tests.py    # Comprehensive test suite
│   └── visualizations.py       # Chart and graph generation
├── figures/                    # Generated performance charts
├── results/
│   └── performance_results.txt # Detailed test results
├── docs/
│   ├── Heap_Analysis_Presentation.pptx
│   └── DSA Final Project Presentation (1).pdf
└── README.md
```

## Quick Start

### Prerequisites

Python 3.8 or higher with matplotlib, numpy, and python-pptx libraries.

### Installation

```bash
pip install matplotlib numpy python-pptx
```

### Running Tests

```bash
python src/performance_tests.py
python src/visualizations.py
```

## Key Findings

### Insert Operations (10,000 elements)
- **Pairing Heap: 8.27ms** - Best for random data
- **Binary Heap: 6.74ms** - Best for sorted data  
- **Skew Heap: 7.70ms** - Best for reverse-sorted data

### Delete-Min Operations (10,000 elements)
- **Skew Heap: 29.61ms** - Best performance
- **Pairing Heap: 68.15ms** - Good performance
- **Binary Heap: 99.30ms** - Slower but consistent

### Mixed Workloads (10,000 elements)
- **Binary Heap: 114.96ms** - Best with decrease-key
- **Pairing Heap: 130.78ms** - Competitive
- **Skew Heap: 2681.17ms** - Poor (due to decrease-key overhead)

## Visualizations Generated

1. **Insert Performance Charts** (random, sorted, reverse-sorted)
2. **Delete-Min Performance Charts**
3. **Mixed Operations Comparison**
4. **Operations Per Second Grid**
5. **Performance Heatmap**
6. **Scalability Analysis**

## Implementation Highlights

### Binary Heap
- Array-based storage for cache efficiency
- O(log n) all operations with position tracking
- Handles duplicate values with unique IDs

### Skew Heap
- Self-adjusting through unconditional swapping
- Simple merge-based operations
- No balancing information required

### Pairing Heap  
- Multi-way tree structure
- O(1) insert operation
- Two-pass pairing for delete-min

## Use Cases

### Choose Binary Heap for:
- Predictable performance requirements
- Frequent decrease-key operations
- Memory-constrained environments
- Sorted/partially sorted input

### Choose Skew Heap for:
- Frequent merge operations
- Unknown input distribution
- Rare decrease-key operations
- Implementation simplicity

### Choose Pairing Heap for:
- Insert-heavy workloads
- Good decrease-key performance needed
- Willing to accept complexity for speed
- Competitive programming

## Testing Methodology

**Test Sizes:** 100, 500, 1,000, 5,000, 10,000 elements

**Workload Types:**
- Random insertion
- Sorted insertion (ascending)
- Reverse-sorted insertion (descending)
- Delete-min extraction
- Mixed operations (insert + delete + decrease-key)

**Metrics:**
- Execution time (milliseconds)
- Operations per second
- Scalability with input size

## Key Insights

1. **No universal winner** - each heap excels in specific scenarios
2. **Implementation matters** - decrease-key strategy drastically affects performance
3. **Theory vs. practice** - cache effects and constants impact real-world results
4. **Data distribution** - input patterns significantly influence performance

## Author

Course: Data Structures and Algorithms  
Date: December 2024

## Acknowledgments

- Introduction to Algorithms (CLRS)
- Original research papers on Skew Heaps (Sleator & Tarjan) and Pairing Heaps (Fredman et al.)
- Python documentation
