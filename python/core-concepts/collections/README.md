# Python集合框架知识点

## 核心概念速查

### 1. 内置集合类型

#### 列表 (List)
- **特点**：有序、可变、允许重复元素
- **创建**：使用`[]`或`list()`
- **常用操作**：
  - 添加：`append()`, `extend()`, `insert()`
  - 删除：`remove()`, `pop()`, `clear()`
  - 其他：`sort()`, `reverse()`, `index()`, `count()`
- **快速示例**：
  ```python
  # 创建列表
  fruits = ['apple', 'banana', 'cherry']
  
  # 添加元素
  fruits.append('orange')        # ['apple', 'banana', 'cherry', 'orange']
  fruits.extend(['grape', 'pear']) # ['apple', 'banana', 'cherry', 'orange', 'grape', 'pear']
  fruits.insert(1, 'mango')      # ['apple', 'mango', 'banana', 'cherry', 'orange', 'grape', 'pear']
  
  # 访问元素
  print(fruits[0])               # apple
  print(fruits[-1])              # pear
  print(fruits[2:5])             # ['banana', 'cherry', 'orange']
  
  # 修改元素
  fruits[0] = 'peach'
  
  # 删除元素
  fruits.remove('banana')
  popped = fruits.pop()          # 删除并返回最后一个元素
  fruits.clear()                 # 清空列表
  ```

#### 字典 (Dictionary)
- **特点**：无序(3.6前)/有序(3.7+)、可变、键值对、键唯一
- **创建**：使用`{}`或`dict()`
- **常用操作**：
  - 访问：`dict[key]`或`dict.get(key)`
  - 添加/修改：`dict[key] = value`
  - 删除：`del dict[key]`, `dict.pop(key)`, `dict.clear()`
  - 其他：`keys()`, `values()`, `items()`
- **快速示例**：
  ```python
  # 创建字典
  person = {'name': 'Alice', 'age': 30, 'city': 'New York'}
  person2 = dict(name='Bob', age=25, city='Boston')
  
  # 访问元素
  print(person['name'])          # Alice
  print(person.get('age'))       # 30
  print(person.get('country', 'Unknown')) # Unknown (默认值)
  
  # 添加/修改元素
  person['job'] = 'Developer'    # 添加新键值对
  person['age'] = 31             # 修改现有值
  
  # 删除元素
  del person['city']
  age = person.pop('age')        # 删除并返回值
  
  # 遍历字典
  for key in person:
      print(key, person[key])
  
  for key, value in person.items():
      print(key, value)
  ```

#### 集合 (Set)
- **特点**：无序、不可重复、可变
- **创建**：使用`{}`或`set()`
- **常用操作**：
  - 添加：`add()`, `update()`
  - 删除：`remove()`, `discard()`, `pop()`, `clear()`
  - 集合运算：并集`|`、交集`&`、差集`-`、对称差集`^`
- **快速示例**：
  ```python
  # 创建集合
  numbers = {1, 2, 3, 4, 5}
  letters = set('abcde')
  
  # 添加元素
  numbers.add(6)
  numbers.update([7, 8, 9])
  
  # 删除元素
  numbers.remove(9)              # 元素不存在会抛出KeyError
  numbers.discard(10)            # 元素不存在不会抛出错误
  numbers.pop()                  # 随机删除并返回一个元素
  
  # 集合运算
  set1 = {1, 2, 3, 4}
  set2 = {3, 4, 5, 6}
  
  union = set1 | set2            # {1, 2, 3, 4, 5, 6}
  intersection = set1 & set2     # {3, 4}
  difference = set1 - set2       # {1, 2}
  symmetric_diff = set1 ^ set2   # {1, 2, 5, 6}
  ```

#### 元组 (Tuple)
- **特点**：有序、不可变、允许重复元素
- **创建**：使用`()`或`tuple()`
- **常用操作**：
  - 访问：`tuple[index]`
  - 其他：`index()`, `count()`
- **快速示例**：
  ```python
  # 创建元组
  coordinates = (10.5, 20.7)
  colors = ('red', 'green', 'blue')
  single_tuple = (42,)  # 单元素元组，逗号必不可少
  
  # 访问元素
  print(coordinates[0])          # 10.5
  print(colors[-1])              # blue
  
  # 元组解包
  x, y = coordinates
  print(x, y)                    # 10.5 20.7
  
  # 连接元组
  combined = colors + ('yellow', 'purple')
  ```

### 2. collections模块

#### defaultdict
- **特点**：自动为不存在的键提供默认值
- **创建**：`defaultdict(default_factory)`
- **快速示例**：
  ```python
  from collections import defaultdict
  
  # 创建defaultdict，默认值为int (0)
  word_counts = defaultdict(int)
  
  words = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
  for word in words:
      word_counts[word] += 1
  
  print(word_counts)  # defaultdict(<class 'int'>, {'apple': 3, 'banana': 2, 'orange': 1})
  
  # 使用list作为默认工厂
  group_by_first_letter = defaultdict(list)
  for word in words:
      group_by_first_letter[word[0]].append(word)
  ```

