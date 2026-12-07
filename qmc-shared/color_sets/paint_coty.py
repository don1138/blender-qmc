# PAINT COLORS OF THE YEAR

import bpy

from .globals import g
from .color_functions import set_base_color

class PaintCOTY_benjamin_moore_webster_green(bpy.types.Operator):
    """Benjamin Moore – Webster Green"""
    bl_label = "Benjamin Moore – Webster Green"
    bl_idname = 'color.paint_coty_benjamin_moore_webster_green'
    def execute(self, context):
        set_base_color(0x64806C, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_c2_pueblo(bpy.types.Operator):
    """C2 – Pueblo"""
    bl_label = "C2 – Pueblo"
    bl_idname = 'color.paint_coty_c2_pueblo'
    def execute(self, context):
        set_base_color(0x8D6C6D, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_california_paints_quiet_peace(bpy.types.Operator):
    """California Paints – Quiet Peace"""
    bl_label = "California Paints – Quiet Peace"
    bl_idname = 'color.paint_coty_california_paints_quiet_peace'
    def execute(self, context):
        set_base_color(0x3C4B62, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_clark_kensington_vantage_point(bpy.types.Operator):
    """Clark+Kensington – Vantage Point"""
    bl_label = "Clark+Kensington – Vantage Point"
    bl_idname = 'color.paint_coty_clark_kensington_vantage_point'
    def execute(self, context):
        set_base_color(0x9AAFCA, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_dunn_edwards_french_press_coffee(bpy.types.Operator):
    """Dunn-Edwards – French Press Coffee"""
    bl_label = "Dunn-Edwards – French Press Coffee"
    bl_idname = 'color.paint_coty_dunn_edwards_french_press_coffee'
    def execute(self, context):
        set_base_color(0x4C4346, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_dutch_boy_deep_rooted(bpy.types.Operator):
    """Dutch Boy – Deep Rooted"""
    bl_label = "Dutch Boy – Deep Rooted"
    bl_idname = 'color.paint_coty_dutch_boy_deep_rooted'
    def execute(self, context):
        set_base_color(0xA6613C, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_glidden_artifact(bpy.types.Operator):
    """Glidden – Artifact"""
    bl_label = "Glidden – Artifact"
    bl_idname = 'color.paint_coty_glidden_artifact'
    def execute(self, context):
        set_base_color(0x69808B, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_graham_brown_rose_earth(bpy.types.Operator):
    """Graham & Brown – Rose Earth"""
    bl_label = "Graham & Brown – Rose Earth"
    bl_idname = 'color.paint_coty_graham_brown_rose_earth'
    def execute(self, context):
        set_base_color(0xAD8A73, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_little_greene_marle(bpy.types.Operator):
    """Little Greene – Marle"""
    bl_label = "Little Greene – Marle"
    bl_idname = 'color.paint_coty_little_greene_marle'
    def execute(self, context):
        set_base_color(0x938168, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_sherwin_williams_celery(bpy.types.Operator):
    """Sherwin-Williams – Celery"""
    bl_label = "Sherwin-Williams – Celery"
    bl_idname = 'color.paint_coty_sherwin_williams_celery'
    def execute(self, context):
        set_base_color(0xE0DDBD, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_valspar_cottage_door(bpy.types.Operator):
    """Valspar – Cottage Door"""
    bl_label = "Valspar – Cottage Door"
    bl_idname = 'color.paint_coty_valspar_cottage_door'
    def execute(self, context):
        set_base_color(0x7A8F97, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_behr_2027_grounded(bpy.types.Operator):
    """Behr 2027 – Grounded"""
    bl_label = "Behr 2027 – Grounded"
    bl_idname = 'color.paint_coty_behr_2027_grounded'
    paint_code = "T27-01"
    def execute(self, context):
        set_base_color(0x565344, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_behr_2026_hidden_gem(bpy.types.Operator):
    """Behr 2026 – Hidden Gem"""
    bl_label = "Behr 2026 – Hidden Gem"
    bl_idname = 'color.paint_coty_behr_2026_hidden_gem'
    paint_code = "N430-6A"
    def execute(self, context):
        set_base_color(0x596D69, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_behr_2025_rumors(bpy.types.Operator):
    """Behr 2025 – Rumors"""
    bl_label = "Behr 2025 – Rumors"
    bl_idname = 'color.paint_coty_behr_2025_rumors'
    paint_code = "MQ1-15"
    def execute(self, context):
        set_base_color(0x744245, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_behr_2024_cracked_pepper(bpy.types.Operator):
    """Behr 2024 – Cracked Pepper"""
    bl_label = "Behr 2024 – Cracked Pepper"
    bl_idname = 'color.paint_coty_behr_2024_cracked_pepper'
    paint_code = "PPU18-01"
    def execute(self, context):
        set_base_color(0x4F5152, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_behr_2023_blank_canvas(bpy.types.Operator):
    """Behr 2023 – Blank Canvas"""
    bl_label = "Behr 2023 – Blank Canvas"
    bl_idname = 'color.paint_coty_behr_2023_blank_canvas'
    paint_code = "DC-003"
    def execute(self, context):
        set_base_color(0xF1EDE1, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_behr_2022_breezeway(bpy.types.Operator):
    """Behr 2022 – Breezeway"""
    bl_label = "Behr 2022 – Breezeway"
    bl_idname = 'color.paint_coty_behr_2022_breezeway'
    paint_code = "MQ3-21"
    def execute(self, context):
        set_base_color(0xCCD8CF, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_behr_2021_canyon_dusk(bpy.types.Operator):
    """Behr 2021 – Canyon Dusk"""
    bl_label = "Behr 2021 – Canyon Dusk"
    bl_idname = 'color.paint_coty_behr_2021_canyon_dusk'
    paint_code = "S210-4"
    def execute(self, context):
        set_base_color(0xC39C83, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_behr_2020_back_to_nature(bpy.types.Operator):
    """Behr 2020 – Back to Nature"""
    bl_label = "Behr 2020 – Back to Nature"
    bl_idname = 'color.paint_coty_behr_2020_back_to_nature'
    paint_code = "S340-4"
    def execute(self, context):
        set_base_color(0xBDB98F, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_behr_2019_blueprint(bpy.types.Operator):
    """Behr 2019 – Blueprint"""
    bl_label = "Behr 2019 – Blueprint"
    bl_idname = 'color.paint_coty_behr_2019_blueprint'
    paint_code = "S470-5"
    def execute(self, context):
        set_base_color(0x60818E, self.bl_label)
        return {'FINISHED'}

class PaintCOTY_behr_2018_in_the_moment(bpy.types.Operator):
    """Behr 2018 – In the Moment"""
    bl_label = "Behr 2018 – In the Moment"
    bl_idname = 'color.paint_coty_behr_2018_in_the_moment'
    paint_code = "T18-15"
    def execute(self, context):
        set_base_color(0x859893, self.bl_label)
        return {'FINISHED'}

class PaintCOTYPanel(bpy.types.Panel):
    bl_idname = "PAINT_COTY_PT_Panel"
    bl_label = "  Paint Colors of the Year"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Quick Tools"
    bl_parent_id = 'QMC_PT_Panel'
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        pass

class PaintCOTY2027Panel(bpy.types.Panel):
    bl_idname = "PAINT_COTY_2027_PT_Panel"
    bl_label = "    2027"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Quick Tools"
    bl_parent_id = 'PAINT_COTY_PT_Panel'
    bl_options = {'DEFAULT_CLOSED'}
    finder_subcollection = True

    def draw(self, context):
        srow = self.layout.row()
        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.label(text="", icon_value=g.c_icons["paint_coty_benjamin_moore_webster_green"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_c2_pueblo"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_california_paints_quiet_peace"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_clark_kensington_vantage_point"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_dunn_edwards_french_press_coffee"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_dutch_boy_deep_rooted"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_glidden_artifact"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_graham_brown_rose_earth"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_little_greene_marle"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_sherwin_williams_celery"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_valspar_cottage_door"].icon_id)

        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.scale_x = 3.0
        scol.operator("color.paint_coty_benjamin_moore_webster_green", text="Benjamin Moore – Webster Green")
        scol.operator("color.paint_coty_c2_pueblo", text="C2 – Pueblo")
        scol.operator("color.paint_coty_california_paints_quiet_peace", text="California Paints – Quiet Peace")
        scol.operator("color.paint_coty_clark_kensington_vantage_point", text="Clark+Kensington – Vantage Point")
        scol.operator("color.paint_coty_dunn_edwards_french_press_coffee", text="Dunn-Edwards – French Press Coffee")
        scol.operator("color.paint_coty_dutch_boy_deep_rooted", text="Dutch Boy – Deep Rooted")
        scol.operator("color.paint_coty_glidden_artifact", text="Glidden – Artifact")
        scol.operator("color.paint_coty_graham_brown_rose_earth", text="Graham & Brown – Rose Earth")
        scol.operator("color.paint_coty_little_greene_marle", text="Little Greene – Marle")
        scol.operator("color.paint_coty_sherwin_williams_celery", text="Sherwin-Williams – Celery")
        scol.operator("color.paint_coty_valspar_cottage_door", text="Valspar – Cottage Door")

class PaintCOTYBehrPanel(bpy.types.Panel):
    bl_idname = "PAINT_COTY_BEHR_PT_Panel"
    bl_label = "    Behr"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Quick Tools"
    bl_parent_id = 'PAINT_COTY_PT_Panel'
    bl_options = {'DEFAULT_CLOSED'}
    finder_subcollection = True

    def draw(self, context):
        srow = self.layout.row()
        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.label(text="", icon_value=g.c_icons["paint_coty_behr_2027_grounded"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_behr_2026_hidden_gem"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_behr_2025_rumors"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_behr_2024_cracked_pepper"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_behr_2023_blank_canvas"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_behr_2022_breezeway"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_behr_2021_canyon_dusk"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_behr_2020_back_to_nature"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_behr_2019_blueprint"].icon_id)
        scol.label(text="", icon_value=g.c_icons["paint_coty_behr_2018_in_the_moment"].icon_id)

        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.scale_x = 3.0
        scol.operator("color.paint_coty_behr_2027_grounded", text="Behr 2027 – Grounded")
        scol.operator("color.paint_coty_behr_2026_hidden_gem", text="Behr 2026 – Hidden Gem")
        scol.operator("color.paint_coty_behr_2025_rumors", text="Behr 2025 – Rumors")
        scol.operator("color.paint_coty_behr_2024_cracked_pepper", text="Behr 2024 – Cracked Pepper")
        scol.operator("color.paint_coty_behr_2023_blank_canvas", text="Behr 2023 – Blank Canvas")
        scol.operator("color.paint_coty_behr_2022_breezeway", text="Behr 2022 – Breezeway")
        scol.operator("color.paint_coty_behr_2021_canyon_dusk", text="Behr 2021 – Canyon Dusk")
        scol.operator("color.paint_coty_behr_2020_back_to_nature", text="Behr 2020 – Back to Nature")
        scol.operator("color.paint_coty_behr_2019_blueprint", text="Behr 2019 – Blueprint")
        scol.operator("color.paint_coty_behr_2018_in_the_moment", text="Behr 2018 – In the Moment")

array_paint_coty = [
    PaintCOTYPanel,
    PaintCOTY2027Panel,
    PaintCOTYBehrPanel,
    PaintCOTY_benjamin_moore_webster_green,
    PaintCOTY_c2_pueblo,
    PaintCOTY_california_paints_quiet_peace,
    PaintCOTY_clark_kensington_vantage_point,
    PaintCOTY_dunn_edwards_french_press_coffee,
    PaintCOTY_dutch_boy_deep_rooted,
    PaintCOTY_glidden_artifact,
    PaintCOTY_graham_brown_rose_earth,
    PaintCOTY_little_greene_marle,
    PaintCOTY_sherwin_williams_celery,
    PaintCOTY_valspar_cottage_door,
    PaintCOTY_behr_2027_grounded,
    PaintCOTY_behr_2026_hidden_gem,
    PaintCOTY_behr_2025_rumors,
    PaintCOTY_behr_2024_cracked_pepper,
    PaintCOTY_behr_2023_blank_canvas,
    PaintCOTY_behr_2022_breezeway,
    PaintCOTY_behr_2021_canyon_dusk,
    PaintCOTY_behr_2020_back_to_nature,
    PaintCOTY_behr_2019_blueprint,
    PaintCOTY_behr_2018_in_the_moment,
]
