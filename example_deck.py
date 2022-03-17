import numpy as np
import pandas as pd
import plotly.express as px
from flytekitplugins.deck.renderer import BoxRenderer, FrameProfilingRenderer, MarkdownRenderer

import flytekit
from flytekit import dynamic, task, workflow
from flytekit.deck import default_deck
from flytekit.deck.renderer import TopFrameRenderer

iris_df = px.data.iris()


@task()
def t1() -> str:
    md_text = "#Hello Flyte\n##Hello Flyte\n###Hello Flyte"
    m = MarkdownRenderer(md_text)
    s = BoxRenderer(iris_df, "sepal_length")
    deck = flytekit.Deck("demo", s.to_html())
    # df = pd.DataFrame(np.random.rand(100, 5), columns=["a", "b", "c", "d", "e"])
    # deck.append(FrameProfilingRenderer(df).to_html())
    deck.append(m.to_html())
    default_deck.append(m.to_html())
    return md_text


@task()
def t2() -> pd.DataFrame:
    flytekit.Deck("custom", TopFrameRenderer(iris_df, max_rows=5).to_html())
    return iris_df


@dynamic
def t3():
    t1()
    t2()


@workflow
def wf():
    t3()


if __name__ == "__main__":
    wf()
