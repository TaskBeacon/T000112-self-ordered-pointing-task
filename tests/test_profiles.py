from pathlib import Path
import pytest
import yaml
from test_protocol import module

CONFIG = Path(__file__).parents[1] / 'config'


@pytest.mark.parametrize('name,mode,count', [
    ('config', 'human', 108), ('config_qa', 'qa', 36),
    ('config_sampler_sim', 'sim', 36), ('config_scripted_sim', 'sim', 36),
])
def test_profile(name, mode, count):
    raw = yaml.safe_load((CONFIG / f'{name}.yaml').read_text(encoding='utf8'))
    base = yaml.safe_load((CONFIG / 'config.yaml').read_text(encoding='utf8'))
    module.validate_protocol(raw, mode)
    for wrong in {'human', 'qa', 'sim'} - {mode}:
        with pytest.raises(ValueError):
            module.validate_protocol(raw, wrong)
    for key in ('timing', 'triggers', 'stimuli'):
        assert raw[key] == base[key]
    task = raw['task']
    assert task['total_trials'] == count
    rows = []
    index = 0
    for n in task['set_sizes']:
        for rep in range(1, task['repetitions'] + 1):
            memory = module.SetMemory()
            for page in module.build_pages(n, [], seed=task['overall_seed'] + index,
                                           set_size=n, set_index=index, repetition=rep):
                rows.append({**page.to_dict(), **memory.record('item_01', page.choice_index),
                             'chosen_slot': page.item_order.index('item_01')})
            index += 1
    summary = module.summarize(rows)
    assert len(rows) == count
    assert summary['total_repeat_errors'] == count - index
    assert all(s['first_error_position'] == 2 for s in summary['sets'])
    task['total_trials'] -= 1
    with pytest.raises(ValueError):
        module.validate_protocol(raw, mode)


def test_omission_retains_last_valid_choice():
    memory = module.SetMemory()
    memory.record('A', 1)
    memory.record(None, 2)
    result = memory.record('A', 3)
    assert result['immediate_repeat'] and result['first_error_position'] == 3
    assert result['history_before'] == ['A']
