"""Reconcile fictional milestone payment schedules with actual payment records in integer minor currency units."""
import argparse
import json
import re
import hashlib
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from collections import Counter, defaultdict
import random


def schema(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError('unexpected fields')


def integer(value, low=0, high=10**12):
    if type(value) is not int or not low <= value <= high:
        raise ValueError('integer out of range')
    return value


def items(value, limit=10000):
    if not isinstance(value, list) or len(value) > limit:
        raise ValueError('expected bounded list')
    return value


def label(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}', value):
        raise ValueError('invalid label')
    return value


def day(value):
    if not isinstance(value,str) or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}',value):
        raise ValueError('invalid ISO date')
    return date.fromisoformat(value)

def run(p):
    schema(p,['currency','milestones','payments'])
    currency=p['currency']
    if not isinstance(currency,str) or not re.fullmatch(r'[A-Z]{3}',currency): raise ValueError('invalid currency')
    planned={}; actual=Counter(); ids=set(); unallocated=0
    for row in items(p['milestones']):
        schema(row,['id','amount_minor']); k=label(row['id'])
        if k in planned: raise ValueError('duplicate milestone')
        planned[k]=integer(row['amount_minor'])
    for row in items(p['payments']):
        schema(row,['id','milestone','amount_minor']); k=label(row['id']); m=label(row['milestone']); amount=integer(row['amount_minor'])
        if k in ids: raise ValueError('duplicate payment')
        ids.add(k)
        if m in planned: actual[m]+=amount
        else: unallocated+=amount
    return {'currency':currency,'planned_minor':sum(planned.values()),'allocated_minor':sum(actual.values()),'unallocated_minor':unallocated,'balances_minor':{k:v-actual[k] for k,v in sorted(planned.items())}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError('regular file required')
        with args.input.open('rb') as handle:
            data = handle.read(2_000_001)
        if len(data) > 2_000_000:
            raise ValueError('input too large')
        print(json.dumps(run(json.loads(data)), indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as exc:
        parser.exit(2, f'Invalid input: {type(exc).__name__}\n')


if __name__ == '__main__':
    main()
