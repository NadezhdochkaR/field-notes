#!/usr/bin/env python3
"""How much heat did the greenhouse get while it was also being vented for warmth?

Counts pipe heat in the hours when BOTH are true:
  - the air is warmer than the ventilation temperature you set yourself (the lower one, if the two sides differ), and
  - the vents are open (lee side % + wind side % > 5).
Then says how much of it came while the pipe sat at the minimum pipe temperature you set (within 3 C).

Pipe heat is approximated by (pipe - air) in degrees; differences up to 2 C are ignored in the counted hours.
If a daily heat meter is available, each day's kWh is spread over the day by that difference.

Needs: Python 3, pandas, numpy   (pip install pandas numpy)

1) Your own climate computer export, any interval up to about 15 minutes:
   python3 heat_and_vent.py my.csv --time time --air Tair --pipe Tpipe --heat-sp HeatSP --vent-sp VentSP \\
           --vents VentLee,VentWind [--min-pipe MinPipe] [--season-kwh 160] [--decimal ,] [--dayfirst]
   --vent-sp takes one column or two (lee,wind). Semicolon-separated files are recognised.
   This mode has no daily meter and one pipe, so it can differ by a few points from mode 2.
2) The open data used in the note (git clone https://github.com/CEAOD/Data):
   python3 heat_and_vent.py --open-data ./Data
"""
import argparse, os, sys
import numpy as np, pandas as pd

OPEN, HOLD, LIFT = 5.0, 3.0, 2.0

def analyse(air, pipes, heat_sp, vent_sp, vents, min_pipe=None, day=None, meter=None, too_dry=None):
    air, heat_sp, vent_sp = (np.asarray(x, float) for x in (air, heat_sp, vent_sp))
    diff = sum(np.nan_to_num(np.clip(np.asarray(p, float) - air, 0, None)) for p in pipes)
    heat, total = diff, diff.sum()
    if meter is not None:
        per_day = pd.Series(diff).groupby(day).transform('sum').values
        heat = np.where(per_day > 0, diff / np.where(per_day > 0, per_day, 1), 0) * np.array([meter.get(d, 0) for d in day])
        total = sum(meter.values())
    both = (diff > LIFT) & (air > vent_sp) & (np.asarray(vents, float) > OPEN)
    r = dict(rows=int((np.isfinite(air) & np.isfinite(vent_sp)).sum()), total=total,
             both=100 * heat[both].sum() / total, gap=float(np.nanmedian(vent_sp - heat_sp)) if np.isfinite(vent_sp - heat_sp).any() else np.nan, minpipe=np.nan, dry=np.nan)
    if min_pipe is not None:
        mp = np.asarray(min_pipe, float)
        r['minpipe'] = 100 * heat[both & (mp > air) & (np.asarray(pipes[0], float) <= mp + HOLD)].sum() / total
    if too_dry is not None and heat[both].sum() > 0:
        r['dry'] = 100 * heat[both & too_dry].sum() / heat[both].sum()
    return r

def numbers(path):
    d = pd.read_csv(path, low_memory=False)
    keep = [c for c in d if c.lower() == 'date']
    return d[keep].join(d.drop(columns=keep).apply(pd.to_numeric, errors='coerce'))

def cucumber_2018(root):
    r = os.path.join(root, 'GH_Cucumber', 'AutonomousGreenhouseChallenge2018')
    # AiCU's file lists the setpoints of all six compartments; number 4 is its own, and its heating column is empty.
    for team in ['Reference(Growers)', 'Sonoma', 'Croperators', 'iGrow', 'AiCU', 'deep_greens']:
        own = '_4' if team == 'AiCU' else ''
        g, v, e = (numbers(os.path.join(r, team, f)) for f in ('Greenhouse_climate.csv', 'vip.csv', 'ResourceCalculations.csv'))
        assert np.nanmax(abs(g.GHtime.values - v.time.values)) < 1e-4   # same rows; do not join on float time
        day = np.floor(g.GHtime.values + 1e-6)
        meter = dict(zip(np.floor(e.time.values + 1e-6), e.Heating_Energy.fillna(0).values))
        dry = (g.HumDef >= 1.2 * v.HumDef_Vip).values                   # measured in g/m3, set in g/kg
        yield '2018 cucumber', team, analyse(g.Tair, [g.PipeLow, g.PipeGrow], v['HeatTemp_Vip' + own], np.fmin(v['VentLeew_Vip' + own], v['VentWind_Vip' + own]),
                                             g.VentLee.fillna(0) + g.Ventwind.fillna(0), v.MinPipeLow_Vip, day, meter, dry)

