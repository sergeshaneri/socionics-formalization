#!/usr/bin/env python3
"""Verify socionics ITO subgroup actions from source_tables.md.

Run: python verify_orbits.py
No third-party Python libraries are required.

Convention: each ITO row lists the images of functional positions
in column order 1,5,6,2,8,4,3,7. Permutation composition is
(a*b)(x)=a(b(x)). The initial type is ИЛЭ.
"""
from pathlib import Path
from itertools import product
import json

SOURCE = Path(__file__).resolve().parent / 'source_tables.md'
s = SOURCE.read_text(encoding='utf-8')
split = s.split('\n| ТИМ |')
model_text = '| ТИМ |' + split[1]
trait_text = '| ТИМ |' + split[2]
ito_text = s[s.index('| ИТО |'):]


def entries(text, ncols):
    result = {}
    for line in text.splitlines():
        if not line.startswith('|'):
            continue
        cells = [c.strip().replace('\\*', '*').replace('**', '')
                 for c in line.split('|')[1:-1]]
        if len(cells) != ncols or cells[0] in ('', 'ТИМ', 'ИТО') or cells[0].startswith(':'):
            continue
        result[cells[0]] = cells[1:]
    return result

models = entries(model_text, 9)
traits = entries(trait_text, 17)
ito_rows = entries(ito_text, 9)
assert len(models) == len(traits) == len(ito_rows) == 16

POSITION_ORDER = [1, 5, 6, 2, 8, 4, 3, 7]
perms = {name: tuple(dict(zip(POSITION_ORDER, map(int, values)))[i]
                     for i in range(1, 9))
         for name, values in ito_rows.items()}
identity = tuple(range(1, 9))
assert perms['Тождество'] == identity
assert len(set(perms.values())) == 16


def mul(a, b):
    """Permutation a composed after b."""
    return tuple(a[b[i]-1] for i in range(8))

all_perms = set(perms.values())
assert all(mul(a, b) in all_perms for a, b in product(all_perms, repeat=2))

name_by_perm = {p: name for name, p in perms.items()}
relation_by_type = {}
for tim, aspects in models.items():
    pos = {aspect: i for i, aspect in enumerate(aspects, 1)}
    p = tuple(pos[models['ИЛЭ'][i-1]] for i in range(1,9))
    relation_by_type[tim] = name_by_perm[p]
assert len(relation_by_type) == 16

TRAIT_COLUMNS = [
    'Существование','Экстраверсия','Беспечность','Интуиция','Демократизм',
    'Позитивизм','Уступчивость','Логика','Весёлые','Конструктивизм',
    'Правые','Квестимность','Рассудительность','Тактика',
    'Иррациональность','Статика',
]

def group_for_positive_pole(trait):
    pos = TRAIT_COLUMNS.index(trait)
    return {relation_by_type[t] for t in models if traits[t][pos] == '1'}


def orbits(group, pts):
    remaining = set(pts)
    ans = []
    while remaining:
        a = min(remaining)
        orbit = {perms[name][a-1] for name in group}
        ans.append(sorted(orbit))
        remaining -= orbit
    return ans


def kernels(group, pts):
    return sorted(name for name in group
                  if all(perms[name][p-1] == p for p in pts))

K = sorted(name for name in perms if perms[name][0] == 1)
assert K == ['Родственные', 'Тождество']
# Witness that K is not normal: activation conjugates kinship to business.
assert mul(mul(perms['Активация'], perms['Родственные']), perms['Активация']) == perms['Деловые']
result = {'G_order': 16, 'K_Stab1': K, 'types_and_relations': relation_by_type, 'subgroups': {}}
for key, trait, target_orbits in [
    ('H_D', 'Демократизм', [[1, 2, 3, 4, 5, 6, 7, 8]]),
    ('H_I', 'Иррациональность', [[1, 3, 5, 7], [2, 4, 6, 8]])]:
    group = group_for_positive_pole(trait)
    gp = {perms[g] for g in group}
    assert len(group) == 8
    assert all(mul(a, b) in gp for a, b in product(gp, repeat=2))
    assert all(mul(a, b) == mul(b, a) for a, b in product(gp, repeat=2))
    assert all(mul(a, a) == identity for a in gp)
    actual_orbits = orbits(group, range(1, 9))
    assert actual_orbits == target_orbits, (key, actual_orbits)
    types_positive = sorted(t for t in models if relation_by_type[t] in group)
    assert len(types_positive) == 8
    stab1 = sorted(set(group).intersection(K))
    assert len(actual_orbits[0]) == len(group) // len(stab1)
    result['subgroups'][key] = {
        'name': trait, 'elements': sorted(group),
        'positive_types': types_positive, 'type_orbit_sizes': [8, 8],
        'function_orbits': actual_orbits, 'Stab1': stab1,
        'kernels_on_orbits': [kernels(group, orbit) for orbit in actual_orbits]
    }

assert result['subgroups']['H_D']['Stab1'] == ['Тождество']
assert result['subgroups']['H_I']['Stab1'] == ['Родственные', 'Тождество']
assert result['subgroups']['H_I']['kernels_on_orbits'] == [
    ['Родственные', 'Тождество'], ['Деловые', 'Тождество']]

outfile = Path(__file__).resolve().parent / 'verification_result.json'
outfile.write_text(json.dumps(result, indent=2, ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(result, indent=2, ensure_ascii=False))
print('\nAll assertions passed.')
