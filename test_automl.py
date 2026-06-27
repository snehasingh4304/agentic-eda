import pandas as pd

from agents.automl_agent import AutoMLAgent

df = pd.read_csv("datasets/Iris.csv")

agent = AutoMLAgent(

    df,

    target="Species"

)

result = agent.run()

print(result)