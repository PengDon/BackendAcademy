# Python数据科学知识点

## 核心概念速查

### 1. 数据科学生态系统
- **NumPy**：基础科学计算库，提供多维数组对象
- **Pandas**：数据分析和处理库，提供DataFrame数据结构
- **Matplotlib**：基础数据可视化库
- **Seaborn**：统计数据分析和可视化库
- **Scikit-learn**：机器学习库
- **SciPy**：科学计算和技术计算库
- **Jupyter Notebook**：交互式开发环境

### 2. NumPy基础
```python
import numpy as np

# 创建数组
arr1 = np.array([1, 2, 3, 4, 5])                    # 一维数组
arr2 = np.array([[1, 2, 3], [4, 5, 6]])             # 二维数组
zeros = np.zeros((3, 4))                            # 零数组
ones = np.ones((2, 3))                              # 一数组
range_arr = np.arange(0, 10, 2)                     # 范围数组
linspace_arr = np.linspace(0, 1, 5)                 # 等间距数组

# 数组属性
print(arr2.shape)     # 形状 (2, 3)
print(arr2.ndim)      # 维度 2
print(arr2.dtype)     # 数据类型 int64

# 数组操作
arr = np.array([1, 2, 3, 4, 5])
reshaped = arr.reshape(5, 1)                        # 改变形状
transposed = arr2.T                                 # 转置
flattened = arr2.flatten()                          # 展平

# 数学运算
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
addition = a + b                                    # 加法
subtraction = a - b                                 # 减法
multiplication = a * b                              # 逐元素乘法
dot_product = np.dot(a, b)                          # 点积

# 索引和切片
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
element = arr_2d[1, 2]                              # 获取元素 (6)
row = arr_2d[1, :]                                  # 获取行 ([4, 5, 6])
column = arr_2d[:, 1]                               # 获取列 ([2, 5, 8])
subset = arr_2d[0:2, 1:3]                           # 获取子数组 ([[2, 3], [5, 6]])

# 条件筛选
arr = np.array([1, 2, 3, 4, 5, 6])
filtered = arr[arr > 3]                             # 筛选大于3的元素 ([4, 5, 6])
```

### 3. Pandas基础
```python
import pandas as pd
import numpy as np

# 创建Series
s1 = pd.Series([1, 3, 5, np.nan, 6, 8])
s2 = pd.Series([1, 2, 3, 4], index=['a', 'b', 'c', 'd'])

# 创建DataFrame
df1 = pd.DataFrame({
    'A': [1, 2, 3, 4],
    'B': pd.Timestamp('20230101'),
    'C': pd.Series(1, index=list(range(4)), dtype='float32'),
    'D': np.array([3] * 4, dtype='int32'),
    'E': pd.Categorical(["test", "train", "test", "train"]),
    'F': 'foo'
})

# 从字典创建
data = {'Name': ['Alice', 'Bob', 'Charlie'], 
        'Age': [25, 30, 35], 
        'City': ['New York', 'London', 'Tokyo']}
df = pd.DataFrame(data)

# 从CSV读取数据
# df = pd.read_csv('data.csv')

# DataFrame基本信息
print(df.head())              # 前几行
print(df.tail(2))             # 后几行
print(df.describe())          # 统计摘要
print(df.info())              # 数据信息
print(df.shape)               # 形状
print(df.columns)             # 列名

# 选择数据
ages = df['Age']              # 选择列
first_row = df.iloc[0]        # 按位置选择行
first_person = df.loc[0]      # 按标签选择行
subset = df[['Name', 'Age']]  # 选择多列

# 数据筛选
young_people = df[df['Age'] < 30]
specific_person = df[(df['Age'] > 25) & (df['City'] == 'London')]

# 数据操作
df['Country'] = ['USA', 'UK', 'Japan']  # 添加新列
df.loc[1, 'Age'] = 31                   # 修改值
df.drop('Country', axis=1, inplace=True) # 删除列
df.drop(2, axis=0, inplace=True)        # 删除行

# 处理缺失数据
df_with_nan = df.copy()
df_with_nan.loc[1, 'Age'] = np.nan
cleaned_df = df_with_nan.dropna()       # 删除含有NaN的行
filled_df = df_with_nan.fillna(0)       # 填充NaN值

# 分组和聚合
grouped = df.groupby('City')
avg_age_by_city = grouped['Age'].mean()
count_by_city = grouped.size()
```

