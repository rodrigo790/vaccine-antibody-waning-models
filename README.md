# Can two early group means forecast late binding IgG after CoronaVac?

Mean anti-S/N IgG declined from 67.41 AU/mL at month 1 (n=89) to 24.29 at month 3 (n=88) and 9.42 at month 6 (n=90). The log-linear forecast was 5.26 AU/mL. Its absolute log error was 0.584 versus 0.947 for carrying forward the month-3 mean.

![Can two early group means forecast late binding IgG after CoronaVac?](results/waning_curves.png)

## Study design

Use the eLife Figure 4 source workbook, anti S+N IgG sheet. Select V2-1m, V2-3m and V2-6m. Compute each mean from available values. Fit log concentration against months 1 and 3 and score month 6 once. Plot mean ±1.96 SEM. Exclude the booster period.

The source workbook lacks explicit participant identifiers. Changing denominators can affect trends. The fitted half-life describes group means and the intervals in the figure describe observed means.

## Reproduce

Use Python 3.12 from this directory in a fresh virtual environment. The analysis downloads the cited public inputs on its first run. Set `BSC_CACHE` to reuse an existing private cache. The offline tests run with the core dependencies.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -v
python verify.py
python analysis.py
```

The checksum command verifies the committed release. Reruns can change benchmark timings, compressed file timestamps and rendered graphics.

## Data and results

- [Primary results](results/model_comparison.csv)
- [All output tables and figures](results/)
- [Input provenance and checksums](data/sources.json)
- [Protocol](docs/protocol.md)
- [Original data or method](https://doi.org/10.7554/eLife.84056)

The MIT license covers repository code. Original datasets, model weights and structural coordinates retain the terms of their providers. Only aggregate results are redistributed here.
