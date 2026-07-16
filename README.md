# Parallel Arrays
Often times what we want to do with data is associate data together.  So far, we have looked at arrays/lists to create data under one umbrella or characteristic

For example a list of groceries, scores, names, etc...

But what happens if you want to associate multiple items together that may be in separate lists or arrays

For example, you have a list of names and a list of bank account balances.  Maybe I want to associate the balances with the names of individuals that own the account

Enter the parallel array / list

## How It Works

Parallel arrays / lists work by making sure that two lists / arrays are related by putting the related data at the same index.  

Example

```python
names = ["Zach","Aly","Jimmy"]
bank_balances = [100,500,1000]
```
Basically, this would allow me to loop or call the related data by the same position or index, which would allow me to keep the data related.

Downside of parallel arrays is that you must be sure to not get the indexes out of order