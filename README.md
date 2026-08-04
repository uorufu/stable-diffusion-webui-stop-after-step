# stable-diffusion-webui-stop-after-step
Adds a slider to stop generation after x steps

Requires fork/change to sd_samplers_common.py
See: https://github.com/lllyasviel/stable-diffusion-webui-forge/commit/42ce2331371849734f3612d3452d156139f88fa2


Change 
```
        if self.stop_at is not None and step > self.stop_at:
```
To
```
        if self.stop_at is not None and step >= self.stop_at:
```
And add these two lines in def initialize(...

```
    def initialize(self, p) -> dict:
        self.p = p
        stop = getattr(p, "stop_after_step", None)                  #Added line
        self.stop_at = int(stop) if stop is not None else None      #Added line
        self.model_wrap_cfg.p = p
```
