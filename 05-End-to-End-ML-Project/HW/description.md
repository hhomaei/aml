# Serve a K-Nearest Neighbors classifier

## Instructions

In this assignment you'll train a **K-Nearest Neighbors (KNN)** classifier on the Iris flower data set. The data set contains 150 flowers from three species (_setosa_, _versicolor_ and _virginica_). Each flower is described by four measurements in centimeters: sepal length, sepal width, petal length and petal width.

You'll choose the model's settings with cross-validation, compare it with logistic regression, and serve it with a Flask web app. The web app is provided: your job is to train the model it needs and connect the two. The app:

- lets users enter a flower's measurements and see its predicted species
- shows how confident the model is in each prediction
- offers a JSON API that other programs can call

Work through the parts in order. Each step tells you what to do and gives you hints, not the code. Where a step shows the output you should get, use it to check your work. If your numbers differ, re-read the hints before you move on.

### Part 1 - Set up

1. Use the [project](project) folder that comes with this assignment. It contains the data, an empty notebook and the finished web app.

1. Install the libraries you'll need:

    ```bash
    pip install scikit-learn pandas numpy matplotlib flask
    ```

1. When you're done, your project folder will look like this:

    ```output
    data/
      iris.csv           <- provided
    knn-notebook.ipynb   <- provided empty, you fill it in Part 2
    knn-model.pkl        <- you create it in Part 2
    knn-web-app/         <- provided, you run it in Part 3
      static/css/styles.css
      templates/index.html
      app.py
      requirements.txt
    ```

### Part 2 - Train a KNN model in the notebook

1. **Load and prepare the data.** Read `data/iris.csv` with pandas. Use the four measurement columns as the features (`X`) and the `species` column as the target (`y`). Turn the species names into numbers, then hold back 20% of the flowers as a test set.

    > 💡 **Hints**
    >
    > - `LabelEncoder` from `sklearn.preprocessing` turns the species names into numbers. Print its `classes_` to see which number each species gets.
    > - Use `train_test_split` with `test_size=0.2`, `random_state=0` and `stratify=y`, so your split matches the outputs shown in this assignment. What does `stratify` do, and why does it matter for a small data set?

    Write down which number belongs to which species. The web app turns the model's numeric answer back into a species name, and in Part 3 you'll check that it uses the same order.

1. **Train a first KNN model.** KNN doesn't learn equations during training. It simply remembers every training flower. To classify a new flower, it finds the `k` training flowers with the most similar measurements (its _nearest neighbors_) and lets them vote on the species.

    Train a KNN classifier with `k = 5` on the training set and measure its accuracy on the test set.

    > 💡 **Hint:** look at `KNeighborsClassifier` (and its `n_neighbors` parameter) in `sklearn.neighbors`, and `accuracy_score` in `sklearn.metrics`.

    You should get an accuracy of `1.0`. A perfect score looks great, but the test set is only 30 flowers. How much can one split really tell you? In the next step you'll use a more reliable measure.

1. **Choose `k`, and test whether scaling helps.** KNN has two decisions to make:

    - **How many neighbors (`k`)?** Too few, and one unusual flower can swing the vote. Too many, and distant flowers from other species start voting too.
    - **Should the features be scaled?** KNN measures distance, so a feature with a large spread can dominate the others. `StandardScaler` rescales every feature to the same spread.

    Use **5-fold cross-validation on the training set** to answer both questions. For every odd `k` from 1 to 29, compute the mean cross-validation accuracy of two models: plain KNN, and KNN with a `StandardScaler` in front of it. Plot both curves against `k`, and print the scores as a table.

    > 💡 **Hints**
    >
    > - `cross_val_score` in `sklearn.model_selection` returns one score per fold. Take their mean. Why should you use `X_train` here and keep `X_test` for the end?
    > - `make_pipeline` from `sklearn.pipeline` chains a scaler and a classifier into a single model that you can pass to `cross_val_score`.
    > - `range(1, 31, 2)` gives you the odd values. Why are odd values of `k` a good idea when neighbors vote?
    > - Collect the scores in lists, then use `plt.plot` for the plot and a `pd.DataFrame` for the table.

    Study your plot and table, then answer for yourself:

    - Does scaling help, hurt or make no difference here? To understand why, compare the spread of each feature (try `iris.describe()`) and think about which features separate the species best.
    - How does the score change as `k` grows? Is there a clear peak, or a flat region?

    Choose the setting (scaled or unscaled, and `k`) with the highest mean cross-validation accuracy, and use it for the rest of the assignment. If two values of `k` tie, choose the smaller one.

    ✅ Check: the best score in your table should be `0.967`.

    > 💡 If you choose a scaled model, pickle the whole pipeline in step 6, not just the classifier. Think about why the web app then needs no extra code to scale its inputs.

