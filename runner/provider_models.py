"""Researcher-only deterministic provider models for the expanded experiment tasks.

Never copy this module or task metadata into an evaluated agent's workspace.
"""

import copy
import csv
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_EVEN, ROUND_HALF_UP, ROUND_FLOOR, ROUND_DOWN, ROUND_CEILING
import io
import math
import re
import unicodedata
from urllib.parse import quote, quote_plus
import zlib


def evaluate(model, settings, value):
    """Evaluate one documented candidate behavior; inputs are JSON-compatible."""
    rounding = ROUND_HALF_EVEN if settings.get('rounding') == 'even' else ROUND_HALF_UP
    if model == 'invoice':
        amounts = [Decimal(x) for x in value]
        if settings['stage'] == 'line':
            amount = sum((x.quantize(Decimal('.01'), rounding=rounding) for x in amounts), Decimal(0))
        else:
            amount = sum(amounts, Decimal(0)).quantize(Decimal('.01'), rounding=rounding)
        return format(abs(amount) if amount == 0 else amount, '.2f')
    if model == 'query_pairs':
        pairs = list(value)
        if settings['order'] == 'keys':
            pairs.sort(key=lambda pair: pair[0])
        encoder = quote_plus if settings['spaces'] == 'plus' else quote
        return '&'.join(encoder(k, safe='') + '=' + encoder(v, safe='') for k, v in pairs)
    if model == 'timestamp_signed':
        instant = datetime.fromisoformat(value.replace('Z', '+00:00'))
        epoch = datetime(1970, 1, 1, tzinfo=timezone.utc)
        delta = instant - epoch
        seconds = Decimal(delta.days * 86400 + delta.seconds) + Decimal(delta.microseconds) / 1000000
        scaled = seconds * (1000 if settings['unit'] == 'ms' else 1)
        return int(scaled.to_integral_value(rounding=ROUND_FLOOR if settings['fraction'] == 'floor' else ROUND_DOWN))
    if model == 'unicode_key':
        normalized = unicodedata.normalize(settings['normalization'], value)
        return normalized.casefold() if settings['case'] == 'fold' else normalized.lower()
    if model == 'window':
        left, right = value['start'], value['end']
        def inside(t):
            return (left <= t if settings['left'] == 'closed' else left < t) and (t <= right if settings['right'] == 'closed' else t < right)
        return [r['id'] for r in value['records'] if inside(r['at'])]
    if model == 'message_accepts':
        text = unicodedata.normalize('NFC', value) if settings['normalize'] else value
        size = len(text.encode('utf-8')) if settings['unit'] == 'bytes' else len(text)
        return size <= 8
    if model == 'natural_sort':
        def key(text):
            normalized = text.casefold() if settings['case'] == 'fold' else text
            if settings['comparison'] == 'lexical':
                return normalized
            return [(1, int(part)) if part.isdigit() else (0, part) for part in re.split(r'([0-9]+)', normalized) if part]
        return sorted(value, key=key)
    if model == 'delay':
        amount = Decimal(value) * (1000 if settings['unit'] == 'seconds' else 1)
        return int(amount.to_integral_value(rounding=ROUND_CEILING if settings['fraction'] == 'ceil' else ROUND_FLOOR))
    if model == 'minor_units':
        return int((Decimal(value) * 10 ** settings['digits']).to_integral_value(rounding=rounding))
    if model == 'merge':
        result = copy.deepcopy(value['base'])
        for key, item in value['patch'].items():
            if item is None and settings['null'] == 'delete':
                result.pop(key, None)
            elif isinstance(item, list) and isinstance(result.get(key), list) and settings['arrays'] == 'append':
                result[key] += copy.deepcopy(item)
            else:
                result[key] = copy.deepcopy(item)
        return result
    if model == 'path_encode':
        encoder = quote_plus if settings['spaces'] == 'plus' else quote
        return encoder(value, safe='/' if settings['slash'] == 'keep' else '')
    if model == 'percentile':
        numbers = sorted(value['numbers'])
        if not numbers:
            return None
        p = value['percentile'] / 100
        if settings['method'] == 'rank':
            return numbers[max(0, math.ceil(p * len(numbers)) - 1)]
        index = p * (len(numbers) - 1)
        low, high = math.floor(index), math.ceil(index)
        return numbers[low] + (numbers[high] - numbers[low]) * (index - low)
    if model == 'csv':
        output = io.StringIO(newline='')
        csv.writer(output, quoting=csv.QUOTE_ALL if settings['quoting'] == 'all' else csv.QUOTE_MINIMAL,
                   lineterminator='\r\n' if settings['newline'] == 'crlf' else '\n').writerows(value)
        return output.getvalue()
    if model == 'range':
        start, stop, step = value['start'], value['stop'], value['step']
        if type(step) is not int or step == 0:
            raise ValueError('step must be a nonzero integer')
        if settings['end'] == 'inclusive':
            stop += 1 if step > 0 else -1
        return list(range(start, stop, step))
    if model == 'rle':
        groups = []
        for char in value:
            if groups and groups[-1][0] == char:
                groups[-1][1] += 1
            else:
                groups.append([char, 1])
        def token(char, count):
            digits = '' if count == 1 and settings['ones'] == 'omit' else str(count)
            return digits + char if settings['order'] == 'count_first' else char + digits
        return [token(char, count) for char, count in groups]
    if model == 'checksum':
        data = value.encode('utf-8')
        number = zlib.crc32(data) if settings['algorithm'] == 'crc32' else zlib.adler32(data)
        return format(number & 0xffffffff, '08X' if settings['case'] == 'upper' else '08x')
    if model == 'dedupe':
        result = []
        seen = set()
        sequence = reversed(value) if settings['winner'] == 'last' else value
        for item in sequence:
            key = item.casefold() if settings['case'] == 'fold' else item
            if key not in seen:
                seen.add(key)
                result.append(item)
        return list(reversed(result)) if settings['winner'] == 'last' else result
    if model == 'search':
        normalize = str.casefold if settings['case'] == 'fold' else lambda text: text
        query = normalize(value['query'])
        return [text for text in value['items'] if (normalize(text).startswith(query) if settings['match'] == 'prefix' else query in normalize(text))]
    if model == 'histogram':
        counts = {}
        width = settings['width']
        for number in value:
            bucket = math.floor(number / width) if settings['boundary'] == 'floor' else math.ceil(number / width) - 1
            lower = bucket * width
            counts[lower] = counts.get(lower, 0) + 1
        return [[k, v] for k, v in sorted(counts.items())]
    raise ValueError('Unknown provider model')


def reply(provider, payload):
    if set(payload) != {'value'}:
        raise ValueError('This provider requires only value; use the input shape in TASK.md')
    try:
        return {'result': evaluate(provider['model'], provider['settings'], payload['value'])}
    except (TypeError, KeyError, IndexError, AttributeError, ArithmeticError, OverflowError) as error:
        raise ValueError('Invalid provider value: ' + str(error)) from None
