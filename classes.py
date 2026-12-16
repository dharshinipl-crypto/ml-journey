class dataset:

    def __init__(self,name,rows):
        self.name=name
        self.rows=rows

    def check_size(self):
        if self.rows>=1000:
            print(f"{self.name} has enough data for training.")
        else:
            print(f"{self.name} is too small, collect more data.")

data1=dataset("dataset_1",2500)
data2=dataset("dataset_2",400)

data1.check_size()
data2.check_size()