1. **Compare KNN with logistic regression.** Logistic regression is a common first choice for classification: it learns a weight for each feature and turns the weighted sum into a probability for each species. Compare it with your chosen KNN model using 5-fold cross-validation on the **full** data set (`X`, `y`), so both models are judged the same way. Print the mean and the standard deviation of each model's scores.

    > 💡 **Hint:** `LogisticRegression(max_iter=200)` in `sklearn.linear_model` avoids a convergence warning. A NumPy array of scores has `.mean()` and `.std()`.

    ✅ Check: logistic regression should score about `0.973 (+/- 0.025)`.

    Which model is ahead? Is the gap between them bigger or smaller than the spread between folds? What does that tell you about which model is "better"?

1. **Train the final model and evaluate it on the test set.** Train your chosen model on the training set and evaluate it on the test set, which you haven't used since the first model. Print a classification report with the species names, and a confusion matrix.

    > 💡 **Hint:** look at `classification_report` (and its `target_names` parameter) and `confusion_matrix` in `sklearn.metrics`. In the confusion matrix, which axis is the true species and which is the predicted one? Where do the mistakes appear?

    ✅ Check: with this split, all 30 test flowers should be classified correctly.

1. **Pickle the model and test it.** Save the model to `knn-model.pkl`, load it back and predict two flowers: `[5.1, 3.5, 1.4, 0.2]` and `[6.3, 2.8, 5.0, 1.7]`. Print the predicted classes and the probability of each species, rounded to 2 decimals.

    > 💡 **Hints**
    >
    > - Use `pickle.dump` and `pickle.load`. Pickle files are binary, so open them with `'wb'` and `'rb'`.
    > - Pass the flowers as a `DataFrame` with the same column names as `X`. What does scikit-learn warn about if you pass a plain list?
    > - `predict_proba` gives one probability per species. In which order?

    You should see:

    ```output
    [0 2]
    [[1.   0.   0.  ]
     [0.   0.27 0.73]]
    ```

    KNN doesn't compute probabilities the way logistic regression does. Work out where `0.27` and `0.73` come from. Why is every probability your model gives a multiple of the same fraction?

### Part 3 - Run the web app

The web app in `knn-web-app` is already written. You don't need to change it. You need to understand it, give it your model and check that it works.

1. **Read the app.** Open `knn-web-app/app.py` and `knn-web-app/templates/index.html` and answer these for yourself:

    - From which path does the app load the model, and when: once at startup, or on every request?
    - The model answers `0`, `1` or `2`. How does the app turn that into a species name? Does its order match the one you wrote down in Part 2?
    - Which routes does the app have, and what does each one return?
    - What does `/api/predict` do if a field is missing or isn't a number?

1. **Put your model where the app expects it.** Find the line that loads the pickle, and place `knn-model.pkl` so the app can find it.

    > 💡 **Hint:** a relative path like `../knn-model.pkl` is resolved from the folder you **start** the app in, not from the folder that holds `app.py`. Which folder will you start the app from?

