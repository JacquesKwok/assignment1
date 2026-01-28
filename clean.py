import pandas as pd


def clean(input_file1, input_file2):
    df1 = pd.read_csv(input_file1)
    df2 = pd.read_csv(input_file2)
    df_merge = df1.merge(df2,left_on='respondent_id',right_on='id',how='inner')

    df_merge = df_merge.drop(columns=["id"])

    df_cleaned = df_merge.dropna(axis=0, how="any")

    df_cleaned = df_cleaned[~df_cleaned['job'].str.contains('insurance', case=False, na=False)]

    return df_cleaned

if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument('input1', help='Data file (CSV)')
    parser.add_argument('input2', help='Data file (CSV)')
    parser.add_argument('output', help='Cleaned data file (CSV)')
    args = parser.parse_args()

    cleaned = clean(args.input1,args.input2)
    cleaned.to_csv(args.output, index=False)