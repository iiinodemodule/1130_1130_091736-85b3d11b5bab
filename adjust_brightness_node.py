from .BrightnessAdj import adjust_brightness


class AdjustBrightnessNode:
    CATEGORY = "影像/調整"
    DESCRIPTION = "依倍率調整輸入影像的亮度，輸出相同尺寸的影像。"
    FUNCTION = "execute"
    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("adjusted_image",)

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "strength": ("FLOAT", {"default": 1.0, "min": 0.0, "max": 10.0, "step": 0.1}),
            }
        }

    def execute(self, image, strength):
        return adjust_brightness(image, strength)
