import pandas as pd

def expected(df: pd.Dataframe, shift=0, year=False): # T: 2020, F: 2024
    index = df.index
    df['Expected'] = 0.0
    if year:
        for i in index:
            df.loc[i, 'Expected'] = max(0, min(1, 0.5 + 5 * (df['Margin_20'][i] + shift)))
    else:
        for i in index:
            df.loc[i, 'Expected'] = max(0, min(1, 0.5 + 5 * (df['Margin'][i] + shift)))

print("0 to Break")
while 1:
    fileName = input("Filename: ")
    if fileName == '0':
        break
    df = pd.read_csv(fileName)
##    shift = float(input("Shift: "))
##    shift = shift / 100
##    print(df['Expected'].sum(), df['Margin'].median() + shift)
##    df.groupby(['State', 'Tag']).agg({'Expected':sum, 'Margin': 'median'}).to_csv('Export.csv')
    expected(df)
    df.groupby('State').agg({'Expected':sum, 'Margin': 'median'}).to_csv('Export.csv')
    print('Export')
    print(df['Expected'].sum(), df['Margin'].median())
    expected(df, 0, True)
    print(df['Expected'].sum(), df['Margin_20'].median())

print('Done')
