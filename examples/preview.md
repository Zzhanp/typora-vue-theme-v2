# Vue · 写给未来的自己

一篇好的技术笔记，会留下做决定时的上下文。下次打开它，你既能找到**当时的结论**，也能看懂每个取舍背后的原因。

## 把问题说清楚

在 [Vue](https://vuejs.org/) 中，计算属性会根据响应式依赖缓存结果。购物车里的商品数量发生变化时，页面上的 `total` 也应该跟着更新。

> 写下一个可以复现的例子。让读者只改一个数字，就能观察到结果的变化。

### 从一张清单开始

| 商品 | 单价 | 数量 | 小计 |
| :--- | ---: | ---: | ---: |
| 手冲壶 | ¥ 168 | 1 | ¥ 168 |
| 滤纸 | ¥ 25 | 2 | ¥ 50 |
| 咖啡豆 | ¥ 88 | 1 | ¥ 88 |

### 让总价随数量变化

```js
import { computed, ref } from 'vue'

const items = ref([
  { name: '手冲壶', price: 168, count: 1 },
  { name: '滤纸', price: 25, count: 2 },
  { name: '咖啡豆', price: 88, count: 1 }
])

// 修改数量后，合计随之更新
const total = computed(() =>
  items.value.reduce((sum, item) => sum + item.price * item.count, 0)
)
```

---

## 核对结果

1. 初始总价应为 **¥ 306**。
2. 将滤纸数量改为 3。
   - 预期小计为 ¥ 75。
   - 预期总价为 ==¥ 331==。

- [x] 验证单件与多件商品
- [ ] 验证空购物车
- [ ] 对比浅色与深色下的正文、代码和表格

#### 边界情况

> 空购物车应显示 0。
>
> > 若价格以分为单位存储，在展示时统一转换。

##### 排版检查

*斜体说明*、~~旧价格~~、H₂O、E = mc²、café、Ελληνικά、Привет、Tiếng Việt。[^note]

###### 计算公式

$$
T = \sum_{i=1}^{n} p_i q_i
$$

## 多语言示例

```sql
SELECT SUM(price * quantity) AS total FROM cart WHERE user_id = 42;
```

```python
def total(items):
    return sum(row["price"] * row["count"] for row in items)
```

```java
int total = items.stream().mapToInt(i -> i.price * i.count).sum();
```

```json
{"name": "滤纸", "price": 25, "count": 3}
```

```mermaid
graph LR
  A[商品数量] --> B[计算总价]
  B --> C[更新页面]
```

[^note]: 本页数据仅用于展示排版。
