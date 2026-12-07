# Legacy InpaintCrop / InpaintStitch nodes from ComfyUI-Inpaint-CropAndStitch 2.1.7
# (https://github.com/lquesada/ComfyUI-Inpaint-CropAndStitch, GPL-3.0).
# Only the old nodes are registered here, so this pack can sit next to 3.x
# without overriding its InpaintCropImproved / InpaintStitchImproved.
from .inpaint_cropandstitch_old import InpaintCrop, InpaintStitch, InpaintExtendOutpaint, InpaintResize

NODE_CLASS_MAPPINGS = {
    "InpaintCrop": InpaintCrop,
    "InpaintStitch": InpaintStitch,
    "InpaintExtendOutpaint": InpaintExtendOutpaint,
    "InpaintResize": InpaintResize,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "InpaintCrop": "(OLD 2.1.7) Inpaint Crop",
    "InpaintStitch": "(OLD 2.1.7) Inpaint Stitch",
    "InpaintExtendOutpaint": "(OLD 2.1.7) Extend Image for Outpainting",
    "InpaintResize": "(OLD 2.1.7) Resize Image Before Inpainting",
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