### 4. Matplotlib数据可视化
```python
import matplotlib.pyplot as plt
import numpy as np

# 基本折线图
x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.figure(figsize=(10, 6))
plt.plot(x, y, label='sin(x)')
plt.xlabel('X轴')
plt.ylabel('Y轴')
plt.title('正弦函数图像')
plt.legend()
plt.grid(True)
plt.show()

# 散点图
x = np.random.randn(100)
y = np.random.randn(100)
colors = np.random.rand(100)

plt.scatter(x, y, c=colors, alpha=0.5)
plt.xlabel('X值')
plt.ylabel('Y值')
plt.title('散点图')
plt.colorbar()
plt.show()

# 柱状图
categories = ['A', 'B', 'C', 'D']
values = [23, 45, 56, 78]

plt.bar(categories, values)
plt.xlabel('类别')
plt.ylabel('值')
plt.title('柱状图')
plt.show()

# 直方图
data = np.random.randn(1000)

plt.hist(data, bins=30, edgecolor='black')
plt.xlabel('值')
plt.ylabel('频率')
plt.title('直方图')
plt.show()

# 子图
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

axes[0, 0].plot(x, np.sin(x))
axes[0, 0].set_title('Sin')

axes[0, 1].plot(x, np.cos(x))
axes[0, 1].set_title('Cos')

axes[1, 0].scatter(np.random.randn(100), np.random.randn(100))
axes[1, 0].set_title('散点图')

axes[1, 1].bar(categories, values)
axes[1, 1].set_title('柱状图')

plt.tight_layout()
plt.show()
```

### 5. Seaborn统计可视化
```python
import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 设置样式
sns.set_style("whitegrid")
plt.figure(figsize=(10, 6))

# 使用内置数据集
tips = sns.load_dataset("tips")

# 关系图
sns.scatterplot(data=tips, x="total_bill", y="tip", hue="day")
plt.title("账单总额与小费的关系")
plt.show()

# 分布图
sns.histplot(data=tips, x="total_bill", kde=True)
plt.title("账单总额分布")
plt.show()

# 分类图
sns.boxplot(data=tips, x="day", y="total_bill")
plt.title("不同日期的账单总额箱线图")
plt.show()

# 热力图
correlation_matrix = tips[['total_bill', 'tip', 'size']].corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm')
plt.title("相关性热力图")
plt.show()

# 成对关系图
sns.pairplot(tips[['total_bill', 'tip', 'size']], diag_kind='kde')
plt.show()
```

### 6. Scikit-learn机器学习
```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import pandas as pd
import numpy as np

# 线性回归示例
# 生成示例数据
np.random.seed(42)
X = np.random.randn(100, 1)
y = 2 * X.squeeze() + 1 + np.random.randn(100) * 0.5

# 分割训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 创建和训练模型
model = LinearRegression()
model.fit(X_train, y_train)

# 预测
y_pred = model.predict(X_test)

# 评估模型
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"均方误差: {mse:.2f}")
print(f"R²得分: {r2:.2f}")
print(f"斜率: {model.coef_[0]:.2f}")
print(f"截距: {model.intercept_:.2f}")

# 分类示例 - 鸢尾花数据集
iris = load_iris()
X, y = iris.data, iris.target

# 分割数据
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# 特征标准化
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# 训练随机森林分类器
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train_scaled, y_train)

# 预测
y_pred = clf.predict(X_test_scaled)

# 评估
accuracy = clf.score(X_test_scaled, y_test)
print(f"分类准确率: {accuracy:.2f}")

# 特征重要性
feature_importance = pd.DataFrame({
    'feature': iris.feature_names,
    'importance': clf.feature_importances_
}).sort_values('importance', ascending=False)

print("\n特征重要性:")
print(feature_importance)
```

