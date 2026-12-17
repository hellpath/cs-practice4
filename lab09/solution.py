import numpy as np

def make_hours():
    return np.arange(0, 24, 3).tolist()

def vector_report(values):
    arr = np.array(values)
    return {
        "third": arr[2],
        "last": arr[-1],
        "middle": arr[2:6].tolist(),
        "every_second": arr[::2].tolist(),
        "reversed": arr[::-1].tolist()
    }