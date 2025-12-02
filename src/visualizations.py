"""
Visualization Module for Heap Performance Analysis
This module creates comprehensive charts and graphs for the performance test results.
"""

import matplotlib.pyplot as plt
import numpy as np
import json


class HeapVisualizer:
    """Create visualizations for heap performance data."""
    
    def __init__(self, results):
        """Initialize with performance test results."""
        self.results = results
        self.test_sizes = [100, 500, 1000, 5000, 10000]
        self.heap_types = ['Binary Heap', 'Skew Heap', 'Pairing Heap']
        self.colors = {
            'Binary Heap': '#2E86AB',
            'Skew Heap': '#A23B72',
            'Pairing Heap': '#F18F01'
        }
    
    def extract_data(self, operation_prefix):
        """Extract timing data for a specific operation across all sizes."""
        data = {heap_type: [] for heap_type in self.heap_types}
        
        for size in self.test_sizes:
            key = f"{operation_prefix}_{size}"
            for heap_type in self.heap_types:
                if key in self.results[heap_type]:
                    time_val = self.results[heap_type][key]['time']
                    data[heap_type].append(time_val * 1000)  # Convert to milliseconds
                else:
                    data[heap_type].append(0)
        
        return data
    
    def create_comparison_chart(self, operation_name, operation_prefix, filename):
        """Create a comparison chart for a specific operation."""
        data = self.extract_data(operation_prefix)
        
        fig, ax = plt.subplots(figsize=(12, 7))
        
        x = np.arange(len(self.test_sizes))
        width = 0.25
        
        for i, heap_type in enumerate(self.heap_types):
            offset = width * (i - 1)
            bars = ax.bar(x + offset, data[heap_type], width, 
                         label=heap_type, color=self.colors[heap_type], alpha=0.8)
            
            # Add value labels on bars
            for bar in bars:
                height = bar.get_height()
                if height > 0:
                    ax.text(bar.get_x() + bar.get_width()/2., height,
                           f'{height:.2f}',
                           ha='center', va='bottom', fontsize=8)
        
        ax.set_xlabel('Number of Elements', fontsize=12, fontweight='bold')
        ax.set_ylabel('Time (milliseconds)', fontsize=12, fontweight='bold')
        ax.set_title(f'{operation_name} Performance Comparison', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.set_xticks(x)
        ax.set_xticklabels(self.test_sizes)
        ax.legend(fontsize=10)
        ax.grid(True, alpha=0.3, linestyle='--')
        
        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"Saved: {filename}")
    
    def create_line_chart(self, operation_name, operation_prefix, filename):
        """Create a line chart showing performance trends."""
        data = self.extract_data(operation_prefix)
        
        fig, ax = plt.subplots(figsize=(12, 7))
        
        for heap_type in self.heap_types:
            ax.plot(self.test_sizes, data[heap_type], 
                   marker='o', linewidth=2.5, markersize=8,
                   label=heap_type, color=self.colors[heap_type])
        
        ax.set_xlabel('Number of Elements', fontsize=12, fontweight='bold')
        ax.set_ylabel('Time (milliseconds)', fontsize=12, fontweight='bold')
        ax.set_title(f'{operation_name} Performance Trend', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.legend(fontsize=11, loc='best')
        ax.grid(True, alpha=0.3, linestyle='--')
        
        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"Saved: {filename}")
    
    def create_operations_per_second_chart(self):
        """Create a chart comparing operations per second."""
        operations = [
            ('insert_random', 'Random Insert'),
            ('insert_sorted', 'Sorted Insert'),
            ('insert_reverse', 'Reverse Insert'),
            ('delete_min', 'Delete-Min'),
            ('mixed', 'Mixed Operations')
        ]
        
        fig, axes = plt.subplots(2, 3, figsize=(18, 10))
        axes = axes.flatten()
        
        for idx, (op_prefix, op_name) in enumerate(operations):
            ax = axes[idx]
            
            for heap_type in self.heap_types:
                ops_per_sec = []
                for size in self.test_sizes:
                    key = f"{op_prefix}_{size}"
                    if key in self.results[heap_type]:
                        ops_per_sec.append(self.results[heap_type][key]['ops_per_sec'])
                    else:
                        ops_per_sec.append(0)
                
                ax.plot(self.test_sizes, ops_per_sec, 
                       marker='o', linewidth=2, markersize=6,
                       label=heap_type, color=self.colors[heap_type])
            
            ax.set_xlabel('Elements', fontsize=10, fontweight='bold')
            ax.set_ylabel('Ops/Second', fontsize=10, fontweight='bold')
            ax.set_title(op_name, fontsize=11, fontweight='bold')
            ax.legend(fontsize=8)
            ax.grid(True, alpha=0.3)
            ax.ticklabel_format(style='plain', axis='y')
        
        # Hide the last subplot (we have 5 charts in 6 spaces)
        axes[5].axis('off')
        
        plt.suptitle('Operations Per Second Comparison', 
                    fontsize=16, fontweight='bold', y=0.995)
        plt.tight_layout()
        plt.savefig('heap_ops_per_second.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("Saved: heap_ops_per_second.png")
    
    def create_summary_heatmap(self):
        """Create a heatmap showing relative performance."""
        operations = ['insert_random', 'insert_sorted', 'insert_reverse', 'delete_min', 'mixed']
        op_labels = ['Random\nInsert', 'Sorted\nInsert', 'Reverse\nInsert', 'Delete\nMin', 'Mixed\nOps']
        
        # Use the largest test size (10000) for comparison
        size = 10000
        
        data_matrix = []
        for heap_type in self.heap_types:
            row = []
            for op in operations:
                key = f"{op}_{size}"
                if key in self.results[heap_type]:
                    time_val = self.results[heap_type][key]['time'] * 1000  # milliseconds
                    row.append(time_val)
                else:
                    row.append(0)
            data_matrix.append(row)
        
        data_matrix = np.array(data_matrix)
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        im = ax.imshow(data_matrix, cmap='RdYlGn_r', aspect='auto')
        
        ax.set_xticks(np.arange(len(op_labels)))
        ax.set_yticks(np.arange(len(self.heap_types)))
        ax.set_xticklabels(op_labels, fontsize=11)
        ax.set_yticklabels(self.heap_types, fontsize=11)
        
        # Add text annotations
        for i in range(len(self.heap_types)):
            for j in range(len(operations)):
                text = ax.text(j, i, f'{data_matrix[i, j]:.1f}ms',
                             ha="center", va="center", color="black", 
                             fontsize=10, fontweight='bold')
        
        ax.set_title(f'Performance Heatmap (10,000 Elements)\nLower values (greener) are better', 
                    fontsize=14, fontweight='bold', pad=20)
        
        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label('Time (milliseconds)', fontsize=11, fontweight='bold')
        
        plt.tight_layout()
        plt.savefig('heap_performance_heatmap.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("Saved: heap_performance_heatmap.png")
    
    def create_scalability_analysis(self):
        """Create charts showing how each heap scales with input size."""
        fig, axes = plt.subplots(1, 3, figsize=(18, 5))
        
        for idx, heap_type in enumerate(self.heap_types):
            ax = axes[idx]
            
            operations = [
                ('insert_random', 'Random Insert'),
                ('insert_sorted', 'Sorted Insert'),
                ('delete_min', 'Delete-Min'),
                ('mixed', 'Mixed Ops')
            ]
            
            for op_prefix, op_name in operations:
                times = []
                for size in self.test_sizes:
                    key = f"{op_prefix}_{size}"
                    if key in self.results[heap_type]:
                        times.append(self.results[heap_type][key]['time'] * 1000)
                    else:
                        times.append(0)
                
                ax.plot(self.test_sizes, times, marker='o', 
                       linewidth=2, markersize=6, label=op_name)
            
            ax.set_xlabel('Elements', fontsize=11, fontweight='bold')
            ax.set_ylabel('Time (ms)', fontsize=11, fontweight='bold')
            ax.set_title(heap_type, fontsize=12, fontweight='bold')
            ax.legend(fontsize=9)
            ax.grid(True, alpha=0.3)
        
        plt.suptitle('Scalability Analysis by Heap Type', 
                    fontsize=14, fontweight='bold', y=1.02)
        plt.tight_layout()
        plt.savefig('heap_scalability.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("Saved: heap_scalability.png")
    
    def create_all_visualizations(self):
        """Generate all visualization charts."""
        print("\n" + "="*80)
        print("GENERATING VISUALIZATIONS")
        print("="*80 + "\n")
        
        # Individual operation comparisons
        self.create_comparison_chart(
            'Random Data Insert', 'insert_random', 
            'heap_insert_random.png'
        )
        
        self.create_comparison_chart(
            'Sorted Data Insert', 'insert_sorted', 
            'heap_insert_sorted.png'
        )
        
        self.create_comparison_chart(
            'Reverse-Sorted Data Insert', 'insert_reverse', 
            'heap_insert_reverse.png'
        )
        
        self.create_comparison_chart(
            'Delete-Min Operations', 'delete_min', 
            'heap_delete_min.png'
        )
        
        self.create_comparison_chart(
            'Mixed Operations', 'mixed', 
            'heap_mixed_operations.png'
        )
        
        # Line charts
        self.create_line_chart(
            'Random Insert', 'insert_random', 
            'heap_insert_random_trend.png'
        )
        
        self.create_line_chart(
            'Delete-Min', 'delete_min', 
            'heap_delete_min_trend.png'
        )
        
        # Operations per second
        self.create_operations_per_second_chart()
        
        # Heatmap
        self.create_summary_heatmap()
        
        # Scalability
        self.create_scalability_analysis()
        
        print("\n" + "="*80)
        print("ALL VISUALIZATIONS GENERATED")
        print("="*80)


def load_results_from_tests(results):
    """Load results from test execution."""
    return results


def main():
    """Main function to generate visualizations."""
    # This would normally load from saved results
    # For now, we'll run the tests
    from performance_tests import PerformanceTester
    
    print("Running tests to generate visualizations...")
    tester = PerformanceTester()
    results = tester.run_comprehensive_tests()
    
    visualizer = HeapVisualizer(results)
    visualizer.create_all_visualizations()


if __name__ == "__main__":
    main()
