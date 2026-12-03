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
        return True
    
    def get_type_info(self):
        return "vanlig vana"
    
    def to_dict(self):
        return {
            "type": "Habit",
            "name": self.name,
            "count": self.count
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data.get("count", 0))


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
        
    def get_type_info(self):
        return "gränsvana"
    
    def to_dict(self):
        data = super().to_dict()
        data["type"] = "Limithabit"
        data["max_limit"] = self.max_limit
        return data
    
    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data.get("count", 0), data.get("max_limit", 2)) 


class Habitmanager:
    def __init__(self, filename="habits.json"):
        self.filename = filename
        self.habits = []
        self.load_from_json() 
    
    def add_habit(self, habit):
        self.habits.append(habit)
        self.save_to_json()

    def get_habits(self):
        return self.habits

    def save_to_json(self):
        data = [habit.to_dict() for habit in self.habits]
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def load_from_json(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.habits = []
                for habit_data in data:
                    if habit_data["type"] == "Habit":
                        habit = Habit.from_dict(habit_data)
                    elif habit_data["type"] == "Limithabit":
                        habit = Limithabit.from_dict(habit_data)
                    else:
                        continue
                    self.habits.append(habit)     
        except (FileNotFoundError, json.JSONDecodeError):
            self.habits = []