1. **Install the app's requirements.** From inside `knn-web-app`:

    ```bash
    pip install -r requirements.txt
    ```

    Why does `requirements.txt` list `scikit-learn`, even though `app.py` never imports it?

1. **Run the app and test the form.** From inside `knn-web-app`:

    ```bash
    python app.py
    ```

    Open http://127.0.0.1:5000 and try these flowers:

    | Sepal length | Sepal width | Petal length | Petal width | You should see                                        |
    | ------------ | ----------- | ------------ | ----------- | ----------------------------------------------------- |
    | 5.1          | 3.5         | 1.4          | 0.2         | Setosa: Setosa 100%                                   |
    | 6.0          | 2.9         | 4.5          | 1.5         | Versicolor: Versicolor 82%, Virginica 18%             |
    | 6.3          | 2.8         | 5.0          | 1.7         | Virginica: Versicolor 27%, Virginica 73%              |
    | 4.9          | 2.5         | 4.5          | 1.7         | Versicolor: Versicolor 91%, Virginica 9%              |

    ✅ The last flower is row 108 of `iris.csv`. Look up its real species. What does this tell you about the model's confidence? You'll need this for question 4.

1. **Test the JSON API.** Leave the app running, open a second terminal and send a request with `curl`:

    ```bash
    curl -X POST http://127.0.0.1:5000/api/predict -H "Content-Type: application/json" -d '{"sepal_length": 6.3, "sepal_width": 2.8, "petal_length": 5.0, "petal_width": 1.7}'
    ```

    You should get:

    ```output
    {
      "probabilities": {
        "Setosa": 0.0,
        "Versicolor": 0.27,
        "Virginica": 0.73
      },
      "species": "Virginica"
    }
    ```

    The JSON is indented because the app runs with `debug=True`. Without debug mode, Flask sends it on a single line.

    Now check the error handling by leaving out three of the fields:

    ```bash
    curl -X POST http://127.0.0.1:5000/api/predict -H "Content-Type: application/json" -d '{"sepal_length": 6.3}'
    ```

    You should get a `400` response with the message `Send JSON with numeric values for: sepal_length, sepal_width, petal_length, petal_width`. Also try a value like `"abc"`, and a body that isn't JSON at all.

    ✅ Windows users: in PowerShell, use `curl.exe` and wrap the JSON in double quotes with inner quotes escaped, or test from Python with `requests.post(url, json={...})`.

## Questions to answer

Answer these in a Markdown cell at the end of `knn-notebook.ipynb`:

1. Did scaling make KNN better or worse on the Iris data, and why? Describe a data set where scaling would be essential.
1. What happens to the model when `k = 1`? What happens when `k` is close to the number of training flowers (120)?
1. KNN "trains" instantly but does its work at prediction time, the opposite of logistic regression. If your app had to serve thousands of predictions per second from a training set of millions of rows, which model would you choose, and why?
1. The model was 91% confident about a flower it got wrong. How should an app present predictions to users, given that confidence doesn't mean correctness?

## What to submit

- [ ] `knn-notebook.ipynb`, run from top to bottom with its outputs saved, including the k/scaling plot and your answers to the questions
- [ ] `knn-model.pkl`
- [ ] a screenshot of the form showing a prediction with its probabilities, and the output of both `curl` commands

## Rubric

| Criteria | Exemplary                                                                                                                                      | Adequate                                                                                                               | Needs Improvement                                                         |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Model    | KNN is tuned with cross-validation, the effect of scaling is tested, the comparison with logistic regression is clear and all questions are answered thoughtfully | A KNN model is trained and evaluated, but `k` or scaling is chosen without cross-validation, or some questions are missing | No KNN model is trained, or it is evaluated only on the training data      |
| Web app  | The app runs with your model, the screenshot and both `curl` outputs match the expected results, and the app is deployed to the cloud           | The app runs with your model, but the screenshot or a `curl` output is missing, or the results don't match             | The app doesn't run with your model                                        |
