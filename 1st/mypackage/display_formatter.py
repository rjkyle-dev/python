   

class DisplayFormatter:
    
    
    @staticmethod
    def format_table(data, headers=None):
       
        if not data:
            return "No data to display"
        
        if headers:
            # Format with headers
            result = " | ".join(str(h).center(15) for h in headers) + "\n"
            result += "-" * (len(headers) * 18) + "\n"
            for row in data:
                if isinstance(row, (list, tuple)):
                    result += " | ".join(str(item).center(15) for item in row) + "\n"
                else:
                    result += str(row).center(15) + "\n"
        else:
            # Format without headers
            for item in data:
                result = "\n".join(str(item) for item in data)
                return result
        
        return result
    
    @staticmethod
    def format_list(data, separator=", "):
        
        return separator.join(str(item) for item in data)
    
    @staticmethod
    def format_dict(data_dict):
        
        result = ""
        for key, value in data_dict.items():
            result += f"{key}: {value}\n"
        return result
    
    @staticmethod
    def format_numbered_list(data):
        
        result = ""
        for i, item in enumerate(data, 1):
            result += f"{i}. {item}\n"
        return result
    
    @staticmethod
    def display_with_border(text, border_char="="):
        
        lines = text.split('\n')
        max_length = max(len(line) for line in lines) if lines else 0
        border = border_char * (max_length + 4)
        
        result = border + "\n"
        for line in lines:
            result += f"{border_char} {line:<{max_length}} {border_char}\n"
        result += border
        
        return result