## 常见面试问题

### 1. NumPy数组和Python列表有什么区别？
答：NumPy数组和Python列表的主要区别：

```python
import numpy as np
import time

# 1. 性能差异
# Python列表
py_list = list(range(1000000))
start = time.time()
result_py = [x * 2 for x in py_list]
py_time = time.time() - start

# NumPy数组
np_array = np.arange(1000000)
start = time.time()
result_np = np_array * 2
np_time = time.time() - start

print(f"Python列表时间: {py_time:.4f}秒")
print(f"NumPy数组时间: {np_time:.4f}秒")
print(f"NumPy快了约{py_time/np_time:.1f}倍")

# 2. 内存使用
py_list = [1, 2, 3, 4, 5]
np_array = np.array([1, 2, 3, 4, 5])

print(f"Python列表类型: {type(py_list)}")
print(f"NumPy数组类型: {type(np_array)}")
print(f"NumPy数组dtype: {np_array.dtype}")

# 3. 操作差异
# Python列表
list1 = [1, 2, 3]
list2 = [4, 5, 6]
# list_sum = list1 + list2  # 连接而不是逐元素相加
list_sum = [a + b for a, b in zip(list1, list2)]  # 逐元素相加

# NumPy数组
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
arr_sum = arr1 + arr2  # 逐元素相加

print(f"列表连接: {[1, 2, 3] + [4, 5, 6]}")  # [1, 2, 3, 4, 5, 6]
print(f"列表逐元素相加: {list_sum}")         # [5, 7, 9]
print(f"数组逐元素相加: {arr_sum}")          # [5 7 9]
```

### 2. Pandas中loc和iloc的区别是什么？
答：
- **loc**：基于标签的索引，包含两端
- **iloc**：基于整数位置的索引，遵循Python切片惯例（不包含右端）

```python
import pandas as pd

# 创建示例DataFrame
df = pd.DataFrame({
    'A': [1, 2, 3, 4, 5],
    'B': [10, 20, 30, 40, 50],
    'C': [100, 200, 300, 400, 500]
}, index=['a', 'b', 'c', 'd', 'e'])

print("原始DataFrame:")
print(df)

# loc - 基于标签
print("\n使用loc:")
print("选择行'a':")
print(df.loc['a'])

print("\n选择行'a'到'c':")
print(df.loc['a':'c'])  # 包含'c'

print("\n选择行'a','c'和列'A','C':")
print(df.loc[['a', 'c'], ['A', 'C']])

# iloc - 基于位置
print("\n使用iloc:")
print("选择第0行:")
print(df.iloc[0])

print("\n选择第0到2行:")
print(df.iloc[0:3])  # 不包含第3行

print("\n选择第0,2行和第0,2列:")
print(df.iloc[[0, 2], [0, 2]])
```

### 3. 如何处理数据中的缺失值？
答：处理缺失值的常用方法：

```python
import pandas as pd
import numpy as np

# 创建包含缺失值的数据
df = pd.DataFrame({
    'A': [1, 2, np.nan, 4, 5],
    'B': [np.nan, 2, 3, 4, np.nan],
    'C': [1, 2, 3, np.nan, 5],
    'D': ['a', 'b', 'c', 'd', 'e']
})

print("原始数据:")
print(df)
print(f"\n缺失值统计:\n{df.isnull().sum()}")

# 1. 删除缺失值
df_drop_rows = df.dropna()           # 删除包含缺失值的行
df_drop_cols = df.dropna(axis=1)     # 删除包含缺失值的列

print("\n删除缺失值后的数据:")
print(df_drop_rows)

# 2. 填充缺失值
df_filled_zero = df.fillna(0)        # 用0填充
df_filled_mean = df.fillna(df.mean()) # 用均值填充

print("\n用0填充缺失值:")
print(df_filled_zero)

print("\n用均值填充缺失值:")
print(df_filled_mean)

# 3. 前向填充和后向填充
df_ffill = df.fillna(method='ffill')  # 前向填充
df_bfill = df.fillna(method='bfill')  # 后向填充

print("\n前向填充:")
print(df_ffill)

print("\n后向填充:")
print(df_bfill)

# 4. 插值填充
df_interpolated = df.interpolate()    # 线性插值

print("\n插值填充:")
print(df_interpolated)
```

