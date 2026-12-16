import json

class ModelLogger:

    def __init__(self,model_name,log_file):
        self.model_name=model_name
        self.log_file=log_file

    def save_score(self,score):
        data={"model":self.model_name,"score":score}
        try:
            with open(self.log_file,"w") as f:
                json.dump(data,f,indent=4)
        except OSError:
            print(f"cannot able to open the {self.log_file} file")
        finally:
            print("end of dump method")
    def load_score(self):
        try:
            with open(self.log_file,"r") as f:
                content=json.load(f)
            print(content)
            print(f"score:{content['score']}")
        except FileNotFoundError:
            print("file not found")
        finally:
            print("end of load method")
model=ModelLogger("LogisticRegression","log.json")
model.save_score(0.86)
model.load_score()