#### Counter
- **特点**：用于计数可哈希对象
- **创建**：`Counter(iterable)`
- **快速示例**：
  ```python
  from collections import Counter
  
  # 计算单词频率
  words = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
  word_counts = Counter(words)
  
  print(word_counts)  # Counter({'apple': 3, 'banana': 2, 'orange': 1})
  print(word_counts.most_common(2))  # [('apple', 3), ('banana', 2)]
  
  # 计数器运算
  counter1 = Counter({'a': 3, 'b': 1})
  counter2 = Counter({'a': 1, 'b': 2})
  
  print(counter1 + counter2)  # Counter({'a': 4, 'b': 3})
  print(counter1 - counter2)  # Counter({'a': 2})
  ```

#### OrderedDict
- **特点**：保持元素插入顺序的字典（Python 3.7+中普通dict也保持顺序）
- **创建**：`OrderedDict()`
- **快速示例**：
  ```python
  from collections import OrderedDict
  
  od = OrderedDict()
  od['a'] = 1
  od['b'] = 2
  od['c'] = 3
  
  for key, value in od.items():
      print(key, value)  # 按插入顺序输出: a 1, b 2, c 3
  ```

#### deque
- **特点**：双端队列，支持从两端高效添加和删除元素
- **创建**：`deque(iterable, maxlen=None)`
- **快速示例**：
  ```python
  from collections import deque
  
  # 创建双端队列
  dq = deque([1, 2, 3])
  
  # 添加元素
  dq.append(4)        # 添加到右端
  dq.appendleft(0)    # 添加到左端
  print(dq)           # deque([0, 1, 2, 3, 4])
  
  # 删除元素
  dq.pop()            # 删除右端元素
  dq.popleft()        # 删除左端元素
  print(dq)           # deque([1, 2, 3])
  
  # 旋转
  dq.rotate(1)        # 向右旋转1位
  print(dq)           # deque([3, 1, 2])
  
  # 限制长度的deque
  dq = deque(maxlen=3)
  for i in range(5):
      dq.append(i)
  print(dq)           # deque([2, 3, 4])
  ```

#### namedtuple
- **特点**：命名元组，为元组的元素提供名称
- **创建**：`namedtuple('TypeName', ['field1', 'field2', ...])`
- **快速示例**：
  ```python
  from collections import namedtuple
  
  # 定义namedtuple
  Point = namedtuple('Point', ['x', 'y', 'z'])
  
  # 创建实例
  p1 = Point(10, 20, 30)
  p2 = Point(x=5, y=15, z=25)
  
  # 通过索引访问
  print(p1[0])        # 10
  
  # 通过名称访问（更直观）
  print(p1.x)         # 10
  print(p2.y)         # 15
  
  # 转换为字典
  print(p1._asdict()) # OrderedDict([('x', 10), ('y', 20), ('z', 30)])
  ```

## 常见面试问题

1. **列表和元组的区别？**
   - 列表可变（mutable），元组不可变（immutable）
   - 列表使用`[]`，元组使用`()`
   - 列表的内存开销更大
   - 元组可作为字典键，列表不能
   - 元组在某些情况下性能更好

2. **字典是如何工作的？**
   - 字典使用哈希表实现
   - 通过键的哈希值快速查找值
   - 键必须是可哈希的（不可变类型）
   - Python 3.7+中保证插入顺序
   - 平均查找时间复杂度为O(1)

3. **如何高效地合并两个字典？**
   - Python 3.5+：`{**dict1, **dict2}`
   - `dict1.update(dict2)`
   - 创建新字典并手动合并

4. **列表推导式、字典推导式和集合推导式的区别？**
   - 列表推导式：`[expr for item in iterable if condition]`
   - 字典推导式：`{key_expr: value_expr for item in iterable if condition}`
   - 集合推导式：`{expr for item in iterable if condition}`
   - 生成器表达式：`(expr for item in iterable if condition)`

5. **什么是可迭代对象(iterable)、迭代器(iterator)和生成器(generator)？**
   - 可迭代对象：实现了`__iter__`方法的对象
   - 迭代器：实现了`__iter__`和`__next__`方法的对象
   - 生成器：特殊的迭代器，使用yield语句创建
   - 生成器表达式：使用括号的推导式

## 最佳实践

1. **选择合适的集合类型**：
   - 需要有序且可变：列表
   - 需要唯一元素：集合
   - 需要键值映射：字典
   - 需要不可变序列：元组

2. **使用推导式**：简洁高效地创建集合
   ```python
   squares = [x**2 for x in range(10)]
   ```

3. **避免在循环中频繁修改列表大小**：预先分配空间或使用列表推导式

4. **使用`in`操作符检查元素是否存在**：比遍历更高效

5. **对大集合使用生成器表达式**：减少内存占用
   ```python
   sum(x**2 for x in large_list)
   ```

6. **优先使用`collections`模块的专用集合类型**：当有特殊需求时

7. **注意集合的可哈希性**：字典键和集合元素必须是可哈希的

8. **使用`enumerate()`同时获取索引和值**：
   ```python
   for index, value in enumerate(items):
       print(index, value)
   ```

## 快速入门提示

- 掌握基本集合类型（列表、字典、集合、元组）的特性和操作
- 学习`collections`模块提供的高级集合类型
- 练习使用列表推导式、字典推导式和集合推导式
- 理解可迭代对象、迭代器和生成器的概念和区别
- 学习如何选择合适的集合类型来解决问题
- 注意集合操作的时间复杂度