### 4. 什么是过拟合？如何防止？
答：过拟合是指模型在训练数据上表现很好但在新数据上表现较差的现象。

```python
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import Pipeline
import numpy as np
import matplotlib.pyplot as plt

# 生成示例数据
np.random.seed(42)
X = np.linspace(0, 1, 20).reshape(-1, 1)
y = 1.5 * X.ravel() + np.sin(2 * np.pi * X.ravel()) + np.random.normal(0, 0.2, X.shape[0])

# 分割数据
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.5, random_state=42)

# 创建不同复杂度的多项式模型
degrees = [1, 4, 15]

plt.figure(figsize=(15, 5))

for i, degree in enumerate(degrees):
    # 创建多项式特征
    poly_features = PolynomialFeatures(degree=degree)
    
    # 创建管道
    model = Pipeline([
        ('poly', poly_features),
        ('linear', LinearRegression())
    ])
    
    # 训练模型
    model.fit(X_train, y_train)
    
    # 预测
    X_plot = np.linspace(0, 1, 100).reshape(-1, 1)
    y_plot = model.predict(X_plot)
    
    # 计算得分
    train_score = model.score(X_train, y_train)
    test_score = model.score(X_test, y_test)
    
    # 绘图
    plt.subplot(1, 3, i+1)
    plt.scatter(X_train, y_train, color='blue', label='训练数据')
    plt.scatter(X_test, y_test, color='red', label='测试数据')
    plt.plot(X_plot, y_plot, color='green', linewidth=2, label=f'多项式(度={degree})')
    plt.xlabel('X')
    plt.ylabel('y')
    plt.title(f'度={degree}\n训练得分: {train_score:.2f}, 测试得分: {test_score:.2f}')
    plt.legend()

plt.tight_layout()
plt.show()

# 防止过拟合的方法
# 1. 正则化 (Ridge回归)
ridge_model = Pipeline([
    ('poly', PolynomialFeatures(degree=15)),
    ('ridge', Ridge(alpha=1.0))
])

ridge_model.fit(X_train, y_train)
ridge_train_score = ridge_model.score(X_train, y_train)
ridge_test_score = ridge_model.score(X_test, y_test)

print(f"高阶多项式模型 - 训练得分: {train_score:.2f}, 测试得分: {test_score:.2f}")
print(f"Ridge正则化模型 - 训练得分: {ridge_train_score:.2f}, 测试得分: {ridge_test_score:.2f}")

# 2. 交叉验证
from sklearn.model_selection import cross_val_score

model_high_degree = Pipeline([
    ('poly', PolynomialFeatures(degree=15)),
    ('linear', LinearRegression())
])

cv_scores = cross_val_score(model_high_degree, X_train, y_train, cv=5)
print(f"交叉验证得分: {cv_scores.mean():.2f} (+/- {cv_scores.std() * 2:.2f})")
```

### 5. 解释偏差-方差权衡
答：偏差-方差权衡是机器学习中的核心概念：

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# 生成示例数据
np.random.seed(42)
X = np.linspace(0, 1, 30).reshape(-1, 1)
y = np.sin(2 * np.pi * X).ravel() + np.random.normal(0, 0.2, X.shape[0])

# 多次实验来计算偏差和方差
n_experiments = 100
degrees = range(1, 16)

bias_squared = []
variance = []
total_error = []

