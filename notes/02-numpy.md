# NumPy: the parts that matter

NumPy is behind almost all of my ML and computer vision code. An OpenCV image
is a NumPy array, and a PyTorch tensor behaves almost exactly like one.

---

## 1. Arrays have a shape and a dtype

```python
import numpy as np
x = np.zeros((28, 28))
x.shape    # (28, 28)
x.dtype    # float64
x.ndim     # 2
```

- **shape:** the size along each dimension. A grayscale image is `(height, width)`. A color image is `(height, width, 3)`. A batch of MNIST images is `(60000, 784)`.
- **dtype:** what kind of number every element is. All elements share one dtype.

When something breaks, print `.shape` and `.dtype` first. Most NumPy bugs are one
of those two being different from what you thought.

---

## 2. dtype bugs: the computer vision classic

Images load as `uint8`: whole numbers from 0 to 255. Arithmetic on `uint8`
**wraps around** instead of going past the edge:

```python
a = np.array([250], dtype=np.uint8)
a + np.uint8(10)    # array([4])   not 260
np.array([10], dtype=np.uint8) - np.array([20], dtype=np.uint8)   # array([246])  not -10
```

So subtracting two images, blurring, or computing gradients in `uint8` gives
garbage, with no error. The habit:

1. Convert to float **before** doing math: `img = img.astype(np.float64)` (or `float32`).
2. Do the math.
3. Clip and convert back only to save or display: `np.clip(out, 0, 255).astype(np.uint8)`.

Some OpenCV functions also insist on a specific dtype (like `float32` for remap
coordinate grids), which is why you see `.astype(np.float32)` right before them.

**`astype` always makes a copy.** It never changes the original array.

---

## 3. Reshape and flatten

`reshape` changes the shape without changing the data, as long as the total
count matches.

```python
img = np.arange(784).reshape(28, 28)   # 784 = 28 x 28
flat = img.reshape(784)                # back to one row
img.reshape(-1)                        # -1 means "work this dimension out for me"
```

MNIST stores each image as 784 numbers in a row. `visualize.py` reshaped them to
`(28, 28)` to draw, and the network took them flat.

---

## 4. Vectorization: no Python loops

NumPy operations work on whole arrays at once, in compiled C code:

```python
images = images / 255.0          # every pixel of all 60,000 images, one line
labels == 5                      # an array of True/False, one per label
```

A Python `for` loop over 47 million pixels takes seconds. The vectorized line
takes milliseconds. Rule of thumb: if you're looping over the elements of an
array, there's probably a NumPy function that does it for you.

**Boolean masks** are a big part of this:

```python
scores = np.array([3, 9, 1, 7])
scores[scores > 5]          # array([9, 7])
scores[scores > 5] = 0      # set those to 0
np.where(scores > 5, 1, 0)  # 1 where true, 0 elsewhere
```

---

## 5. Broadcasting

When two arrays have different shapes, NumPy stretches the smaller one to match,
if the shapes are compatible. Compare shapes from the **right**: each pair of
sizes must be equal, or one of them must be 1.

```python
X = np.ones((64, 128))     # 64 images, 128 hidden values each
b = np.zeros(128)          # one bias per hidden neuron
(X + b).shape              # (64, 128): b is added to every row
```

That's how `np.dot(image, weights1) + bias1` worked in `full_network.py`.

**The trap:** broadcasting can succeed when you didn't want it to:

```python
col = np.ones((3, 1))
row = np.array([1, 2, 3])
(col + row).shape          # (3, 3). Not an error. Probably not what you meant.
```

If a result has a surprising shape, an accidental broadcast is the first suspect.

---

## 6. Axis

Most reductions (`sum`, `mean`, `max`, `argmax`) take `axis=`, the dimension that
gets **collapsed**:

```python
m = np.array([[1, 2],
              [3, 4]])
m.sum(axis=0)    # [4, 6]   collapse rows, one answer per column
m.sum(axis=1)    # [3, 7]   collapse columns, one answer per row
m.sum()          # 10       everything
```

`outputs.argmax(dim=1)` in PyTorch (PyTorch says `dim`, NumPy says `axis`) means:
for each image (row), which of the 10 columns has the highest score.

---

## 7. The three multiplications

| Code | What it does | Shapes |
|---|---|---|
| `a * b` | element by element | same shape (or broadcastable) |
| `np.dot(a, b)` or `a @ b` | matrix multiplication / dot product | `(n, k) @ (k, m)` gives `(n, m)` |
| `np.outer(a, b)` | every pair multiplied | `(n,)` and `(m,)` give `(n, m)` |

In backprop: the forward pass uses `@` (inputs times weights), and the weight
gradient for one example uses `np.outer` (inputs times errors), which is why the
gradient has the same shape as the weight matrix.

**Matching inner dimensions** is the rule for `@`: `(784,) @ (784, 128)` works,
`(784,) @ (128, 784)` doesn't. When `@` fails, write the shapes down side by side.

---

## 8. Views vs copies

Slicing a NumPy array gives a **view**: a window onto the same memory.

```python
x = np.arange(6).reshape(2, 3)
v = x[:, :2]
v[0, 0] = 99
x[0, 0]          # 99. The original changed.
```

This is different from Python lists, where slicing copies. If you need an
independent array, use `x.copy()` or `np.copy(x)`. Functions that modify an
image in place should usually copy their input first.

---

## 9. Random numbers

```python
rng = np.random.default_rng(seed=0)
rng.normal(size=(784, 128)) * 0.01   # small random weights
```

Setting a **seed** makes "random" results repeatable, which matters for tests
and for comparing two versions of a model fairly. `network.py` used the older
style, `np.random.randn(...)`, with no seed. That's why each run gave a slightly
different accuracy.

---

## 10. From NumPy to PyTorch

| NumPy | PyTorch |
|---|---|
| `np.array(x)` | `torch.tensor(x)` |
| `x.shape` | `x.shape` |
| `x.astype(np.float32)` | `x.to(torch.float32)` or `x.float()` |
| `axis=1` | `dim=1` |
| `a @ b` | `a @ b` |
| `x.argmax(axis=1)` | `x.argmax(dim=1)` |

The big difference: tensors can record the operations done on them so
`loss.backward()` can compute gradients, and they can run on a GPU.
