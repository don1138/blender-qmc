import bpy

from .globals import *
from .color_functions import *

# VINTAGE APPLIANCES

class GECoppertoneA(bpy.types.Operator):
    """General Electric Coppertone"""
    bl_label = "Coppertone"
    bl_idname = 'color.ge_coppertone_a'
    def execute(self, context):
        set_base_color(0x995b51, self.bl_label)
        return {'FINISHED'}

class GEDarkCoppertoneA(bpy.types.Operator):
    """General Electric Coppertone Medium"""
    bl_label = "Coppertone Medium"
    bl_idname = 'color.ge_dark_coppertone_a'
    def execute(self, context):
        set_base_color(0x683f36, self.bl_label)
        return {'FINISHED'}

class GEDarkCoppertoneB(bpy.types.Operator):
    """General Electric Coppertone Dark"""
    bl_label = "Coppertone Dark"
    bl_idname = 'color.ge_dark_coppertone_b'
    def execute(self, context):
        set_base_color(0x462b29, self.bl_label)
        return {'FINISHED'}

class GEAvacadoLight(bpy.types.Operator):
    """General Electric Avocado"""
    bl_label = "Avocado"
    bl_idname = 'color.ge_avacado_light'
    def execute(self, context):
        set_base_color(0x99915d, self.bl_label)
        return {'FINISHED'}

class GEAvacadoDark(bpy.types.Operator):
    """General Electric Avocado Dark"""
    bl_label = "Avocado Dark"
    bl_idname = 'color.ge_avacado_dark'
    def execute(self, context):
        set_base_color(0x615b37, self.bl_label)
        return {'FINISHED'}

