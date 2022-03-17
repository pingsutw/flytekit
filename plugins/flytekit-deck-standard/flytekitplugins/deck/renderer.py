import markdown
import pandas
import pandas as pd
import plotly.express as px
from pandas_profiling import ProfileReport


class FrameProfilingRenderer:
    """
    Generate a ProfileReport based on a pandas DataFrame
    """

    def __init__(self, dataframe: pandas.DataFrame, title: str = "Pandas Profiling Report"):
        self._dataframe = dataframe
        self._title = title

    def to_html(self) -> str:
        assert isinstance(self._dataframe, pandas.DataFrame)
        profile = ProfileReport(self._dataframe, title=self._title)
        return profile.to_html()


class MarkdownRenderer:
    """Convert a markdown string to HTML and return HTML as a unicode string.

    This is a shortcut function for `Markdown` class to cover the most
    basic use case.  It initializes an instance of Markdown, loads the
    necessary extensions and runs the parser on the given text.
    """

    def __init__(self, text: str):
        self._text = text

    def to_html(self) -> str:
        return markdown.markdown(self._text)


class BoxRenderer:
    """
    In a box plot, rows of `data_frame` are grouped together into a
    box-and-whisker mark to visualize their distribution.

    Each box spans from quartile 1 (Q1) to quartile 3 (Q3). The second
    quartile (Q2) is marked by a line inside the box. By default, the
    whiskers correspond to the box' edges +/- 1.5 times the interquartile
    range (IQR: Q3-Q1), see "points" for other options.
    """

    # More detail, see https://plotly.com/python/box-plots/
    def __init__(self, df: pd.DataFrame, column_name):
        self._df = df
        self._column_name = column_name

    def to_html(self) -> str:
        fig = px.box(self._df, y=self._column_name)
        return fig.to_html()
