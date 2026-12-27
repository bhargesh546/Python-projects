# Here will build a simple budget app that tracks spending in different categories and can show the relative spending percentage on a graph.

class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({'amount': amount, 'description': description})
        
    
    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        return False
    
    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        return True

    def __str__(self):
        output = f"{self.name:*^30}\n"
        
        for item in self.ledger:
            output += f"{item['description']:<23.23}{item['amount']:>7.2f}\n"
        
        output += f"Total: {self.get_balance():.2f}"

        return output
            

def create_spend_chart(categories):
    output = "Percentage spent by category\n"
    spent = []
    
    for category in categories:
        total = 0
        
        for item in category.ledger:
            if item['amount'] < 0:
                total += abs(item['amount'])
        spent.append(total)

    total_spent = sum(spent)

    percentages = []

    for amount in spent:
        if total_spent != 0:
            percentage = int((amount/total_spent) * 100)
            percentage = (percentage // 10) * 10
        else:
            percentage = 0
        
        percentages.append(percentage)

    # Creating vertical bars
    for i in range(100, -1, -10):
        output += f"{i:>3}| "

        for percentage in percentages:
            if percentage >= i:
                output += "o  "
            else:
                output += "   "

        output += "\n"
    
    # Creating horizontal line
    output += "    " + "-" * (len(categories) * 3 + 1)

    # Find longest category name
    max_length = max(len(category.name) for category in categories)

    for i in range(max_length):
        output += "\n     "

        for category in categories:
            if i < len(category.name):
                output += category.name[i] + "  "
            else:
                output += "   "
    
    return output