def lettuce_2022(root):
    r = os.path.join(root, 'GH_Lettuce', 'Koidra.AGC2022.1')
    for team in ['Reference', 'CVA', 'DigitalCucumbers', 'Koala', 'MondayLettuce', 'VeggieMight']:
        g, v = (numbers(os.path.join(r, team, f)) for f in ('GreenhouseClimate.csv', 'GreenhouseControls.csv'))
        assert (g.Date == v.Date).all()
        yield '2022 lettuce', team, analyse(g.Tair, [g.Tpipe], v.heating_temp_vip, np.fmin(v.vent_templee_vip, v.vent_tempwind_vip),
                                            g.VentLee.fillna(0) + g.VentWind.fillna(0), v.net_pipe_vip)

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('csv', nargs='?'); a.add_argument('--open-data', metavar='DIR')
    for x in ('time', 'air', 'pipe', 'heat-sp', 'vent-sp', 'min-pipe', 'vents'): a.add_argument('--' + x)
    a.add_argument('--season-kwh', type=float, help='heat used over the period, kWh per m2')
    a.add_argument('--decimal', default='.'); a.add_argument('--dayfirst', action='store_true')
    o = a.parse_args(); f = lambda x: '-' if not np.isfinite(x) else f'{x:.1f}'
    if o.open_data:
        if not os.path.isdir(os.path.join(o.open_data, 'GH_Cucumber')): sys.exit(f'No GH_Cucumber folder in {o.open_data}. First: git clone https://github.com/CEAOD/Data')
        print(f"{'season':15}{'compartment':20}{'rows':>7}{'kWh/m2':>9}{'heated+vented %':>17}{'at min pipe %':>15}{'vent-heat gap C':>17}{'drier than set, %':>19}")
        for s in (cucumber_2018, lettuce_2022):
            for season, team, r in s(o.open_data):
                k = f"{r['total']:.1f}" if s is cucumber_2018 else '-'
                print(f"{season:15}{team:20}{r['rows']:>7}{k:>9}{f(r['both']):>17}{f(r['minpipe']):>15}{f(r['gap']):>17}{f(r['dry']):>19}")
        return
    need = [x for x in ('csv', 'air', 'pipe', 'heat_sp', 'vent_sp', 'vents') if not getattr(o, x)]
    if need: a.print_help(); sys.exit('\nMissing: ' + ', '.join(need))
    if not os.path.isfile(o.csv): sys.exit(f'No such file: {o.csv}')
    d = pd.read_csv(o.csv, sep=None, engine='python', decimal=o.decimal); d.columns = [str(c).strip() for c in d]
    split = lambda x: [c.strip() for c in x.split(',')]
    asked = [c for x in (o.time, o.air, o.pipe, o.heat_sp, o.vent_sp, o.min_pipe, o.vents) if x for c in split(x)]
    lost = [c for c in asked if c not in d]
    if lost: sys.exit(f"No such column: {', '.join(lost)}\nColumns in the file: {', '.join(d)}")
    n = lambda c: pd.to_numeric(d[c.strip()], errors='coerce')
    empty = [c for c in asked if c != (o.time or '').strip() and n(c).isna().all()]
    if empty: sys.exit(f"No numbers in: {', '.join(empty)}. If the file uses a decimal comma, add --decimal ,")
    vents = sum(n(c).fillna(0) for c in split(o.vents)); vent_sp = pd.concat([n(c) for c in split(o.vent_sp)], axis=1).min(axis=1)
    r = analyse(n(o.air), [n(o.pipe)], n(o.heat_sp), vent_sp, vents, n(o.min_pipe) if o.min_pipe else None)
    print(f"Rows with air and setpoint: {r['rows']} of {len(d)}")
    print(f"Heat given while vented for warmth: {r['both']:.1f}% of all pipe heat" + (f", about {r['both'] / 100 * o.season_kwh:.0f} kWh/m2" if o.season_kwh else ''))
    if o.min_pipe: print(f"  of which at your minimum pipe temperature: {r['minpipe']:.1f}% of all pipe heat")
    print(f"Median gap between ventilation and heating temperature: {f(r['gap'])} C")
    if o.time:
        raw = d[o.time.strip()]
        t = pd.to_datetime(raw, unit='D', origin='1899-12-30', errors='coerce') if pd.api.types.is_numeric_dtype(raw) else pd.to_datetime(raw, errors='coerce', dayfirst=o.dayfirst)
        w = np.clip(n(o.pipe) - n(o.air), 0, None).fillna(0); b = (w > LIFT) & (n(o.air) > vent_sp) & (vents > OPEN)
        h = (w * b).groupby(t.dt.hour).sum()
        if t.isna().mean() > .1: print('Time column could not be read, hours are not shown')
        elif h.sum() > 0: print('Hours of the day with most of it:', ', '.join(f'{int(x)}:00' for x in h.sort_values(ascending=False).index[:4]))

if __name__ == '__main__': main()
