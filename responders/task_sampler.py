from dataclasses import dataclass
from psyflow.sim.contracts import Action


@dataclass
class TaskSamplerResponder:
    repeat_probability: float = .25
    rt_s: float = .04

    def start_session(self, session, rng):
        self.rng = rng

    def act(self, obs):
        keys = list(obs.valid_keys or [])
        if not keys:
            return Action(key=None,rt_s=None)
        factors = dict(obs.task_factors or {})
        history = factors.get('history_before',[])
        if obs.phase != 'choice':
            return Action(key=keys[0],rt_s=self.rt_s)
        repeated = [key for key in keys if key in history]
        novel = [key for key in keys if key not in history]
        pool = repeated if repeated and self.rng.random() < self.repeat_probability else novel or keys
        index = min(len(pool)-1,int(self.rng.random()*len(pool)))
        return Action(key=pool[index],rt_s=self.rt_s)

    def on_feedback(self, feedback):
        pass

    def end_session(self):
        pass
