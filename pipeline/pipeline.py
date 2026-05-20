import sys
import pandas as pd

print("arguments", sys.argv)

day=int(sys.argv[1])

print(f"running pipeline for day {day}")

df=pd.DataFrame(
    {
    "campo_1":[1,2,3],
    "campo_2":[40,80,120]
})

print(df.head(2))

df.to_parquet(f"output_day_{sys.argv[1]}.parquet")
