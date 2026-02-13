class EmployeeRecord: 
    def _init_(self, line): 
        self.raw = line.strip()
        self.valid = False
        self.name = None
        self.age = None 
        self.salary = None
        self._parse()
        
    def _parse(self): 
        if not self.raw:
            return

        parts = self.raw.split(",")
        if len(parts) != 3:
            return 
        
        name, age_str, salary_str = parts
        
        try: 
            age = int(age_str)
            salary = float(salary_str)
        except ValueError:
            return
        
        self.name = name.strip()
        self.age = age
        self.salary = salary
        self.valid = True
        
        
class SalaryStats: 
    def _init_(self): 
        self.total_salary_over_40 = 0 
        self.count_over_40 = 0 
        self.invalid_rows = 0 
        self.top_salaries = []
        
    def add_record(self, record: EmployeeRecord):
        if not record.valid: 
            self.invalid_rows += 1 
            return
        
        if record.age > 40: 
            self.total_salary_over_40 += record.salary 
            self.count_over_40 += 1 
            
        self._update_top_salaries(record.salary)
        
    def _update_top_salaries(self, salary):
        self.top_salaries.append(salary)
        self.top_salaries = sorted(self.top_salaries, reverse=True)[:5]
        
    def get_average_over_40(self): 
        if self.count_over_40 == 0: 
            return 0 
        return self.total_salary_over_40 / self.count_over_40
    
    
class CSVProcessor: 
    def _init_(self, filepath): 
        self.filepath = filepath
        self.stats = SalaryStats()
        
    def process(self): 
        with open(self.filepath, "r") as f:
            header = f.readline()   # skip header
            
            for line in f: 
                record = EmployeeRecord(line)
                self.stats.add_record(record)
                
        return { 
            "average_salary_over_40": self.stats.get_average_over_40(),
            "top_5_salaries": self.stats.top_salaries,
            "invalid_rows": self.stats.invalid_rows
        }


processor = CSVProcessor(r"employee.csv")
result = processor.process()
print(result)