import pandas as pd
if __name__ == '__main__':
    filepath = "../Chương 3/project/gradedata.csv"
    df = pd.read_csv(filepath)
    print(df.head())
