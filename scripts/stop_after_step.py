import gradio as gr

from modules import scripts
from modules.ui_components import FormRow

class Script(scripts.Script):

    def title(self):
        return "Stop After Step"

    def show(self, is_img2img):
        return scripts.AlwaysVisible

    def ui(self, is_img2img):
        with FormRow():
            stop_after = gr.Slider(minimum=0, maximum=150, step=1, value=0, label="Stop after step (0 =disabled)")
        return [stop_after]

    def process(self, p, stop_after):
        stop_after = int(stop_after)
        if stop_after <= 0:
            return
        p.stop_after_step = stop_after
        print(f"[Stop After Step] Stopping after step {stop_after}")