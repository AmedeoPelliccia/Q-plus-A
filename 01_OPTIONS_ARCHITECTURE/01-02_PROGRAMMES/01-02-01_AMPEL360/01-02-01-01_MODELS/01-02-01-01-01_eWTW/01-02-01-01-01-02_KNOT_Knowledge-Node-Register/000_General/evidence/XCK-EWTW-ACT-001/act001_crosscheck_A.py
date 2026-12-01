#!/usr/bin/env python3
"""Replay the numbers in ACT report A v0.1.0 (D1–D8), offline, with the standard library.

Usage: python3 -I act001_crosscheck_A.py 'Texto pegado(3).txt'
Each numerical comparison is to a token in the supplied Markdown. A pass refers
to printed precision and A's assumptions. It does not validate source attribution,
installation, power boundaries, certification or maturity.
"""
import argparse
import re
from collections import Counter
from decimal import Decimal
from pathlib import Path


NUMBER = re.compile(r"(?<!\d)[−-]?\d+(?:,\d{3})*(?:\.\d+)?")
# Physical NASA/CR-2007-214461 Vol. 1, p.4, Table 2. Order: maximum FC,
# maximum EMP, minimum FC, minimum EMP. Those are power budgets, not samples.
NASA = [
    (10, 9.09, 16.78, 5.05, 9.33),
    (1, 2.05, 22.44, 1.14, 12.44),
    (19, 11.14, 22.40, 6.18, 12.44),
    (175, 2.05, 5.56, 1.14, 3.11),
    (20, 2.05, 22.44, 1.14, 12.44),
    (3, 11.14, 22.44, 6.18, 12.44),
    (10, 9.09, 16.80, 5.05, 9.33),
]


def table_rows(report):
    section = report.split("<!-- derived:begin -->", 1)[1].split("<!-- derived:end -->", 1)[0]
    rows = {}
    # A section may contain two Markdown tables. Start reading data only after
    # the separator row so repeated table-column headings cannot be counted.
    number = None
    reading = False
    for line in section.splitlines():
        heading = re.match(r"\*\*D([1-8])\.", line)
        if heading:
            number = int(heading[1])
            if number in rows:
                raise ValueError(f"Duplicate D{number}")
            rows[number] = []
        if not line.startswith("|"):
            reading = False
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            reading = True
        elif reading:
            rows[number].append(cells)
    return rows


def expected_rows():
    # Compare numeric cells to inputs or calculations. The first text column
    # identifies the physical row and is excluded. Within ranges check both ends.
    minutes = sum(row[0] for row in NASA)
    powers = list(zip(*(row[1:] for row in NASA)))
    energy = [sum(row[0] * p for row, p in zip(NASA, column)) / 60 for column in powers]
    means = [e * 60 / minutes for e in energy]
    peaks_over_means = [max(column) / mean for column, mean in zip(powers, means)]
    expected = {1: [*NASA, [minutes, *energy], [minutes, *means], peaks_over_means]}
    ratios = [(3.8,), (2.2,), (2.4,), (7.57,), (3.2, 3.8), (0.7, 0.76), (4.5,), (1.4,), (2,)]
    expected[2] = [[*r, *[10/x for x in reversed(r)]] for r in ratios]
    psi_pa = 6894.757293168
    expected[3] = [
        [141*0.45359237], [3000*psi_pa/1e6, 3000*psi_pa/1e5],
        [5000*psi_pa/1e6, 5000*psi_pa/1e5], [21, 210e5/psi_pa],
        [35, 350e5/psi_pa], [350/210], [5000/3000],
    ]
    expected[4] = [[15/30], [5250 / (15e-3/60) / 1e5], [5.25*1]]
    events = [(200, 500, 1500, 15, 1), (1500, 3000, 6000, 40, 1),
              (0, 3000, 6000, 60, 1), (1500, 4000, 10000, 5, 20)]
    expected[5] = [[600, 1500, 5000]]
    for low, nominal, high, seconds, count in events:
        expected[5].append([low, nominal, high, seconds, count,
                            *[w*seconds*count/1000 for w in (low, nominal, high)]])
    approach, deploy = NASA[4], NASA[5]
    expected[5].extend([[1.5/approach[1], 1.5/approach[3]],
                        [5/approach[1], 5/approach[3]],
                        [4/deploy[1], 4/deploy[3]],
                        [1.5/sum(approach[1:3]), 1.5/sum(approach[3:5])]])
    mass = 44100
    combined_mean = 1740 / 30  # A's denominator; original study models a round trip.
    expected[6] = [[mass*.03], [mass*.005], [mass*(.03-.005)], [10], [15], [15], [20],
                   [combined_mean], [combined_mean*.4], [combined_mean/.4]]
    kinetic_mj = mass*72**2/2e6
    rto_mean_mw = kinetic_mj/(72/1.8)
    expected[7] = [[44.1, kinetic_mj, 1.8, 72/1.8, rto_mean_mw],
                   [1000*75**2/2e6, 3.1, 75/3.1, 1000*75*3.1/2e6],
                   [100*.003/rto_mean_mw]]
    efficiencies = [(.8, .9), (.4, .6), (.75,), (.5,)]
    expected[8] = []
    for values in efficiencies:
        inputs = [1/x for x in reversed(values)]
        expected[8].append([*values, *inputs, *[x-1 for x in inputs]])
    return expected