class GEHarvestLight(bpy.types.Operator):
    """General Electric Harvest Light"""
    bl_label = "Harvest Light"
    bl_idname = 'color.ge_harvest_light'
    def execute(self, context):
        set_base_color(0xdebd80, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_matadore_red(bpy.types.Operator):
    """Frigidaire 71631"""
    bl_label = "Matadore Red"
    bl_idname = 'color.va_matadore_red'
    def execute(self, context):
        set_base_color(0xB01124, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_tomato_red(bpy.types.Operator):
    """Representative 1970s appliance color"""
    bl_label = "Tomato Red"
    bl_idname = 'color.va_tomato_red'
    def execute(self, context):
        set_base_color(0xC72C1D, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_poppy(bpy.types.Operator):
    """Frigidaire 60656"""
    bl_label = "Poppy"
    bl_idname = 'color.va_poppy'
    def execute(self, context):
        set_base_color(0x8C2106, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_terra_cotta(bpy.types.Operator):
    """General Electric 60954"""
    bl_label = "Terra Cotta"
    bl_idname = 'color.va_terra_cotta'
    def execute(self, context):
        set_base_color(0xC44C39, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_burnt_orange(bpy.types.Operator):
    """Representative 1970s appliance color"""
    bl_label = "Burnt Orange"
    bl_idname = 'color.va_burnt_orange'
    def execute(self, context):
        set_base_color(0xCC5500, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_tangerine(bpy.types.Operator):
    """Representative 1970s appliance color"""
    bl_label = "Tangerine"
    bl_idname = 'color.va_tangerine'
    def execute(self, context):
        set_base_color(0xF28500, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_aztec_copper(bpy.types.Operator):
    """Frigidaire 21872"""
    bl_label = "Aztec Copper"
    bl_idname = 'color.va_aztec_copper'
    def execute(self, context):
        set_base_color(0xC47152, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_cinnamon(bpy.types.Operator):
    """Representative 1970s appliance color"""
    bl_label = "Cinnamon"
    bl_idname = 'color.va_cinnamon'
    def execute(self, context):
        set_base_color(0xA0522D, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_colonial_copper_base(bpy.types.Operator):
    """Frigidaire 22506"""
    bl_label = "Colonial Copper Base"
    bl_idname = 'color.va_colonial_copper_base'
    def execute(self, context):
        set_base_color(0x381102, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_honey_beige(bpy.types.Operator):
    """Frigidaire 22230"""
    bl_label = "Honey Beige"
    bl_idname = 'color.va_honey_beige'
    def execute(self, context):
        set_base_color(0xC19D6D, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_light_gold(bpy.types.Operator):
    """Frigidaire 23665"""
    bl_label = "Light Gold"
    bl_idname = 'color.va_light_gold'
    def execute(self, context):
        set_base_color(0x925C02, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_mustard_yellow(bpy.types.Operator):
    """Representative 1970s appliance color"""
    bl_label = "Mustard Yellow"
    bl_idname = 'color.va_mustard_yellow'
    def execute(self, context):
        set_base_color(0xD4AF37, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_tawny_gold(bpy.types.Operator):
    """Coldspot Kenmore 81737"""
    bl_label = "Tawny Gold"
    bl_idname = 'color.va_tawny_gold'
    def execute(self, context):
        set_base_color(0xDDD556, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_primrose_yellow(bpy.types.Operator):
    """Admiral 72948"""
    bl_label = "Primrose Yellow"
    bl_idname = 'color.va_primrose_yellow'
    def execute(self, context):
        set_base_color(0xE3D281, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_citron_yellow(bpy.types.Operator):
    """Admiral 81612"""
    bl_label = "Citron Yellow"
    bl_idname = 'color.va_citron_yellow'
    def execute(self, context):
        set_base_color(0xECECA4, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_canary_yellow(bpy.types.Operator):
    """General Electric 80857"""
    bl_label = "Canary Yellow"
    bl_idname = 'color.va_canary_yellow'
    def execute(self, context):
        set_base_color(0xF3F390, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_avocado_green(bpy.types.Operator):
    """Representative 1970s appliance color"""
    bl_label = "Avocado Green"
    bl_idname = 'color.va_avocado_green'
    def execute(self, context):
        set_base_color(0x8A9C3A, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_light_tahitian_green(bpy.types.Operator):
    """Frigidaire 43765"""
    bl_label = "Light Tahitian Green"
    bl_idname = 'color.va_light_tahitian_green'
    def execute(self, context):
        set_base_color(0x889881, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_sherwood_green(bpy.types.Operator):
    """Frigidaire 42082"""
    bl_label = "Sherwood Green"
    bl_idname = 'color.va_sherwood_green'
    def execute(self, context):
        set_base_color(0x87B39A, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_green(bpy.types.Operator):
    """Frigidaire 72425"""
    bl_label = "Green"
    bl_idname = 'color.va_green'
    def execute(self, context):
        set_base_color(0xBDD5BF, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_turquoise(bpy.types.Operator):
    """Admiral 42918"""
    bl_label = "Turquoise"
    bl_idname = 'color.va_turquoise'
    def execute(self, context):
        set_base_color(0x85D3CE, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_turquoise_green(bpy.types.Operator):
    """General Electric 41982"""
    bl_label = "Turquoise Green"
    bl_idname = 'color.va_turquoise_green'
    def execute(self, context):
        set_base_color(0x57A1A9, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_powder_blue(bpy.types.Operator):
    """Representative 1970s appliance color"""
    bl_label = "Powder Blue"
    bl_idname = 'color.va_powder_blue'
    def execute(self, context):
        set_base_color(0xA3C1DA, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_mist_blue(bpy.types.Operator):
    """Admiral 12834"""
    bl_label = "Mist Blue"
    bl_idname = 'color.va_mist_blue'
    def execute(self, context):
        set_base_color(0xDAE3EB, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_slate_blue_light(bpy.types.Operator):
    """Coldspot Kenmore 13499"""
    bl_label = "Slate Blue Light"
    bl_idname = 'color.va_slate_blue_light'
    def execute(self, context):
        set_base_color(0x6782B3, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_slate_blue_dark(bpy.types.Operator):
    """Coldspot Kenmore 13501"""
    bl_label = "Slate Blue Dark"
    bl_idname = 'color.va_slate_blue_dark'
    def execute(self, context):
        set_base_color(0x3B5588, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_accent_blue(bpy.types.Operator):
    """Admiral 12833"""
    bl_label = "Accent Blue"
    bl_idname = 'color.va_accent_blue'
    def execute(self, context):
        set_base_color(0x012B65, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_lilac(bpy.types.Operator):
    """Coldspot Kenmore 27186A"""
    bl_label = "Lilac"
    bl_idname = 'color.va_lilac'
    def execute(self, context):
        set_base_color(0xC2A4AB, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_mayfair_pink(bpy.types.Operator):
    """Frigidaire 70747"""
    bl_label = "Mayfair Pink"
    bl_idname = 'color.va_mayfair_pink'
    def execute(self, context):
        set_base_color(0xE4B0B3, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_doeskin_dark(bpy.types.Operator):
    """Coldspot Kenmore 22928"""
    bl_label = "Doeskin Dark"
    bl_idname = 'color.va_doeskin_dark'
    def execute(self, context):
        set_base_color(0xA0908A, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_almond(bpy.types.Operator):
    """Representative 1970s appliance color"""
    bl_label = "Almond"
    bl_idname = 'color.va_almond'
    def execute(self, context):
        set_base_color(0xEFE1C6, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_sheffield_gray(bpy.types.Operator):
    """Frigidaire 31454"""
    bl_label = "Sheffield Gray"
    bl_idname = 'color.va_sheffield_gray'
    def execute(self, context):
        set_base_color(0xB3AC9E, self.bl_label)
        return {'FINISHED'}

class VintageAppliance_charcoal(bpy.types.Operator):
    """Frigidaire 33010"""
    bl_label = "Charcoal"
    bl_idname = 'color.va_charcoal'
    def execute(self, context):
        set_base_color(0x384051, self.bl_label)
        return {'FINISHED'}

class GEPanel(bpy.types.Panel):
    bl_idname = "GE_PT_Panel"
    bl_label = " Vintage Appliances"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Quick Tools"
    bl_parent_id = 'QMC_PT_Panel'
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        # Follow the hue progression while keeping named variants adjacent.
        srow = self.layout.row()
        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.label(text="", icon_value=g.c_icons["va_matadore_red"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_tomato_red"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_terra_cotta"].icon_id)
        scol.label(text="", icon_value=g.c_icons["ge_coppertone_a"].icon_id)
        scol.label(text="", icon_value=g.c_icons["ge_dark_coppertone_a"].icon_id)
        scol.label(text="", icon_value=g.c_icons["ge_dark_coppertone_b"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_poppy"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_aztec_copper"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_doeskin_dark"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_colonial_copper_base"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_cinnamon"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_burnt_orange"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_tangerine"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_honey_beige"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_light_gold"].icon_id)
        scol.label(text="", icon_value=g.c_icons["ge_harvest_light"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_almond"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_sheffield_gray"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_mustard_yellow"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_primrose_yellow"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_tawny_gold"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_citron_yellow"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_canary_yellow"].icon_id)
        scol.label(text="", icon_value=g.c_icons["ge_avacado_light"].icon_id)
        scol.label(text="", icon_value=g.c_icons["ge_avacado_dark"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_avocado_green"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_light_tahitian_green"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_green"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_sherwood_green"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_turquoise"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_turquoise_green"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_powder_blue"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_mist_blue"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_accent_blue"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_slate_blue_light"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_slate_blue_dark"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_charcoal"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_lilac"].icon_id)
        scol.label(text="", icon_value=g.c_icons["va_mayfair_pink"].icon_id)

        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.scale_x = 3.0
        scol.operator("color.va_matadore_red", text="Matadore Red")
        scol.operator("color.va_tomato_red", text="Tomato Red")
        scol.operator("color.va_terra_cotta", text="Terra Cotta")
        scol.operator("color.ge_coppertone_a", text="Coppertone")
        scol.operator("color.ge_dark_coppertone_a", text="Coppertone Medium")
        scol.operator("color.ge_dark_coppertone_b", text="Coppertone Dark")
        scol.operator("color.va_poppy", text="Poppy")
        scol.operator("color.va_aztec_copper", text="Aztec Copper")
        scol.operator("color.va_doeskin_dark", text="Doeskin Dark")
        scol.operator("color.va_colonial_copper_base", text="Colonial Copper Base")
        scol.operator("color.va_cinnamon", text="Cinnamon")
        scol.operator("color.va_burnt_orange", text="Burnt Orange")
        scol.operator("color.va_tangerine", text="Tangerine")
        scol.operator("color.va_honey_beige", text="Honey Beige")
        scol.operator("color.va_light_gold", text="Light Gold")
        scol.operator("color.ge_harvest_light", text="Harvest Light")
        scol.operator("color.va_almond", text="Almond")
        scol.operator("color.va_sheffield_gray", text="Sheffield Gray")
        scol.operator("color.va_mustard_yellow", text="Mustard Yellow")
        scol.operator("color.va_primrose_yellow", text="Primrose Yellow")
        scol.operator("color.va_tawny_gold", text="Tawny Gold")
        scol.operator("color.va_citron_yellow", text="Citron Yellow")
        scol.operator("color.va_canary_yellow", text="Canary Yellow")
        scol.operator("color.ge_avacado_light", text="Avocado")
        scol.operator("color.ge_avacado_dark", text="Avocado Dark")
        scol.operator("color.va_avocado_green", text="Avocado Green")
        scol.operator("color.va_light_tahitian_green", text="Light Tahitian Green")
        scol.operator("color.va_green", text="Green")
        scol.operator("color.va_sherwood_green", text="Sherwood Green")
        scol.operator("color.va_turquoise", text="Turquoise")
        scol.operator("color.va_turquoise_green", text="Turquoise Green")
        scol.operator("color.va_powder_blue", text="Powder Blue")
        scol.operator("color.va_mist_blue", text="Mist Blue")
        scol.operator("color.va_accent_blue", text="Accent Blue")
        scol.operator("color.va_slate_blue_light", text="Slate Blue Light")
        scol.operator("color.va_slate_blue_dark", text="Slate Blue Dark")
        scol.operator("color.va_charcoal", text="Charcoal")
        scol.operator("color.va_lilac", text="Lilac")
        scol.operator("color.va_mayfair_pink", text="Mayfair Pink")

array_ge = [
    GEPanel,
    VintageAppliance_matadore_red,
    VintageAppliance_tomato_red,
    VintageAppliance_terra_cotta,
    GECoppertoneA,
    GEDarkCoppertoneA,
    GEDarkCoppertoneB,
    VintageAppliance_poppy,
    VintageAppliance_aztec_copper,
    VintageAppliance_doeskin_dark,
    VintageAppliance_colonial_copper_base,
    VintageAppliance_cinnamon,
    VintageAppliance_burnt_orange,
    VintageAppliance_tangerine,
    VintageAppliance_honey_beige,
    VintageAppliance_light_gold,
    GEHarvestLight,
    VintageAppliance_almond,
    VintageAppliance_sheffield_gray,
    VintageAppliance_mustard_yellow,
    VintageAppliance_primrose_yellow,
    VintageAppliance_tawny_gold,
    VintageAppliance_citron_yellow,
    VintageAppliance_canary_yellow,
    GEAvacadoLight,
    GEAvacadoDark,
    VintageAppliance_avocado_green,
    VintageAppliance_light_tahitian_green,
    VintageAppliance_green,
    VintageAppliance_sherwood_green,
    VintageAppliance_turquoise,
    VintageAppliance_turquoise_green,
    VintageAppliance_powder_blue,
    VintageAppliance_mist_blue,
    VintageAppliance_accent_blue,
    VintageAppliance_slate_blue_light,
    VintageAppliance_slate_blue_dark,
    VintageAppliance_charcoal,
    VintageAppliance_lilac,
    VintageAppliance_mayfair_pink,
]
