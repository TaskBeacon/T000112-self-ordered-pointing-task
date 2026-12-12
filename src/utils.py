"""SOPT-specific reproducible page planning and within-series memory scoring."""
from dataclasses import dataclass, field


def validate_protocol(raw, mode):
    """Reject a shortened synthetic configuration before collecting participant data."""
    task = raw['task']
    profile = 'qa' if 'qa' in raw else 'sim' if 'sim' in raw else 'human'
    repeats = 3 if mode == 'human' else 1
    if (profile != mode or ('sim' in raw and 'qa' in raw)
            or task['set_sizes'] != [6, 8, 10, 12]
            or task['conditions'] != [f'size_{n}' for n in task['set_sizes']]
            or task['repetitions'] != repeats or task['total_blocks'] != 4 * repeats
            or task['total_trials'] != 36 * repeats):
        raise ValueError(f'Invalid SOPT protocol for {mode}')


@dataclass(frozen=True)
class PagePlan:
    condition_id: str
    set_size: int
    set_index: int
    repetition: int
    choice_index: int
    item_order: tuple[str, ...]
    layout_seed: int

    def __str__(self):
        return self.condition_id

    def to_dict(self):
        return dict(condition_id=self.condition_id,set_size=self.set_size,set_index=self.set_index,
                    repetition=self.repetition,choice_index=self.choice_index,
                    item_order=list(self.item_order),layout_seed=self.layout_seed)


def build_pages(n_trials, condition_labels, *, seed, set_size, set_index, repetition):
    """BlockUnit custom generator: N linked, preplanned shuffled item arrays."""
    if n_trials != set_size or set_size not in (6, 8, 10, 12):
        raise ValueError('Each series must contain exactly set_size choice pages')
    state = int(seed) & 0xffffffff
    pages, previous = [], None
    for choice_index in range(1, set_size + 1):
        while True:
            order = [f'item_{i:02}' for i in range(1, set_size + 1)]
            for i in range(set_size - 1, 0, -1):
                state = (1664525 * state + 1013904223) & 0xffffffff
                j = int((state / 4294967296) * (i + 1))
                order[i], order[j] = order[j], order[i]
            if order != previous:
                break
        previous = order[:]
        pages.append(PagePlan(condition_id=f'size_{set_size}',set_size=set_size,
                          set_index=set_index,repetition=repetition,choice_index=choice_index,
                          item_order=tuple(order),layout_seed=int(seed)))
    return pages


def grid_positions(n, columns, dx, dy):
    rows = (n + columns - 1) // columns
    positions = []
    for row in range(rows):
        count = min(columns, n - row * columns)
        for col in range(count):
            positions.append([(col - (count - 1) / 2) * dx, ((rows - 1) / 2 - row) * dy])
    return positions


@dataclass
class SetMemory:
    """Task memory only; runtime retains response, event, and identity ownership."""
    history: list[str] = field(default_factory=list)
    first_error_position: int | None = None

    def record(self, chosen_item, choice_index):
        before = self.history[:]
        repeat = chosen_item is not None and chosen_item in before
        immediate = chosen_item is not None and bool(before) and chosen_item == before[-1]
        if repeat and self.first_error_position is None:
            self.first_error_position = choice_index
        if chosen_item is not None:
            self.history.append(chosen_item)
        return dict(chosen_item=chosen_item,history_before=before,
                    repeat_error=repeat,immediate_repeat=immediate,
                    unique_count=len(set(self.history)),first_error_position=self.first_error_position,
                    correct=chosen_item is not None and not repeat,
                    outcome='timeout' if chosen_item is None else 'repeat' if repeat else 'novel')


def summarize(rows):
    result = []
    for set_index in sorted({r['set_index'] for r in rows}):
        subset = [r for r in rows if r['set_index'] == set_index]
        errors = [r['choice_index'] for r in subset if r['repeat_error']]
        result.append(dict(set_index=set_index,set_size=subset[0]['set_size'],
                           repetition=subset[0]['repetition'],choices=len(subset),
                           repeat_errors=len(errors),first_error_position=errors[0] if errors else None,
                           unique_count=len({r['chosen_item'] for r in subset if r['chosen_item'] is not None}),
                           omissions=sum(r['outcome']=='timeout' for r in subset),
                           chosen_sequence=[r['chosen_item'] for r in subset],
                           chosen_slots=[r['chosen_slot'] for r in subset]))
    return {'sets':result,'total_repeat_errors':sum(r['repeat_error'] for r in rows),
            'total_omissions':sum(r['outcome']=='timeout' for r in rows),
            'interpretation':'Research adaptation; no norms or diagnostic thresholds.'}
