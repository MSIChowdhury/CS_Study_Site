(function () {
const R = String.raw;
CS.unit({
  id: 10, day: 2, minutes: 30, optional: true,
  title: 'NumPy, Pandas & Matplotlib (bonus)',
  short: 'A quick tour of the scientific libraries — marked advanced in the course.',
  lectures: 'Lecture 10 (optional)',
  intro: 'The course marks this chapter <b>[ADVANCE]</b>. Only study it once Units 1–9 are mastered. These examples are shown, not run, because the libraries may not be installed on your computer (in Colab they are).',
  sections: [
    { title: 'NumPy arrays', blocks: [
      '<b>NumPy</b> gives you fast arrays that do maths on every element at once — no loop needed.',
      { analogy: 'A Python list is a row of separate boxes you handle one at a time. A NumPy array is a spreadsheet column: one formula applies to the whole column.' },
      { code: R`import numpy as np
arr = np.array([1, 2, 3, 4, 5])
print(arr * 2)            # [ 2  4  6  8 10]   element-wise
print(arr ** 2)           # [ 1  4  9 16 25]
print(arr[arr > 2])       # [3 4 5]           boolean indexing
print(arr.sum(), arr.mean(), arr.max())   # 15 3.0 5
np.zeros((2, 3)); np.ones((3, 3)); np.eye(4)
np.arange(0, 10, 2)       # [0 2 4 6 8]
np.linspace(0, 1, 5)      # [0.   0.25 0.5  0.75 1.  ]
a = np.array([[1, 2], [3, 4]]); b = np.array([[5, 6], [7, 8]])
print(a @ b)              # matrix product [[19 22] [43 50]]` },
      { trap: 'With a list, <code>[1, 2] * 2</code> repeats it: <code>[1, 2, 1, 2]</code>. With an array, <code>np.array([1, 2]) * 2</code> multiplies: <code>[2 4]</code>.' },
    ] },
    { title: 'Pandas DataFrames', blocks: [
      'A <b>DataFrame</b> is a table with named columns, like a spreadsheet. A single column is a <b>Series</b>.',
      { code: R`import pandas as pd
df = pd.DataFrame({"Name": ["Alice", "Bob", "Charlie"],
                   "Age": [25, 30, 35],
                   "City": ["New York", "Los Angeles", "Chicago"]})
df.head()                      # first rows
df.info(); df.describe(); df.shape     # structure, stats, (rows, cols)
df["Age"]                      # one column (Series)
df[["Name", "Age"]]            # several columns
df.iloc[0]                     # first row by position
df[df["Age"] > 30]             # filter rows
df[(df["Age"] > 25) & (df["City"] == "Chicago")]   # & with brackets
df["Country"] = "USA"          # new column
df.groupby("City")["Age"].mean()
df.sort_values(by="Age", ascending=False)
df.isna().sum(); df.dropna(); df.fillna(0)
df.to_csv("data.csv", index=False); pd.read_csv("data.csv")` },
      { tip: 'Combine conditions with <code>&amp;</code> and <code>|</code> (not <code>and</code>/<code>or</code>) and wrap each condition in brackets.' },
    ] },
    { title: 'Matplotlib plots', blocks: [
      { code: R`import matplotlib.pyplot as plt
x = [1, 2, 3, 4]
y = [10, 20, 25, 30]
plt.plot(x, y, label="Sample Data")   # line plot (also plt.bar, plt.scatter, plt.hist)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Line Plot Example")
plt.legend()
plt.show()` },
      { table: [['Library', 'Best for'],
        ['NumPy', 'fast maths on arrays and matrices'],
        ['Pandas', 'tables: load, clean, filter, group data'],
        ['Matplotlib', 'drawing charts']] },
    ] },
  ],
  cheat: [
    { code: R`import numpy as np; import pandas as pd; import matplotlib.pyplot as plt
np.array(lst) * 2   arr[arr > 2]   arr.mean()   a @ b
df = pd.DataFrame(dict_of_lists)   df["col"]   df[df["col"] > 3]
df.groupby("A")["B"].mean()   df.sort_values(by="B")   df.isna().sum()
plt.plot(x, y); plt.xlabel(...); plt.title(...); plt.show()` },
  ],
  quiz: [
    { type: 'mcq', tag: 'numpy', q: 'What is <code>np.array([1, 2, 3]) * 2</code>?', options: ['<code>[1, 2, 3, 1, 2, 3]</code>', '<code>[2 4 6]</code>', 'TypeError', '<code>12</code>'], answer: 1, explain: 'NumPy applies the operation to every element.' },
    { type: 'mcq', tag: 'numpy', q: 'What does <code>arr[arr > 2]</code> return for <code>arr = np.array([1, 5, 2, 8])</code>?', options: ['<code>[False True False True]</code>', '<code>[5 8]</code>', '<code>[1 2]</code>', '<code>2</code>'], answer: 1, explain: 'Boolean indexing keeps elements where the condition is True.' },
    { type: 'mcq', tag: 'numpy', q: 'Which creates <code>[0 2 4 6 8]</code>?', options: ['<code>np.linspace(0, 8, 2)</code>', '<code>np.arange(0, 10, 2)</code>', '<code>np.zeros(5)</code>', '<code>np.eye(5)</code>'], answer: 1, explain: 'arange works like range: start, stop (excluded), step.' },
    { type: 'mcq', tag: 'pandas', q: 'In pandas, how do you keep the rows where Age is over 30?', options: ['<code>df["Age"] > 30</code>', '<code>df[df["Age"] > 30]</code>', '<code>df.Age(30)</code>', '<code>df.filter(30)</code>'], answer: 1, explain: 'The condition makes a True/False column; putting it inside <code>df[...]</code> keeps the True rows.' },
    { type: 'mcq', tag: 'pandas', q: 'What does <code>df.isna().sum()</code> show?', options: ['The total of every column', 'How many missing values each column has', 'The number of rows', 'The column names'], answer: 1, explain: 'isna gives True for missing cells; summing counts the Trues per column.' },
    { type: 'mcq', tag: 'pandas', q: 'Which combines two pandas conditions correctly?', options: ['<code>df[df.A > 1 and df.B < 5]</code>', '<code>df[(df.A > 1) & (df.B < 5)]</code>', '<code>df[df.A > 1 & df.B < 5]</code>', '<code>df[(df.A > 1) and (df.B < 5)]</code>'], answer: 1, explain: 'Use <code>&amp;</code> with each condition in brackets.' },
    { type: 'mcq', tag: 'matplotlib', q: 'Which line actually displays a Matplotlib chart?', options: ['<code>plt.plot(x, y)</code>', '<code>plt.title("T")</code>', '<code>plt.show()</code>', '<code>plt.legend()</code>'], answer: 2, explain: 'plot draws onto the figure; show displays it.' },
    { type: 'mcq', tag: 'libraries', q: 'You need to group sales data by country and average the prices. Which library?', options: ['NumPy', 'Pandas', 'Matplotlib', 'math'], answer: 1, explain: 'Pandas <code>groupby</code> is made for this.' },
  ],
});
})();
