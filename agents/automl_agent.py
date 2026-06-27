import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.preprocessing import LabelEncoder

# Classification Models
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC

# Regression Models
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor

# Metrics
from sklearn.metrics import accuracy_score
from sklearn.metrics import r2_score


class AutoMLAgent:

    def __init__(self, df, target):

        self.df = df.copy()
        self.target = target

    def run(self):

        # -----------------------------
        # Encode categorical columns
        # -----------------------------

        encoders = {}

        for column in self.df.columns:

            if self.df[column].dtype == "object":

                encoder = LabelEncoder()

                self.df[column] = encoder.fit_transform(self.df[column])

                encoders[column] = encoder

        # -----------------------------
        # Split Dataset
        # -----------------------------

        X = self.df.drop(columns=[self.target])

        y = self.df[self.target]

        # -----------------------------
        # Detect Problem Type
        # -----------------------------

        if y.nunique() <= 20:

            problem = "Classification"

        else:

            problem = "Regression"

        X_train, X_test, y_train, y_test = train_test_split(

            X,
            y,
            test_size=0.2,
            random_state=42

        )

        # -----------------------------
        # Models
        # -----------------------------

        if problem == "Classification":

            models = {

                "Logistic Regression": LogisticRegression(max_iter=1000),

                "Decision Tree": DecisionTreeClassifier(),

                "Random Forest": RandomForestClassifier(),

                "KNN": KNeighborsClassifier(),

                "SVM": SVC()

            }

        else:

            models = {

                "Linear Regression": LinearRegression(),

                "Decision Tree": DecisionTreeRegressor(),

                "Random Forest": RandomForestRegressor()

            }

        results = {}

        best_model = None
        best_score = -999

        # -----------------------------
        # Train Models
        # -----------------------------

        for name, model in models.items():

            model.fit(X_train, y_train)

            predictions = model.predict(X_test)

            if problem == "Classification":

                score = accuracy_score(y_test, predictions)

            else:

                score = r2_score(y_test, predictions)

            results[name] = round(score, 4)

            if score > best_score:

                best_score = score

                best_model = model

                best_name = name

        # -----------------------------
        # Save Best Model
        # -----------------------------

        os.makedirs("models/trained_models", exist_ok=True)

        joblib.dump(

            best_model,

            "models/trained_models/best_model.pkl"

        )

        return {

            "problem": problem,

            "results": results,

            "best_model": best_name,

            "best_score": round(best_score, 4)

        }