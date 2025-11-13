

# Import the modules from the package
from mypackage import DataProcessor, DisplayFormatter, Calculator

def main():
  
    
    print("=" * 60)
    print("Python Package Demonstration")
    print("=" * 60)
    print()
    
    # ========== Data Processor Module ==========
    print(DisplayFormatter.display_with_border("Data Processor Module", "="))
    print()
    
    # Create sample data
    sample_data = [10, 15, 20, 25, 30, 35, 40, 45, 50, 7, 13, 21]
    print(f"Original Data: {DisplayFormatter.format_list(sample_data)}")
    print()
    
    # Initialize DataProcessor
    processor = DataProcessor(sample_data)
    
    # Filter even numbers
    even_numbers = processor.filter_even_numbers()
    print(f"Even Numbers: {DisplayFormatter.format_list(even_numbers)}")
    
    # Filter odd numbers
    odd_numbers = processor.filter_odd_numbers()
    print(f"Odd Numbers: {DisplayFormatter.format_list(odd_numbers)}")
    
    # Sort data
    sorted_asc = processor.sort_data(reverse=False)
    print(f"Sorted (Ascending): {DisplayFormatter.format_list(sorted_asc)}")
    
    sorted_desc = processor.sort_data(reverse=True)
    print(f"Sorted (Descending): {DisplayFormatter.format_list(sorted_desc)}")
    
    # Calculate statistics
    stats = processor.get_statistics()
    print("\nStatistics:")
    print(DisplayFormatter.format_dict(stats))
    
    # ========== Calculator Module ==========
    print("\n" + DisplayFormatter.display_with_border("Calculator Module", "="))
    print()
    
    # Initialize Calculator
    calc = Calculator()
    
    # Perform various calculations
    print("Basic Operations:")
    print(f"10 + 5 = {calc.add(10, 5)}")
    print(f"10 - 5 = {calc.subtract(10, 5)}")
    print(f"10 * 5 = {calc.multiply(10, 5)}")
    print(f"10 / 5 = {calc.divide(10, 5)}")
    print(f"2 ^ 8 = {calc.power(2, 8)}")
    print(f"√64 = {calc.square_root(64)}")
    print(f"5! = {calc.factorial(5)}")
    print(f"25 is {calc.percentage(25, 100)}% of 100")
    
    # ========== Display Formatter Module ==========
    print("\n" + DisplayFormatter.display_with_border("Display Formatter Module", "="))
    print()
    
    # Format as numbered list
    fruits = ["Apple", "Banana", "Cherry", "Date", "Elderberry"]
    print("Numbered List:")
    print(DisplayFormatter.format_numbered_list(fruits))
    
    # Format as table
    student_data = [
        ["Alice", 25, "A"],
        ["Bob", 23, "B"],
        ["Charlie", 24, "A+"]
    ]
    print("Table Format:")
    print(DisplayFormatter.format_table(student_data, headers=["Name", "Age", "Grade"]))
    
    # ========== Combined Usage ==========
    print("\n" + DisplayFormatter.display_with_border("Combined Usage Example", "="))
    print()
    
    # Process data, calculate, and display
    numbers = [12, 15, 18, 21, 24, 27, 30]
    proc = DataProcessor(numbers)
    
    # Calculate sum and average
    total = proc.calculate_sum()
    average = proc.calculate_average()
    
    # Use calculator for additional operations
    squared_avg = calc.power(average, 2)
    percentage_of_total = calc.percentage(average, total)
    
    # Display results
    results = {
        "Numbers": DisplayFormatter.format_list(numbers),
        "Sum": total,
        "Average": round(average, 2),
        "Average Squared": round(squared_avg, 2),
        "Average as % of Total": round(percentage_of_total, 2)
    }
    
    print("Combined Results:")
    print(DisplayFormatter.format_dict(results))
    
    print("\n" + "=" * 60)
    print("Package demonstration completed!")
    print("=" * 60)

if __name__ == "__main__":
    main()

