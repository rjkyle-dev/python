    

class DataProcessor:
    
    
    def __init__(self, data):
       
        self.data = data
    
    def filter_even_numbers(self):
      
        return [x for x in self.data if isinstance(x, (int, float)) and x % 2 == 0]
    
    def filter_odd_numbers(self):
       
        return [x for x in self.data if isinstance(x, (int, float)) and x % 2 != 0]
    
    def sort_data(self, reverse=False):
       
        return sorted(self.data, reverse=reverse)
    
    def calculate_sum(self):
      
        numeric_data = [x for x in self.data if isinstance(x, (int, float))]
        return sum(numeric_data)
    
    def calculate_average(self):
       
        numeric_data = [x for x in self.data if isinstance(x, (int, float))]
        if len(numeric_data) == 0:
            return 0
        return sum(numeric_data) / len(numeric_data)
    
    def get_statistics(self):
       
        numeric_data = [x for x in self.data if isinstance(x, (int, float))]
        if len(numeric_data) == 0:
            return {"count": 0, "sum": 0, "average": 0, "min": None, "max": None}
        
        return {
            "count": len(numeric_data),
            "sum": sum(numeric_data),
            "average": sum(numeric_data) / len(numeric_data),
            "min": min(numeric_data),
            "max": max(numeric_data)
        }