for degree in degrees:
    # 存储每次实验的预测
    predictions = []
    
    for _ in range(n_experiments):
        # 重新采样数据
        indices = np.random.choice(len(X), size=len(X)//2, replace=False)
        X_exp = X[indices]
        y_exp = y[indices]
        
        # 训练模型
        poly = PolynomialFeatures(degree=degree)
        X_poly = poly.fit_transform(X_exp)
        model = LinearRegression()
        model.fit(X_poly, y_exp)
        
        # 在所有点上预测
        X_poly_full = poly.transform(X)
        y_pred = model.predict(X_poly_full)
        predictions.append(y_pred)
    
    # 计算平均预测
    predictions = np.array(predictions)
    avg_prediction = np.mean(predictions, axis=0)
    
    # 计算偏差、方差和总误差
    bias_sq = np.mean((avg_prediction - y) ** 2)
    var = np.mean(np.var(predictions, axis=0))
    total_err = bias_sq + var
    
    bias_squared.append(bias_sq)
    variance.append(var)
    total_error.append(total_err)

# 绘制偏差-方差分解图
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.plot(degrees, bias_squared, 'b-', marker='o')
plt.xlabel('模型复杂度 (多项式度数)')
plt.ylabel('偏差²')
plt.title('偏差² vs 模型复杂度')

plt.subplot(1, 3, 2)
plt.plot(degrees, variance, 'r-', marker='o')
plt.xlabel('模型复杂度 (多项式度数)')
plt.ylabel('方差')
plt.title('方差 vs 模型复杂度')

plt.subplot(1, 3, 3)
plt.plot(degrees, total_error, 'g-', marker='o', label='总误差')
plt.plot(degrees, bias_squared, 'b--', label='偏差²')
plt.plot(degrees, variance, 'r--', label='方差')
plt.xlabel('模型复杂度 (多项式度数)')
plt.ylabel('误差')
plt.title('偏差-方差权衡')
plt.legend()

plt.tight_layout()
plt.show()

print("偏差-方差权衡解释:")
print("1. 简单模型(低度数): 高偏差，低方差 - 欠拟合")
print("2. 复杂模型(高度数): 低偏差，高方差 - 过拟合")
print("3. 理想模型: 偏差和方差都较低，总误差最小")
```

## 最佳实践

### 1. NumPy最佳实践
```python
import numpy as np

# 1. 预分配数组而不是追加
# 不好的做法
def bad_practice():
    result = np.array([])
    for i in range(1000):
        result = np.append(result, i**2)
    return result

# 好的做法
def good_practice():
    result = np.empty(1000)
    for i in range(1000):
        result[i] = i**2
    return result

# 更好的做法
def better_practice():
    return np.arange(1000) ** 2

# 2. 使用向量化操作而不是循环
# 不好的做法
def slow_operation(arr):
    result = np.empty_like(arr)
    for i in range(len(arr)):
        result[i] = arr[i] ** 2 + 2 * arr[i] + 1
    return result

# 好的做法
def fast_operation(arr):
    return arr**2 + 2*arr + 1

# 3. 使用适当的数据类型节省内存
# 检查数据范围并选择合适的数据类型
large_integers = np.array([1, 2, 3, 4, 5], dtype=np.int8)  # 如果数值较小
probabilities = np.array([0.1, 0.2, 0.3], dtype=np.float32)  # 如果不需要双精度

# 4. 使用广播避免不必要的复制
# 不好的做法
A = np.random.randn(1000, 1)
B = np.random.randn(1, 1000)
C = np.tile(A, (1, 1000)) + np.tile(B, (1000, 1))  # 创建额外副本

# 好的做法
C = A + B  # 利用广播机制
```

### 2. Pandas最佳实践
```python
import pandas as pd
import numpy as np

# 1. 使用向量化操作而不是apply
df = pd.DataFrame({
    'A': np.random.randn(10000),
    'B': np.random.randn(10000)
})

# 不好的做法
# df['C'] = df.apply(lambda row: row['A'] + row['B'], axis=1)

# 好的做法
df['C'] = df['A'] + df['B']

# 2. 使用query方法进行复杂筛选
# 不好的做法
filtered_df = df[(df['A'] > 0) & (df['B'] < 0) & (df['C'] > df['A'])]

# 好的做法
filtered_df = df.query('A > 0 and B < 0 and C > A')

# 3. 使用适当的索引提高性能
df_indexed = df.set_index('A')  # 如果经常按A列筛选
# 然后使用loc进行快速查找

# 4. 避免链式索引
# 不好的做法
# df['A'][df['B'] > 0] = 1

# 好的做法
df.loc[df['B'] > 0, 'A'] = 1

# 5. 使用category类型处理重复字符串
# 对于有很多重复值的字符串列
df['category_col'] = df['category_col'].astype('category')
```

### 3. 可视化最佳实践
```python
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# 1. 设置样式和字体
plt.style.use('seaborn-v0_8')  # 使用seaborn样式
plt.rcParams['font.size'] = 12
plt.rcParams['figure.figsize'] = (10, 6)

# 2. 合理使用颜色
# 使用色盲友好的调色板
colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']

# 3. 添加适当的标签和标题
fig, ax = plt.subplots()
x = np.linspace(0, 10, 100)
y = np.sin(x)
ax.plot(x, y)
ax.set_xlabel('时间 (秒)')
ax.set_ylabel('振幅')
ax.set_title('正弦波形图')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# 4. 选择合适的图表类型
# 对于分布 - 使用直方图或箱线图
# 对于关系 - 使用散点图
# 对于时间序列 - 使用折线图
# 对于分类比较 - 使用柱状图

# 5. 避免图表混乱
# 限制每张图的信息量
# 使用透明度处理重叠点
# 合理设置坐标轴范围
```

### 4. 机器学习最佳实践
```python
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
import pandas as pd
import numpy as np

# 1. 数据分割和预处理管道
def create_ml_pipeline():
    # 创建包含预处理和模型的管道
    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('classifier', LogisticRegression())
    ])
    return pipeline

