"""Independent audit of the candidate eWTW ICE phase CSV, November 2026.

Usage: python3 -I ice001_independent_replay.py path/to/phase-loads.csv
Inputs are B's declared scenario assumptions. No aircraft validation is implied.
"""
import argparse
import csv
import hashlib
import math
from collections import Counter, defaultdict
from pathlib import Path

SCENARIOS = {
    'DIRECT': [('stand_taxi', 0, 0), ('takeoff', 2, 1000), ('climb', 13, 10000),
               ('cruise_FL310_dry', 0, 31000), ('descent', 17, 10000),
               ('approach_landing', 10, 2500), ('taxi_in', 0, 0)],
    'ADD_HOLD': [('hold_in_icing', 45, 5000)],
    'ADD_CRUISE': [('cruise_in_icing_alternate_altitude', 60, 20000)],
    'ADD_TAXI': [('taxi_out_if_activated', 10, 0)],
    'ALTERNATE_89': [('takeoff_climb', 15, 10000), ('first_descent', 17, 10000),
                     ('approach_missed', 15, 2500), ('climb_to_alternate', 15, 10000),
                     ('cruise_to_alternate_dry', 0, 31000), ('second_descent', 17, 10000),
                     ('approach_landing', 10, 2500)],
}
CASES = {'A-cyc-1':'S07', 'A-cyc-4':'S07', 'A-evap':'S08', 'B':'S11',
         'C-strip-1':'S07+S11', 'C-strip-4':'S07+S11',
         'D-electric':'S11+S12', 'D-bleed':'S11+S12'}
COLUMNS = ('airframe_mean_active_kW','airframe_conditional_peak_kW',
           'prop_reference_active_kW','inlet_reference_active_kW',
           'combined_increment_mean_active_kW','combined_conditional_coincident_peak_kW',
           'electric_encounter_energy_kWh','bleed_increment_active_kg_s','bleed_encounter_mass_kg')

def airframe(case, altitude_m):
    length = 28 + 8
    efficiency = 0.95
    em_mean = 0.300 * length / (42 * 0.3048)
    if case.startswith('A-cyc'):
        # The audit uses the nominal 1.55 factor of the assessment for a
        # second calculation directly from the tunnel zone widths and timing.
        a,b,c = (5,10,8) if case.endswith('1') else (12,16,15)
        mean = 1.55*(.75*a+(2*b+5*c)/12)/7.75
        peak = 1.55*(.75*a+max(2*b,5*c))/7.75
        area = length*.19685
        return mean*area/efficiency, peak*area/efficiency, 0
    if case == 'A-evap':
        power = 160*length/(8*3.556)
        return power,power,0
    if case == 'B':
        return em_mean,4*em_mean,0
    if case.startswith('C-strip'):
        density = 7.75 if case.endswith('1') else 18.60
        heater = length*.025*density/efficiency
        return heater+em_mean,heater+4*em_mean,0
    if case == 'D-electric':
        temperature = 288.15-.0065*altitude_m
        pressure = 101325*(temperature/288.15)**5.25588
        work = 0.045*1005*temperature*((1+221000/pressure)**(2/7)-1)/(1000*.65)
        return .18+work,.18+2*work,0
    if case == 'D-bleed':
        return .18,.18,.045
    raise ValueError(case)

def verify(path):
    with path.open(newline='') as stream:
        rows = list(csv.DictReader(stream))
    phase_lookup = {(s,p):(t,ft*.3048) for s,phases in SCENARIOS.items() for p,t,ft in phases}
    expected = {(s,p,c) for s,p in phase_lookup for c in CASES}
    observed = Counter((r['scenario'],r['phase'],r['option_case']) for r in rows)
    if expected != set(observed) or set(observed.values()) != {1}:
        raise ValueError('Missing, duplicate or unknown phase/option records')
    rounding = Counter()
    max_delta = 0
    divergent_cases = set()
    totals = defaultdict(float)
    for row in rows:
        scenario, phase, case = row['scenario'], row['phase'], row['option_case']
        t,h = phase_lookup[scenario,phase]
        altitude = float(row['altitude_for_compressor_m'])
        if (float(row['exposure_min']) != t or not math.isfinite(altitude) or abs(altitude-h)>.05
            or row['class']!='D' or row['method_source'] != CASES[case]):
            raise ValueError(f'Metadata mismatch for {scenario}/{phase}/{case}')
        a,p,b = airframe(case,h)
        ref = 9.05+5.63
        values = [a,p,9.05,5.63,a+ref,p+ref,(a+ref)*t/60,b,b*t*60] if t else [0]*9
        actual = [float(row[k]) for k in COLUMNS]
        if not all(math.isfinite(value) for value in actual):
            raise ValueError(f'Non-finite numerical value for {scenario}/{phase}/{case}')
        errors = [abs(value-round(v,5)) for value,v in zip(actual,values)]
        err = max(errors)
        max_delta=max(max_delta,err)
        if err>1e-4+1e-10:
            raise ValueError(f'Numerical mismatch {scenario}/{phase}/{case}: {err:.6f}')
        label = 'within_0.0001' if err>1e-10 else 'equal_at_5dp'
        rounding[label]+=1
        if label!='equal_at_5dp':
            divergent_cases.add(case)
        totals[scenario,case]+=values[6]
    print('sha256',hashlib.sha256(path.read_bytes()).hexdigest())
    print('rows',len(rows),'numeric cells',len(rows)*len(COLUMNS),dict(rounding),
          'largest absolute numeric difference',round(max_delta,6),
          'cases with rounding differences',sorted(divergent_cases))
    print('option / direct kWh / direct+hold kWh / alternate kWh')
    for case in CASES:
        direct=totals['DIRECT',case]
        print(case,*(f'{x:.2f}' for x in (direct,direct+totals['ADD_HOLD',case],totals['ALTERNATE_89',case])))
    # The numerical replay above reproduces the archived CSV. This separate
    # comparison checks its phase labels against FAA CT-TN86/11, pp. 17–18.
    faa_alternate = {'takeoff_climb': 15, 'first_descent': 17, 'approach_missed': 15,
                     'climb_to_alternate': 17, 'cruise_to_alternate_dry': 0,
                     'second_descent': 15, 'approach_landing': 10}
    for phase, minutes in faa_alternate.items():
        archived = phase_lookup['ALTERNATE_89', phase][0]
        if archived != minutes:
            print(f'FAA phase difference: {phase}: CSV {archived} min, FAA {minutes} min')
    print('FAA alternate total (min)', sum(faa_alternate.values()))
    print('FAA lower-altitude hold total (min)', sum((15,60,15,45,10)))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file',type=Path)
    verify(parser.parse_args().csv_file)
