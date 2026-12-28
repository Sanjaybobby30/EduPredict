# EduPredict

[Try EduPredict in your browser](https://sanjaybobby30.github.io/EduPredict/)

Estimate a student's exam score from weekly study hours, attendance and a previous exam score. Move any slider to see the new estimate and how far it is from the previous score.

## Run the Streamlit app

From this directory, in a Python 3.12 environment, run

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open [localhost:8501](http://localhost:8501). No dataset, account or external API is needed for predictions. The browser and Python versions use the same full-precision parameters from [model.json](docs/model.json).

## Try these inputs

| Hours per week | Attendance | Previous score | Estimate |
|---:|---:|---:|---:|
| 16 | 69% | 61 | 63.26 |
| 16 | 79% | 61 | 65.25 |
| 20 | 80% | 75 | 67.26 |

## Model evaluation

The source dataset has 6,607 rows. The cleaning step retains four numeric columns and drops one exam score above 100. A reproducible 80/20 split with seed 42 assigns 5,284 records to training and 1,322 to testing. Both methods below use the same test records.

| Model | Mean absolute error | RMSE | R² |
|---|---:|---:|---:|
| Training set mean | 2.76 | 3.64 | −0.002 |
| Multiple linear regression | 1.33 | 2.13 | 0.655 |

The model describes associations. Individual outcomes can vary. Use the estimates to explore data, never to assign grades or make eligibility decisions.

## Reproduce training

Supply your own local copy of `StudentPerformanceFactors.csv` with the columns `Hours_Studied`, `Attendance`, `Previous_Scores` and `Exam_Score`. The training records and serialized Python objects stay out of version control.

```sh
python data_analysis.py
python visualization.py
python train_model.py --plot
python -m unittest -v
```

Training updates the parameters in `docs/model.json` and saves a local Joblib model. The plots are optional. The tests check the reference dataset and inputs. A different dataset can change the expected results.

## Browser version

Run `python -m http.server 8080 --directory docs` and open [localhost:8080](http://localhost:8080). The same folder can be served directly by GitHub Pages.

Built by Sanjay Bhukya. This version reconstructs the dashboard from the original project notes and retrains the model using the original data split.
