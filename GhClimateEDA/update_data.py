"""Download station temperatures after 2020 from NOAA GHCN-Daily.

Run from the GhClimateEDA folder, with an internet connection:
    python update_data.py

Replaces data_weatherGH/noaa_update.csv, which the current status notebook
picks up automatically the next time it is run.
"""
from pathlib import Path
from urllib.request import urlopen

import pandas as pd

URL = 'https://www.ncei.noaa.gov/pub/data/ghcn/daily/all/{}.dly'
DATA = Path(__file__).resolve().parent / 'data_weatherGH'
START = '2021-01-01'   # the original file ends on 2020-12-31


def parse_dly(text):
    """Read GHCN-Daily fixed-width text; return a table of DATE, TAVG, TMAX, TMIN in °C.

    Values are stored in tenths of °C. Missing values (-9999) and values that
    failed a NOAA quality check (QFLAG not blank) are left out.
    """
    rows = []
    for line in text.splitlines():
        element = line[17:21]
        if element not in ('TAVG', 'TMAX', 'TMIN'):
            continue
        line = line.ljust(269)
        year, month = int(line[11:15]), int(line[15:17])
        for day in range(31):
            block = line[21 + day * 8: 29 + day * 8]
            value, qflag = block[:5].strip(), block[6]
            if value and value != '-9999' and qflag == ' ':
                rows.append((pd.Timestamp(year, month, day + 1), element, int(value) / 10))
    table = pd.DataFrame(rows, columns=['DATE', 'ELEMENT', 'VALUE'])
    table = table.pivot(index='DATE', columns='ELEMENT', values='VALUE')
    return table.reindex(columns=['TAVG', 'TMAX', 'TMIN']).reset_index()


def main():
    original = pd.read_csv(DATA / '1619559410439.csv', low_memory=False)
    stations = original.iloc[:, 0].dropna().str.replace('GHCND:', '').unique()
    parts = []
    for station in stations:
        with urlopen(URL.format(station), timeout=120) as response:
            table = parse_dly(response.read().decode('ascii'))
        table = table[table['DATE'] >= START]
        table.insert(0, 'ID', station)
        print(station, len(table), 'days, latest', table['DATE'].max())
        parts.append(table)
    result = pd.concat(parts, ignore_index=True)
    result.to_csv(DATA / 'noaa_update.csv', index=False)
    print('Saved', len(result), 'rows to', DATA / 'noaa_update.csv')


if __name__ == '__main__':
    main()