# 2. 正确的交叉验证
def proper_cross_validation(X, y):
    # 分割数据
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # 创建管道
    pipeline = create_ml_pipeline()
    
    # 交叉验证只在训练集上进行
    cv_scores = cross_val_score(pipeline, X_train, y_train, cv=5)
    
    # 最终评估在测试集上
    pipeline.fit(X_train, y_train)
    test_score = pipeline.score(X_test, y_test)
    
    return cv_scores, test_score

# 3. 超参数调优
def hyperparameter_tuning(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('classifier', RandomForestClassifier(random_state=42))
    ])
    
    param_grid = {
        'classifier__n_estimators': [50, 100, 200],
        'classifier__max_depth': [None, 10, 20],
        'classifier__min_samples_split': [2, 5, 10]
    }
    
    grid_search = GridSearchCV(
        pipeline, param_grid, cv=5, scoring='accuracy', n_jobs=-1
    )
    
    grid_search.fit(X_train, y_train)
    
    return grid_search.best_estimator_, grid_search.best_params_

# 4. 模型评估
def evaluate_model(model, X_test, y_test):
    y_pred = model.predict(X_test)
    
    # 分类报告
    print("分类报告:")
    print(classification_report(y_test, y_pred))
    
    # 混淆矩阵
    print("混淆矩阵:")
    print(confusion_matrix(y_test, y_pred))
```

## 快速入门提示

1. **环境搭建**：
   ```bash
   pip install numpy pandas matplotlib seaborn scikit-learn jupyter
   ```

2. **学习路径**：
   ```python
   # 第一步：掌握NumPy基础
   import numpy as np
   arr = np.array([1, 2, 3, 4, 5])
   print(arr * 2)  # 向量化操作
   
   # 第二步：学习Pandas
   import pandas as pd
   df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
   print(df.describe())
   
   # 第三步：数据可视化
   import matplotlib.pyplot as plt
   plt.plot([1, 2, 3, 4], [1, 4, 2, 3])
   plt.show()
   
   # 第四步：机器学习
   from sklearn.linear_model import LinearRegression
   model = LinearRegression()
   ```

3. **实践项目建议**：
   - Kaggle入门竞赛
   - 分析公开数据集（如泰坦尼克号生存预测）
   - 构建简单的预测模型
   - 数据清洗和探索性数据分析

4. **推荐资源**：
   - 《Python数据科学手册》
   - Kaggle Learn微课程
   - Scikit-learn官方教程
   - Pandas官方10分钟入门指南