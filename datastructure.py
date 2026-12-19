#1.Unique Tags & Count using no argument, with return
def count_unique_tags():
    tags=['python','pandas','numpy','python','sql','pandas']
    count=len(set(tags))#since sets eliminates duplicates
    return count
print("length of unique tags:",count_unique_tags())

#2.Price Discount Calculator using with argument, with return function
prices=[100,250,400,80,500]
def apply_discount(prices_list):
    discount=[price*0.9 for price in prices_list if price>200]
    return discount
print("prices with 10% discount :",apply_discount(prices))

#3.Student Scoreboard (zip + dict + enumerate + with arg no return)
names=['dharshini','deva','yogha']
marks=[78,89,88]
scoreboard=dict(zip(names,marks))

def show_scoreboard(scores):
    for rank,(names,marks) in enumerate(scoreboard.items(),start=1):
        print(f"{rank}.{names}->{marks}")
show_scoreboard(scoreboard) 

#4.Mini Sales Report (sum, min, max, sorted, no arg no return)
def print_sales_report():
    sales = [1200, 4500, 2300, 800, 3100]
    print("total sales:",sum(sales))
    print("minimum sales:",min(sales))
    print("maximum sales:",max(sales))
    print("sales report from highest to lowest:",sorted(sales,reverse=True))
print_sales_report()