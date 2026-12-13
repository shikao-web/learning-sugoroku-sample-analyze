
import numpy as np
import pandas as pd
import sympy as sp

from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression

from src.database.db import select


# 1変数の多項式回帰分析を行うクラス
class MultipleRegression:

    def __init__(self, X, y, degree=2):
        self.X = np.asarray(X, dtype=float).reshape(-1, 1)
        self.y = np.asarray(y, dtype=float)

        # 定数項はLinearRegressionのintercept_に任せ、二重に計上しない
        self.poly = PolynomialFeatures(degree=degree, include_bias=False)
        self.model = LinearRegression()

        self.X_poly = None
        self.fitted = False

    def fit(self):
        self.X_poly = self.poly.fit_transform(self.X)
        self.model.fit(self.X_poly, self.y)

        self.fitted = True
        return self.model

    def summary(self):
        if not self.fitted:
            raise RuntimeError("Model has not been fitted.")

        return {
            "degree": self.poly.degree,
            "intercept": self.model.intercept_,
            "coefficients": self.model.coef_,
            "r_squared": self.model.score(self.X_poly, self.y)
        }

    def predict(self, X):
        if not self.fitted:
            raise RuntimeError("Model has not been fitted.")

        X = np.asarray(X, dtype=float).reshape(-1, 1)
        X_poly = self.poly.transform(X)

        return self.model.predict(X_poly)

    def get_r_squared(self):
        return self.summary()["r_squared"]

    def to_sympy(self, variable):
        """回帰モデルをSymPyの多項式に変換する"""
        if not self.fitted:
            raise RuntimeError("Model has not been fitted.")

        expression = sp.Float(float(self.model.intercept_))

        powers = self.poly.powers_[:, 0]

        for coefficient, power in zip(
            self.model.coef_,
            powers
        ):
            expression += (
                sp.Float(float(coefficient))
                * variable ** int(power)
            )

        return sp.expand(expression)


def _analyze_player_logs(df):
    """1人分のログを時系列で解析し、anonymous_idを含まない結果を返す。"""
    # 作成日時、同時刻の場合はIDの順に並べる
    df = df.sort_values(["created_at", "id"]).reset_index(drop=True).copy()

    # このユーザーの最初のログからの経過秒をt、難易度をx、累積スコアをyとする
    df["t"] = (df["created_at"] - df["created_at"].min()).dt.total_seconds().astype(float)
    df["x"] = df["concept_difficulty"].astype(float)
    df["y"] = df["score_delta"].astype(float).cumsum()

    # x=f(t)、y=g(t)となる2次多項式回帰モデルをそれぞれ作成する
    f_model = MultipleRegression(
        df["t"],
        df["x"],
        degree=2
    )

    g_model = MultipleRegression(
        df["t"],
        df["y"],
        degree=2
    )

    f_model.fit()
    g_model.fit()

    # 回帰結果をSymPyの式に変換する
    t, x, y = sp.symbols("t x y")

    f = f_model.to_sympy(t)
    g = g_model.to_sympy(t)

    # x=f(t)、y=g(t)から媒介変数tを消去し、xとyの関係式を求める
    result = sp.groebner(
        [x - f, y - g],
        t, x, y,
        order="lex"
    )

    # 消去後の式のうち、tを含まないものを抽出する
    curve_equations = [
        poly.as_expr()
        for poly in result.polys
        if t not in poly.as_expr().free_symbols
    ]

    # 回帰式を数値計算用の関数に変換する
    f_numeric = sp.lambdify(t, f, "numpy")
    g_numeric = sp.lambdify(t, g, "numpy")

    # 観測期間内を等間隔にサンプリングし、グラフ描画用データを作る
    t_values = np.linspace(
        float(df["t"].min()),
        float(df["t"].max()),
        200
    )

    graph_data = {
        "t": t_values.tolist(),
        "x": np.asarray(f_numeric(t_values)).tolist(),
        "y": np.asarray(g_numeric(t_values)).tolist()
    }

    return {
        "function": {
            "f": sp.sstr(f),
            "g": sp.sstr(g)
        },
        "equations": [
            sp.sstr(eq) for eq in curve_equations
        ],
        "graph": graph_data,
        "statistics": {
            "f_r_squared": float(f_model.get_r_squared()),
            "g_r_squared": float(g_model.get_r_squared())
        }
    }


def analyze_gameplay_logs():
    # gameplay_logsを取得し、anonymous_idごとに分けて解析する
    data = select("SELECT * FROM gameplay_logs")
    if not data:
        return []

    df = pd.DataFrame(
        data,
        columns=[
            "id",
            "created_at",
            "anonymous_id",
            "game_level",
            "concept_difficulty",
            "score_delta"
        ]
    )
    df["created_at"] = pd.to_datetime(df["created_at"])

    # 各ユーザーの解析結果をリストにまとめる。ID自体は結果に含めない
    return [
        _analyze_player_logs(player_logs)
        for _, player_logs in df.groupby("anonymous_id", sort=True)
    ]
