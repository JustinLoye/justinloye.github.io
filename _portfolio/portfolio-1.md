---
title: "PyBGPKITStream"
excerpt: "A drop-in replacement for [PyBGPStream](https://github.com/CAIDA/bgpstream) using [BGPKIT](https://github.com/bgpkit/pybgpkit)<br/><img src='/images/portfolio/stack.png' width='400' style='max-width:100%; height:auto;' alt='Stack diagram'>"
collection: portfolio
# tags: ["python", "bgp"]
---

A drop-in replacement for PyBGPStream using BGPKIT

```bash
pip install pybgpkitstream
```

```python
import datetime
from pybgpkitstream import BGPStreamConfig, BGPKITStream

config = BGPStreamConfig(
    start_time=datetime.datetime(2010, 9, 1, 0, 0),
    end_time=datetime.datetime(2010, 9, 1, 1, 59),
    collectors=["route-views.sydney", "route-views.wide"],
    data_types=["ribs", "updates"],
)

stream = BGPKITStream.from_config(config)

n_elems = 0
for _ in stream:
    n_elems += 1
    
print(f"Processed {n_elems} BGP elements")
```
