import json 
import os

class Habit:
    def __init__(self, name, count=0):
        self.name = name
        self.count = count
    
    def get_name(self):
        return self.name
    
    def get_count(self):
        return self.count
    
    def check_in(self):
        self.count += 1
    
    def get_type_info(self):
        return "vanlig vana"
    
    def to_dict(self):
        return {
            "type": "Habit",
            "name": self.name,
            "count": self.count
        }
    
    class Limithabit(Habit):
        def __init__(self, name, count=0, max_limit=2):
            super().__init__(name, count)
            self.max_limit = max_limit

        def get_max_limit(self):
            return self.max_limit
        
        def check_in(self):
            if self.count < self.max_limit:
                self.count += 1
                return True
            return False