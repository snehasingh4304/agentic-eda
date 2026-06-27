import plotly.express as px
from tools.pandas_tools import get_numeric_columns


class PlotlyVisualizationAgent:

    def __init__(self, df):
        self.df = df

    def histogram(self, column):
        fig = px.histogram(
            self.df,
            x=column,
            title=f"{column} Distribution",
            template="plotly_white"
        )
        return fig

    def boxplot(self, column):
        fig = px.box(
            self.df,
            y=column,
            title=f"{column} Box Plot",
            template="plotly_white"
        )
        return fig

    def scatter(self, x, y):
        fig = px.scatter(
            self.df,
            x=x,
            y=y,
            title=f"{x} vs {y}",
            template="plotly_white"
        )
        return fig

    def correlation_heatmap(self):

        numeric = get_numeric_columns(self.df)

        corr = self.df[numeric].corr()

        fig = px.imshow(
            corr,
            text_auto=True,
            color_continuous_scale="RdBu_r",
            title="Correlation Heatmap"
        )

        return fig