# stable-diffusion-webui-stop-after-step
Adds a slider to stop generation after x steps

Requires change to modules\sd_samplers_common.py

Fork the repository you use and change the following:

Change:
```
        if self.stop_at is not None and step > self.stop_at:
```
To:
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
Should work for automatic1111, Forge, Forge, Forge classic and Forge Classic Neo
