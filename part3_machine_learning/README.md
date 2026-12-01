# Smart City Traffic Analytics - Part 3 (Machine Learning)

This project develops an integrated AI solution to analyse traffic patterns, predict traffic volume, identify proxy traffic risk (documented proxy) and recommend suitable travel periods. It combines supervised and unsupervised learning, neural networks, explainable AI, MLflow, deployment simulation and responsible AI. Random Forest is the strongest regression candidate based on the previously reported results, subject to verification against the final notebooks.
the 




---

## 1. Project structure

```
part3_machine_learning/
├── deployment                    # access FastApi and sample_request.json
├── mlflow                        # mflow.db and experiment model from task 4 and task 6
├── model                         # model result for task 1,task 2,task 3,task 4 and task 6
├── monitoring                    # monitoring result for task 6
├── notebook                      # juypter notebook for task to task 6
├── recomendation_system          # recommandation and result for task 5
├── README.md
├── Smart_City_Traffic_Final_Capstone_Report.pdf
├── Task_4_Advanced AI Technique — MLflow.pdf
├── Task7_Responsible_and_Sustainable_AI.pdf
├── Smart_City_Traffic_Final_Capstone_Report.pdf
├── traffic_features.csv

```

---


## 2. How to run

load all the .ipynb file to jupyter notebook and run  


---use anaconda_prompt
Acess mlflow

1. go to project folder in cmd:cd C:\xxx\smart-city-traffic-capstone\part3_machine_learning\mlflow
---example C:\Users\Surface\Desktop\smart-city-traffic-capstone\part3_machine_learning\mlflow\
```bash
mlflow ui 
```
or
```bash
mlflow ui --backend-store-uri sqlite:///C:/xxx/part3_machine_learning/mlflow/mlflow.db
```
Access MLFlow via http://127.0.0.1:5000
if cannot display experiment on the http link above
check project folder is there any extra mlflow foder, delete the folder does not contain mlruns

deployment for FastAPI
1. go to project folder in cmd:cd C:\xxx\smart-city-traffic-capstone\part3_machine_learning\
```bash
uvicorn deployment.app:app --host 127.0.0.1 --port 8000
```
Access FastAPI via http://127.0.0.1:8000/docs

Select POST /predict → Try it out.

Click Execute

