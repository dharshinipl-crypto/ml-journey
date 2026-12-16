import json

score_log={
    "model":"Logistic Regression",
    "f1_score":0.84
    }

with open("score_log.json","w") as f:
    json.dump(score_log,f,indent=4)

try:
    with open("score_log.json","r") as f:
        content=json.load(f)
    print(type(content))
    print(content)
except FileNotFoundError:
    print("file not found")
finally:
    print("end of code")