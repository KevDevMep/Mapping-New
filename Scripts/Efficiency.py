import pandas as pd

def expected(df: pd.Dataframe):
    index = df.index
    df['Expected'] = 0.0
    for i in index:
        df.loc[i, 'Expected'] = max(0, min(1, 0.5 + 5 * df['Margin'][i]))

def shiftDict(df: pd.DataFrame):
    D = {}
    index = df.index
    for i in index:
        D[df['State'][i]] = df['Pres'][i]
    return D

B = pd.read_csv("B.csv")
print('0 to Exit')
filename = input("Input File: ")
while 1:
    if filename == '0':
        print('Exit')
        break
    A = pd.DataFrame()
    A = pd.read_csv(filename)
    ShiftDict = shiftDict(B)
    index = A.index
    for i in index:
        A.loc[i, 'Margin'] = A["Margin"][i] - ShiftDict[A['State'][i]]
    expected(A)
    A.groupby('State').agg({'Expected':sum}).to_csv('Export.csv')
    A.to_csv("DF.csv")
    print('Done')
    filename = input("Input File: ")
