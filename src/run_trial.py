"""One shuffled choice page followed by its neutral page-turn blank."""
from psyflow import StimUnit, next_trial_id, set_trial_context
from .utils import grid_positions


def run_trial(win, kb, settings, condition, stim_bank, trigger_runtime, memory,
              block_id=None, block_idx=None):
    trial_id = next_trial_id()
    plan = condition.to_dict()
    positions = grid_positions(plan['set_size'],int(settings.grid_columns),
                               float(settings.grid_dx),float(settings.grid_dy))
    targets = {item: stim_bank.rebuild(item,pos=position)
               for item,position in zip(plan['item_order'],positions)}
    choice = StimUnit('choice',win,kb,runtime=trigger_runtime).add_stim(*targets.values())
    set_trial_context(choice,trial_id=trial_id,phase='choice',
                      deadline_s=float(settings.response_deadline),valid_keys=list(targets),
                      block_id=block_id,condition_id=plan['condition_id'],
                      task_factors={**plan,'stage':'choice','history_before':memory.history[:]},
                      stim_id='shuffled_abstract_array')
    choice.capture_pointer_sequence(targets=targets,max_selections=1,
                                    duration=float(settings.response_deadline),
                                    onset_trigger=settings.triggers.get('choice_onset'),
                                    selection_trigger=settings.triggers.get('item_select'),
                                    complete_trigger=settings.triggers.get('choice_complete'),
                                    timeout_trigger=settings.triggers.get('choice_timeout'))
    responses = choice.get_state('responses',[])
    chosen = responses[0] if responses else None
    data = dict(trial_id=trial_id,block_id=block_id,block_idx=block_idx,
                condition=plan['condition_id'],**plan,**memory.record(chosen,plan['choice_index']),
                chosen_slot=plan['item_order'].index(chosen) if chosen else None,
                choice_rt=choice.get_state('rt',None))
    choice.to_dict(data)
    gap = StimUnit('page_gap',win,kb,runtime=trigger_runtime).add_stim(stim_bank.get('blank'))
    set_trial_context(gap,trial_id=trial_id,phase='page_gap',deadline_s=float(settings.page_gap),
                      valid_keys=[],block_id=block_id,condition_id=plan['condition_id'],
                      task_factors={'stage':'page_gap'},stim_id='blank')
    gap.show(duration=float(settings.page_gap),onset_trigger=settings.triggers.get('page_gap'))
    gap.to_dict(data)
    return data
