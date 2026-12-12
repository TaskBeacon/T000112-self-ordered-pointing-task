from contextlib import nullcontext
from functools import partial
from pathlib import Path
import json
import pandas as pd
from psychopy import core
from psyflow import (BlockUnit, StimBank, StimUnit, SubInfo, TaskSettings,
    context_from_config, initialize_exp, initialize_triggers, load_config,
    parse_task_run_options, runtime_context)
from src import run_trial, build_pages, SetMemory, summarize
from src.utils import validate_protocol

MODES = ('human','qa','sim')
DEFAULT_CONFIG_BY_MODE = {'human':'config/config.yaml','qa':'config/config_qa.yaml',
                          'sim':'config/config_scripted_sim.yaml'}


def run(options):
    task_root = Path(__file__).resolve().parent
    cfg = load_config(str(options.config_path))
    validate_protocol(cfg['raw'], options.mode)
    ctx = context_from_config(task_dir=task_root,config=cfg,mode=options.mode) if options.mode in ('qa','sim') else None
    with runtime_context(ctx) if ctx else nullcontext():
        subject = {'subject_id':'qa112' if options.mode=='qa' else 'sim112'} if ctx else SubInfo(cfg['subform_config']).collect()
        settings = TaskSettings.from_dict(cfg['task_config'])
        settings.add_subinfo(subject)
        metadata = dict(subject_id=str(subject['subject_id']), run_mode=options.mode,
                        synthetic_fixture=options.mode != 'human')
        settings.run_mode = options.mode
        settings.synthetic_fixture = metadata['synthetic_fixture']
        if ctx:
            output = ctx.output_dir
            output.mkdir(parents=True,exist_ok=True)
            settings.save_path = str(output)
            settings.res_file = str(output/('qa_trace.csv' if options.mode=='qa' else 'sim_trace.csv'))
            settings.log_file = str(output/'psychopy.log')
            settings.json_file = str(output/'settings.json')
        settings.triggers = cfg['trigger_config']
        trigger_runtime = initialize_triggers(mock=True) if ctx else initialize_triggers(cfg)
        win,kb = initialize_exp(settings)
        stim_bank = StimBank(win,cfg['stim_config']).preload_all()
        settings.save_to_json()
        trigger_runtime.send(settings.triggers.get('experiment_start'))
        trigger_runtime.send(settings.triggers.get('instruction_onset'))
        StimUnit('instruction',win,kb,runtime=trigger_runtime).add_stim(stim_bank.get('instruction')).wait_and_continue(keys=[settings.continue_key])
        rows = []
        set_index = 0
        for set_size in settings.set_sizes:
            for repetition in range(1,int(settings.repetitions)+1):
                block_id = f'set_{set_index+1:02}'
                StimUnit('set_start',win,kb,runtime=trigger_runtime).add_stim(stim_bank.get_and_format('set_start',set_number=set_index+1,total_sets=settings.total_blocks,set_size=set_size)).wait_and_continue(keys=[settings.continue_key])
                memory = SetMemory()
                block = BlockUnit(block_id=block_id,block_idx=set_index,settings=settings,
                                  window=win,keyboard=kb,seed=int(settings.overall_seed)+set_index,n_trials=set_size)
                block.generate_conditions(func=build_pages,condition_labels=[f'size_{set_size}'],
                    set_size=set_size,set_index=set_index,repetition=repetition)
                trigger_runtime.send(settings.triggers.get('block_start'))
                block.run_trial(partial(run_trial,stim_bank=stim_bank,trigger_runtime=trigger_runtime,
                                        memory=memory,block_id=block_id,block_idx=set_index))
                block.to_dict(rows)
                trigger_runtime.send(settings.triggers.get('block_end'))
                set_index += 1
        for row in rows:
            row.update(metadata)
        path = Path(settings.res_file)
        path.parent.mkdir(parents=True,exist_ok=True)
        pd.DataFrame(rows).to_csv(path,index=False)
        path.with_name(path.stem+'_summary.json').write_text(json.dumps({**metadata, **summarize(rows)},ensure_ascii=False,indent=2),encoding='utf-8')
        StimUnit('good_bye',win,kb,runtime=trigger_runtime).add_stim(stim_bank.get('good_bye')).wait_and_continue(keys=[settings.continue_key])
        trigger_runtime.send(settings.triggers.get('experiment_end'))
        trigger_runtime.close()
        win.close()
        core.quit()


def main():
    run(parse_task_run_options(task_root=Path(__file__).resolve().parent,
        description='Self-Ordered Pointing Task',default_config_by_mode=DEFAULT_CONFIG_BY_MODE,modes=MODES))


if __name__ == '__main__':
    main()
