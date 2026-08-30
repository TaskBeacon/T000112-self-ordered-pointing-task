"""Render actual PsychoPy stimuli for visual QA, outside the experiment trial layer."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parents[1]))
from psyflow import StimBank, TaskSettings, initialize_exp, load_config
from src.utils import grid_positions
from psychopy import core

cfg=load_config('config/config.yaml')
settings=TaskSettings.from_dict(cfg['task_config'])
win,kb=initialize_exp(settings)
bank=StimBank(win,cfg['stim_config']).preload_all()
out=Path('outputs/qa');out.mkdir(parents=True,exist_ok=True)
for label in ['instruction','grid12']:
    if label=='instruction':bank.get('instruction').draw()
    else:
        for i,pos in enumerate(grid_positions(12,4,220,190),1):
            bank.rebuild(f'item_{i:02}',pos=pos).draw()
    win.flip()
    win.getMovieFrame(buffer='front')
    win.saveMovieFrames(str(out/f'{label}.png'))
win.close()
core.quit()
