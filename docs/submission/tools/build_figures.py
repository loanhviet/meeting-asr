"""Chapter 4 figures from the stored experiment rows (no model is run here).

Usage: .venv/bin/python docs/submission/tools/build_figures.py
"""
import json
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT.parents[1] / 'results'
OUT = ROOT / 'figures'
CONDS = [f'ovl{o}_{n}' for o in (0, 15, 30) for n in ('clean', 'snr15', 'snr5')]
NOISE = {'clean': 'sạch', 'snr15': '15 dB', 'snr5': '5 dB'}
SYSTEMS = {  # fixed categorical order: slot 1 blue, 2 orange, 3 aqua
    'diarizen': ('DiariZen + DiCoW', '#257de0', 'rq-dicow-2026-11-23/{split}/rows.json'),
    'ecapa': ('ECAPA + PhoWhisper', '#f47230', 'baseline-2026-11-30/ecapa/{split}/rows.json'),
    'pyannote': ('Pyannote + PhoWhisper', '#00b894', 'baseline-2026-11-30/pyannote/{split}/rows.json'),
}
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.spines.top': False,
                     'axes.spines.right': False, 'axes.edgecolor': '#666666', 'axes.labelcolor': '#191919',
                     'xtick.color': '#666666', 'ytick.color': '#666666', 'axes.grid': True,
                     'grid.color': '#e6e6e6', 'grid.linewidth': 0.8, 'axes.axisbelow': True})


COMMA = FuncFormatter(lambda v, _: f'{v:g}'.replace('.', ','))


def rows(system, split):
    return json.loads((RESULTS / SYSTEMS[system][2].format(split=split)).read_text())


def mean(values):
    return sum(values) / len(values)


def by_condition(system, field):
    d = defaultdict(list)
    for split in ('pilot', 'dev'):
        for r in rows(system, split):
            d[r['condition']].append(r[field])
    return [mean(d[c]) for c in CONDS]


def cpwer_bars():
    fig, ax = plt.subplots(figsize=(8, 3.6))
    width = 0.26
    for i, (key, (label, color, _)) in enumerate(SYSTEMS.items()):
        values = by_condition(key, 'cpwer')
        xs = [c + (i - 1) * (width + 0.02) for c in range(len(CONDS))]
        ax.bar(xs, values, width, color=color, label=label, edgecolor='white', linewidth=1)
    ax.set_xticks(range(len(CONDS)), [NOISE[c.split('_')[1]] for c in CONDS])
    for k, o in enumerate(('0%', '15%', '30%')):
        ax.text(3 * k + 1, -0.17, f'chồng tiếng {o}', ha='center', transform=ax.get_xaxis_transform(), color='#191919')
    for x in (2.5, 5.5):
        ax.axvline(x, color='#cccccc', linewidth=0.8)
    ax.set_ylabel('cpWER (thấp hơn là tốt hơn)')
    ax.set_ylim(0, 1)
    ax.grid(axis='x', visible=False)
    ax.legend(frameon=False, ncol=3, loc='upper left', bbox_to_anchor=(0, 1.12))
    ax.yaxis.set_major_formatter(COMMA)
    fig.tight_layout()
    fig.savefig(OUT / '4-1-cpwer-dieu-kien.png', dpi=200)


def oracle_lines():
    fig, ax = plt.subplots(figsize=(6, 3.4))
    lines = {key: by_condition(key, 'oracle_cpwer') for key in ('diarizen', 'ecapa')}
    lines = {key: [mean(v[3 * k:3 * k + 3]) for k in range(3)] for key, v in lines.items()}
    for key, marker in (('diarizen', 'o'), ('ecapa', 's')):
        color = SYSTEMS[key][1]
        label = 'DiCoW (nhãn tham chiếu)' if key == 'diarizen' else 'PhoWhisper (cắt theo nhãn tham chiếu)'
        other = lines['ecapa' if key == 'diarizen' else 'diarizen']
        ax.plot([0, 15, 30], lines[key], color=color, linewidth=2, marker=marker, markersize=8,
                markeredgecolor='white', markeredgewidth=2, label=label)
        for x, y, o in zip([0, 15, 30], lines[key], other):
            ax.annotate(f'{y:.3f}'.replace('.', ','), (x, y), textcoords='offset points',
                        xytext=(0, 10 if y >= o else -17), ha='center', color='#191919', fontsize=9)
    ax.set_xticks([0, 15, 30], ['0%', '15%', '30%'])
    ax.set_xlabel('Tỷ lệ chồng tiếng')
    ax.set_ylabel('cpWER oracle')
    ax.set_ylim(0, 0.45)
    ax.legend(frameon=False, loc='upper left')
    ax.yaxis.set_major_formatter(COMMA)
    fig.tight_layout()
    fig.savefig(OUT / '4-2-oracle-chong-tieng.png', dpi=200)


def risk_curve():
    variants = {'baseline_random': ('Ngẫu nhiên', '#999999', '--'),
                'baseline_asr_only': ('Chỉ tín hiệu ASR', '#257de0', '-'),
                'no_diar': ('Không dùng tín hiệu người nói', '#f47230', '-'),
                'full': ('Đầy đủ', '#00b894', '-')}
    data = json.loads((RESULTS / 'rq-dicow-2026-11-23/pilot/rq3-default/rq3.json').read_text())
    fig, ax = plt.subplots(figsize=(6, 3.6))
    for key, (label, color, style) in variants.items():
        curves = [s['scores']['0.3']['variants'][key]['curve'] for s in data]
        xs = [p['requested_coverage'] for p in curves[0]]
        ys = [mean([c[i]['remaining_wer'] for c in curves]) for i in range(len(xs))]
        ax.plot(xs, ys, color=color, linestyle=style, linewidth=2, label=label)
    ax.axvline(0.2, color='#666666', linewidth=0.8, linestyle=':')
    ax.text(0.205, 0.02, 'ngân sách 20%', color='#666666', fontsize=9)
    ax.set_xlabel('Tỷ lệ thời lượng được soát')
    ax.set_ylabel('Tỷ lệ từ tham chiếu còn sai')
    ax.set_xlim(0, 1)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f'{v:.0%}'))
    ax.set_ylim(0, None)
    ax.legend(frameon=False)
    ax.yaxis.set_major_formatter(COMMA)
    fig.tight_layout()
    fig.savefig(OUT / '4-3-rui-ro-ty-le-soat.png', dpi=200)


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    cpwer_bars()
    oracle_lines()
    risk_curve()
    print('figures written to', OUT)
