from .adjust_brightness_node import AdjustBrightnessNode

NODE_ID = "iii.image.brightness_adjust"
NODE_CLASS_MAPPINGS = {NODE_ID: AdjustBrightnessNode}
NODE_DISPLAY_NAME_MAPPINGS = {NODE_ID: "影像亮度調整"}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
