import numpy as np
import xarray as xr

sample = np.arange(2)
time = np.linspace(0, 42.71, num=610)
x = y = (np.arange(64) + 0.5) * 2 * np.pi / 64
u = np.random.rand(len(sample), len(time), len(x), len(y)) * 3**0.5
v = np.random.rand(len(sample), len(time), len(x), len(y)) * 3**0.5
# print(time.shape, x.shape, y.shape, u.shape)
# print(time[:5], x[:5], y[:5], u[0, :5, :5])

ds = xr.Dataset(
    data_vars={"u": (("sample", "time", "x", "y"), u),
               "v": (("sample", "time", "x", "y"), v)},
    coords={"sample": sample, "time": time, "x": x, "y": y},
    attrs={"description": "Synthetic dataset for testing"},
)
print(f"Dataset: \n{ds}")
ds.to_netcdf("content/synthetic_dataset.nc")