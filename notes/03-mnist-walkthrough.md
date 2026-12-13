# What mnist-from-scratch taught me

Repo: [github.com/dwtang612/mnist-from-scratch](https://github.com/dwtang612/mnist-from-scratch)

A handwritten digit classifier built three ways. This note goes file by file:
what each one does, the ideas behind it, and the bugs I hit.

---

## `download_data.py`: reading a binary file format

MNIST isn't a CSV or an image folder. It's four gzip-compressed **binary**
files, raw bytes with a small header at the front.

**Image file layout:**

| Bytes | Meaning |
|---|---|
| 0 to 3 | magic number, 2051 (says "this is an image file") |
| 4 to 7 | number of images (60,000 or 10,000) |
| 8 to 11 | rows (28) |
| 12 to 15 | columns (28) |
| 16 onward | one byte per pixel, 0 to 255 |

The label file is the same idea with an 8-byte header (magic number 2049, then
the count), then one byte per label.

**Reading it:**

```python
with gzip.open(path, "rb") as f:                 # "rb" = read binary
    magic = int.from_bytes(f.read(4), "big")     # 4 bytes -> one integer
    ...
    data = np.frombuffer(f.read(), dtype=np.uint8)   # the rest -> array of bytes
```

- **Big-endian** (`"big"`) means the most significant byte comes first. The file
  format says so; you have to match it or you get nonsense numbers.
- `f.read(4)` moves a position forward through the file. Even when you don't need
  a header value, you still have to read past it. Naming it `_` tells the linter
  "I'm skipping this on purpose."
- `np.frombuffer` turns raw bytes straight into an array with no Python loop.

**How do you know the layout?** You don't guess. The format is documented on the
dataset's original page. Real-world rule: binary formats always come with a
spec, and you read the spec.

**Other patterns in this file:** `os.makedirs(path, exist_ok=True)` (create the
folder unless it exists), `os.path.join` (build paths that work on any OS),
skipping downloads that already exist, and a `FILES` dict so the filenames live
in one place.

**Bugs I hit:**
- `DATA_DIRECTORY = "/data"`: the leading slash made it the root of the whole disk, not a folder in the project.
- `for _, filename in FILES.values():` tried to unpack each filename string into two variables. `.values()` gives one thing per loop; `.items()` gives key and value pairs.
- `DATA_DIR` in one place and `DATA_DIRECTORY` in another: Python treats them as two different names.
- The `if __name__ == "__main__":` block was indented inside `load_labels`, so the script ran and did nothing.

---

## `visualize.py`: looking at the data before modeling it

```python
plt.figure(figsize=(10, 10))           # the canvas, in inches
plt.subplot(5, 5, i + 1)               # a 5 x 5 grid; positions count from 1
plt.imshow(image.reshape(28, 28), cmap="gray")
plt.axis("off")
plt.tight_layout()
plt.savefig("digits.png", bbox_inches="tight")
```

The real lesson: **always look at your data first.** It confirmed the labels
matched the pictures and showed how messy real handwriting is (some 4s look like
9s). That messiness is why you can't write `if` statements to recognize digits.

---

## `network.py`: one neuron

Question it answers: "is this a 5?" (yes/no)

1. **Weighted sum:** `z = image @ weights + bias`. 784 weights, one per pixel.
2. **Sigmoid:** `1 / (1 + e^-z)` squashes any number into 0 to 1, a probability.
3. **Binary cross-entropy loss:** small when confident and right, huge when confident and wrong.
4. **Gradient:** `error = prediction - actual`, then `weight_gradient = error * image`, `bias_gradient = error`.
5. **Update:** `weights -= learning_rate * weight_gradient`.

Result: **95.3%**. But about 90% of digits aren't 5s, so a model that always says
"no" gets 90% while learning nothing. **Accuracy only means something next to a
baseline.**

**Why start weights small and random?** If every weight starts equal, every pixel
gets the same update and the neuron can't learn that some pixels matter more.
Small keeps early outputs near 0.5, so the math doesn't blow up.

**Bugs:** dividing by `225.0` instead of `255.0`, and `rand` (0 to 1, all
positive) instead of `randn` (centered on 0).

---

## `full_network.py`: two layers, all ten digits

```
784 pixels --> 128 hidden (sigmoid) --> 10 outputs (softmax)
```

**Shapes are everything.** Write them down:

| Thing | Shape |
|---|---|
| one image | `(784,)` |
| `weights1` | `(784, 128)` |
| `bias1` | `(128,)` |
| hidden output | `(128,)` |
| `weights2` | `(128, 10)` |
| `bias2` | `(10,)` |
| output | `(10,)` |

Every gradient has the same shape as the thing it updates.

**Softmax** turns 10 raw scores into 10 probabilities that sum to 1, so the
outputs compete. Subtracting `max(z)` first keeps `exp()` from overflowing and
doesn't change the answer.

**One-hot labels:** `5` becomes `[0, 0, 0, 0, 0, 1, 0, 0, 0, 0]`, so the label
has the same shape as the output.

**Backprop, in words:**
1. Output error: `output - target`. (With softmax and cross-entropy together,
   the calculus collapses to exactly this, the same as the single neuron.)
2. Layer 2 weight gradient: `np.outer(hidden, error_output)`.
3. Send the error back through `weights2` to the hidden layer, then multiply by
   the sigmoid's derivative, `hidden * (1 - hidden)`. That's the **chain rule**:
   each layer multiplies in its own local slope.
4. Layer 1 weight gradient: `np.outer(image, error_hidden)`.

Result: **97.4%** on all ten digits.

**Bug:** `test_images = train_images / 255.0` (normalized the wrong array).

---

## `pytorch_network.py`: same network, framework does the work

| What I wrote by hand | PyTorch |
|---|---|
| `weights1`, `bias1` | `nn.Linear(784, 128)` |
| `sigmoid()` | `nn.Sigmoid()` |
| `softmax` + `one_hot` + loss | `nn.CrossEntropyLoss()` (takes raw scores and integer labels) |
| all of backprop | `loss.backward()` |
| `w -= lr * grad` | `optimizer.step()` |

**Things worth remembering:**
- No softmax layer in the model: `CrossEntropyLoss` already applies it. Adding one means applying it twice.
- `optimizer.zero_grad()` every step: PyTorch **adds** new gradients to old ones by default.
- `loss.item()` pulls a plain Python number out of a tensor.
- `torch.no_grad()` for evaluation: no gradient tracking, faster, less memory.
- Labels are `torch.long` (integers); images are `torch.float32`.

**Mini-batches** (`DataLoader`, `batch_size=64`, `shuffle=True`): average the
gradient over 64 images per update. Much faster, and steadier updates, but 64
times fewer updates per epoch.

| Version | Updates per epoch | Test accuracy |
|---|---|---|
| NumPy, one image at a time | 60,000 | 97.43% |
| PyTorch, one image at a time | 60,000 | 97.25% |
| PyTorch, batches of 64, learning rate 0.1 | 938 | 94.37% |
| PyTorch, batches of 64, learning rate 1.0 | 938 | 97.71% |

The NumPy and PyTorch versions agree, which proves the hand-written backprop
was right. The batching rows show **hyperparameter tuning**: fewer steps needed
bigger steps. The loss was still falling at epoch 10, the sign of an
undertrained model.

**Bug:** creating the `DataLoader` above the lines that created the tensors.
Python runs top to bottom; a line can only use names defined above it.

---

## The bigger lessons

1. **Build it by hand once.** `loss.backward()` isn't magic anymore.
2. **Print shapes and dtypes** whenever something is off.
3. **Compare against a baseline** before celebrating a number.
4. **Read the loss curve.** Still falling means train longer or step bigger.
5. **Most bugs were ordering and naming,** not math: indentation, variable names, which array got normalized, which line ran first.