def verify(path):
    received = table_rows(path.read_text(encoding="utf-8-sig"))
    expected = expected_rows()
    if set(received) != set(expected):
        raise ValueError("D1–D8 expected.")
    checked = Counter()
    failures = []
    for table, wanted_rows in expected.items():
        actual = received[table]
        if len(actual) != len(wanted_rows):
            raise ValueError(f"D{table}: {len(actual)} rows, expected {len(wanted_rows)}")
        for row_index, (cells, target) in enumerate(zip(actual, wanted_rows), 1):
            fields = NUMBER.findall(" ".join(cells[1:]))
            if len(fields) != len(target):
                raise ValueError(f"D{table} row {row_index} {cells[0]}: field count differs")
            for field, reference in zip(fields, target):
                value = Decimal(field.replace(",", "").replace("−", "-"))
                half_unit = Decimal(1).scaleb(value.as_tuple().exponent) / 2
                # Resolve exact ties at printed precision either way. Small epsilon
                # avoids edge effects when a formula was evaluated in binary floats.
                if abs(value - Decimal(str(reference))) > half_unit + Decimal("0.000000001"):
                    failures.append(f"D{table} row {row_index}, {cells[0]}: {field} vs {reference:g}")
                checked[table] += 1
    if failures:
        raise ValueError("\n".join(failures))
    print("Comparisons at printed precision:", ", ".join(f"D{n}={checked[n]}" for n in sorted(checked)))
    print(f"{sum(checked.values())} numerical fields match under A's stated assumptions.")
    gear = 44100*.03
    print(f"Chakraborty applied 10% gear-mass split at A's scaling: nose {gear*.10:.1f} kg, mains {gear*.90:.1f} kg.")
    print(f"Johansson 1,740 kJ / (4 × 15 s): {1740/(4*15):.1f} kW if each sector cycles twice.")
    print("Maré 30 × 0.25 L/min: 7.5 L/min and 2.625 kW at 210 bar; "
          "15 L/min gives 5.25 kW and 0.50 L/min per actuator.")
    print(f"ELA L10 nominal / high continuous share: {100*1.5/4.19:.1f}% / {100*5/10.23:.1f}%.")
    print(f"ELA L09 + L10 share: {100*1.8/4.19:.1f}% / {100*5.6/10.23:.1f}%.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    try:
        verify(parser.parse_args().report)
    except (OSError, IndexError, ValueError) as exc:
        parser.exit(1, f"Verification failed: {exc}\n")
