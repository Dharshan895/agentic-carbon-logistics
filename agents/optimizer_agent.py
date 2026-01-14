import pandas as pd

class OptimizationAgent:
    def normalize(self, series):
        return (series - series.min()) / (series.max() - series.min())

    def optimize(self, df, weights):
        cost_w, time_w, carbon_w = weights

        df["cost_n"] = self.normalize(df["cost_usd"])
        df["time_n"] = self.normalize(df["time_days"])
        df["carbon_n"] = self.normalize(df["carbon_kg"])

        df["final_score"] = (
            cost_w * df["cost_n"] +
            time_w * df["time_n"] +
            carbon_w * df["carbon_n"]
        )

        return df.sort_values("final_score").iloc[0], df
