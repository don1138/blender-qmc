# QMC SELECT COLORS SET

import bpy

from .globals import *
from .color_functions import *

# QMC SELECT OPERATORS

class INTERNATIONAL_ORANGE_ENGINEERING(bpy.types.Operator):
    """International Orange (Engineering)"""
    bl_label = "International Orange (Engineering)"
    bl_idname = 'color.international_orange_engineering'
    def execute(self, context):
        set_base_color(0xBA160C, self.bl_label)
        return {'FINISHED'}

class SCARLET(bpy.types.Operator):
    """Scarlet"""
    bl_label = "Scarlet"
    bl_idname = 'color.scarlet'
    def execute(self, context):
        set_base_color(0xFF2000, self.bl_label)
        return {'FINISHED'}

class VERMILION(bpy.types.Operator):
    """Vermilion"""
    bl_label = "Vermilion"
    bl_idname = 'color.vermilion'
    def execute(self, context):
        set_base_color(0xFF4000, self.bl_label)
        return {'FINISHED'}

class ELEPHANTS_BREATH(bpy.types.Operator):
    """Elephant’s Breath"""
    bl_label = "Elephant’s Breath"
    bl_idname = 'color.elephants_breath'
    def execute(self, context):
        set_base_color(0xB7A69F, self.bl_label)
        return {'FINISHED'}

class BEARS_EAR(bpy.types.Operator):
    """Bear’s Ear"""
    bl_label = "Bear’s Ear"
    bl_idname = 'color.bears_ear'
    def execute(self, context):
        set_base_color(0x563426, self.bl_label)
        return {'FINISHED'}

class INTERNATIONAL_ORANGE_AEROSPACE(bpy.types.Operator):
    """International Orange (Aerospace)"""
    bl_label = "International Orange (Aerospace)"
    bl_idname = 'color.international_orange_aerospace'
    def execute(self, context):
        set_base_color(0xFF4F00, self.bl_label)
        return {'FINISHED'}

class PERSIMMON(bpy.types.Operator):
    """Persimmon"""
    bl_label = "Persimmon"
    bl_idname = 'color.persimmon'
    def execute(self, context):
        set_base_color(0xEC5800, self.bl_label)
        return {'FINISHED'}

class PERSIAN_ORANGE(bpy.types.Operator):
    """Persian Orange"""
    bl_label = "Persian Orange"
    bl_idname = 'color.persian_orange'
    def execute(self, context):
        set_base_color(0xD99058, self.bl_label)
        return {'FINISHED'}

class BUFF(bpy.types.Operator):
    """Buff"""
    bl_label = "Buff"
    bl_idname = 'color.buff'
    def execute(self, context):
        set_base_color(0xE0AB76, self.bl_label)
        return {'FINISHED'}

class GAMBOGE(bpy.types.Operator):
    """Gamboge"""
    bl_label = "Gamboge"
    bl_idname = 'color.gamboge'
    def execute(self, context):
        set_base_color(0xE49B0F, self.bl_label)
        return {'FINISHED'}

class COSMIC_LATTE(bpy.types.Operator):
    """Cosmic Latte"""
    bl_label = "Cosmic Latte"
    bl_idname = 'color.cosmic_latte'
    def execute(self, context):
        set_base_color(0xFFF8E7, self.bl_label)
        return {'FINISHED'}

class AMBER(bpy.types.Operator):
    """Amber"""
    bl_label = "Amber"
    bl_idname = 'color.amber'
    def execute(self, context):
        set_base_color(0xFFBF00, self.bl_label)
        return {'FINISHED'}

class SAFFRON(bpy.types.Operator):
    """Saffron"""
    bl_label = "Saffron"
    bl_idname = 'color.saffron'
    def execute(self, context):
        set_base_color(0xF4C430, self.bl_label)
        return {'FINISHED'}

class LOST_LAMB(bpy.types.Operator):
    """Lost Lamb"""
    bl_label = "Lost Lamb"
    bl_idname = 'color.lost_lamb'
    def execute(self, context):
        set_base_color(0xD2CFC4, self.bl_label)
        return {'FINISHED'}

class FINALLY_HEALING(bpy.types.Operator):
    """Finally Healing"""
    bl_label = "Finally Healing"
    bl_idname = 'color.finally_healing'
    def execute(self, context):
        set_base_color(0xEBE094, self.bl_label)
        return {'FINISHED'}

class CHOU(bpy.types.Operator):
    """Chou"""
    bl_label = "Chou"
    bl_idname = 'color.chou'
    def execute(self, context):
        set_base_color(0xA6A267, self.bl_label)
        return {'FINISHED'}

class SERPENT_GREEN(bpy.types.Operator):
    """Serpent Green"""
    bl_label = "Serpent Green"
    bl_idname = 'color.serpent_green'
    def execute(self, context):
        set_base_color(0x6A6C3D, self.bl_label)
        return {'FINISHED'}

class ALDEHYDE_GREEN(bpy.types.Operator):
    """Aldehyde Green (Emeraldine)"""
    bl_label = "Aldehyde Green (Emeraldine)"
    bl_idname = 'color.aldehyde_green'
    def execute(self, context):
        set_base_color(0x789447, self.bl_label)
        return {'FINISHED'}

class CELADON(bpy.types.Operator):
    """Celadon"""
    bl_label = "Celadon"
    bl_idname = 'color.celadon'
    def execute(self, context):
        set_base_color(0xACE1AF, self.bl_label)
        return {'FINISHED'}

class FELDGRAU(bpy.types.Operator):
    """Feldgrau"""
    bl_label = "Feldgrau"
    bl_idname = 'color.feldgrau'
    def execute(self, context):
        set_base_color(0x4D5D53, self.bl_label)
        return {'FINISHED'}

class GASLIGHT_GREEN(bpy.types.Operator):
    """Gaslight Green"""
    bl_label = "Gaslight Green"
    bl_idname = 'color.gaslight_green'
    def execute(self, context):
        set_base_color(0x3F7658, self.bl_label)
        return {'FINISHED'}

class COSMIC_SPECTRUM_GREEN(bpy.types.Operator):
    """Cosmic Spectrum Green"""
    bl_label = "Cosmic Spectrum Green"
    bl_idname = 'color.cosmic_spectrum_green'
    def execute(self, context):
        set_base_color(0x9CFFCE, self.bl_label)
        return {'FINISHED'}

class PHTHALO_GREEN(bpy.types.Operator):
    """Phthalo Green"""
    bl_label = "Phthalo Green"
    bl_idname = 'color.phthalo_green'
    def execute(self, context):
        set_base_color(0x123524, self.bl_label)
        return {'FINISHED'}

class VIRIDIAN(bpy.types.Operator):
    """Viridian"""
    bl_label = "Viridian"
    bl_idname = 'color.viridian'
    def execute(self, context):
        set_base_color(0x40826D, self.bl_label)
        return {'FINISHED'}

class OLO(bpy.types.Operator):
    """Olo"""
    bl_label = "Olo"
    bl_idname = 'color.olo'
    def execute(self, context):
        set_base_color(0x00FFCC, self.bl_label)
        return {'FINISHED'}

class MARRS_GREEN(bpy.types.Operator):
    """Marrs Green"""
    bl_label = "Marrs Green"
    bl_idname = 'color.marrs_green'
    def execute(self, context):
        set_base_color(0x008C8C, self.bl_label)
        return {'FINISHED'}

class CERULEAN(bpy.types.Operator):
    """Deep Sky Blue"""
    bl_label = "Deep Sky Blue"
    bl_idname = 'color.cerulean'
    def execute(self, context):
        set_base_color(0x00BFFF, self.bl_label)
        return {'FINISHED'}

class CERULEAN_GREEN(bpy.types.Operator):
    """Cerulean"""
    bl_label = "Cerulean"
    bl_idname = 'color.cerulean_green'
    def execute(self, context):
        set_base_color(0x007BA7, self.bl_label)
        return {'FINISHED'}

class GLAUCOUS(bpy.types.Operator):
    """Glaucous"""
    bl_label = "Glaucous"
    bl_idname = 'color.glaucous'
    def execute(self, context):
        set_base_color(0x6082B6, self.bl_label)
        return {'FINISHED'}

class YINMN_BLUE(bpy.types.Operator):
    """YInMn Blue"""
    bl_label = "YInMn Blue"
    bl_idname = 'color.yinmn_blue'
    def execute(self, context):
        set_base_color(0x2E5090, self.bl_label)
        return {'FINISHED'}

class KLEIN_BLUE(bpy.types.Operator):
    """Klein Blue"""
    bl_label = "Klein Blue"
    bl_idname = 'color.klein_blue'
    def execute(self, context):
        set_base_color(0x002FA7, self.bl_label)
        return {'FINISHED'}

class CERULEAN_BLUE(bpy.types.Operator):
    """Cerulean Blue"""
    bl_label = "Cerulean Blue"
    bl_idname = 'color.cerulean_blue'
    def execute(self, context):
        set_base_color(0x2A52BE, self.bl_label)
        return {'FINISHED'}

class PIGEON_BLUE(bpy.types.Operator):
    """Pigeon Blue"""
    bl_label = "Pigeon Blue"
    bl_idname = 'color.pigeon_blue'
    def execute(self, context):
        set_base_color(0x4B506D, self.bl_label)
        return {'FINISHED'}

class PHTHALO_BLUE(bpy.types.Operator):
    """Phthalo Blue"""
    bl_label = "Phthalo Blue"
    bl_idname = 'color.phthalo_blue'
    def execute(self, context):
        set_base_color(0x000F89, self.bl_label)
        return {'FINISHED'}

class LAVENDER(bpy.types.Operator):
    """Lavender"""
    bl_label = "Lavender"
    bl_idname = 'color.lavender'
    def execute(self, context):
        set_base_color(0xE6E6FA, self.bl_label)
        return {'FINISHED'}

class PERIWINKLE(bpy.types.Operator):
    """Periwinkle"""
    bl_label = "Periwinkle"
    bl_idname = 'color.periwinkle'
    def execute(self, context):
        set_base_color(0xCCCCFF, self.bl_label)
        return {'FINISHED'}

class ULTRAMARINE(bpy.types.Operator):
    """Ultramarine"""
    bl_label = "Ultramarine"
    bl_idname = 'color.ultramarine'
    def execute(self, context):
        set_base_color(0x120A8F, self.bl_label)
        return {'FINISHED'}

class INDIGO(bpy.types.Operator):
    """Indigo"""
    bl_label = "Indigo"
    bl_idname = 'color.indigo'
    def execute(self, context):
        set_base_color(0x4000FF, self.bl_label)
        return {'FINISHED'}

class AMETHYST(bpy.types.Operator):
    """Amethyst"""
    bl_label = "Amethyst"
    bl_idname = 'color.amethyst'
    def execute(self, context):
        set_base_color(0x9966CC, self.bl_label)
        return {'FINISHED'}

class LAVENDER_FLORAL(bpy.types.Operator):
    """Lavender (Floral)"""
    bl_label = "Lavender (Floral)"
    bl_idname = 'color.lavender_floral'
    def execute(self, context):
        set_base_color(0xB57EDC, self.bl_label)
        return {'FINISHED'}

class WISTERIA(bpy.types.Operator):
    """Wisteria"""
    bl_label = "Wisteria"
    bl_idname = 'color.wisteria'
    def execute(self, context):
        set_base_color(0xC9A0DC, self.bl_label)
        return {'FINISHED'}

class HELIOTROPE(bpy.types.Operator):
    """Heliotrope"""
    bl_label = "Heliotrope"
    bl_idname = 'color.heliotrope'
    def execute(self, context):
        set_base_color(0xDF73FF, self.bl_label)
        return {'FINISHED'}

class DEEPLY_UNCOMFORTABLE(bpy.types.Operator):
    """Deeply Uncomfortable"""
    bl_label = "Deeply Uncomfortable"
    bl_idname = 'color.deeply_uncomfortable'
    def execute(self, context):
        set_base_color(0x412A42, self.bl_label)
        return {'FINISHED'}

class CERISE(bpy.types.Operator):
    """Cerise"""
    bl_label = "Cerise"
    bl_idname = 'color.cerise'
    def execute(self, context):
        set_base_color(0xFF00BF, self.bl_label)
        return {'FINISHED'}

class MOUNTBATTEN_PINK(bpy.types.Operator):
    """Mountbatten Pink"""
    bl_label = "Mountbatten Pink"
    bl_idname = 'color.mountbatten_pink'
    def execute(self, context):
        set_base_color(0x997A8D, self.bl_label)
        return {'FINISHED'}

class AUBERGINE(bpy.types.Operator):
    """Aubergine"""
    bl_label = "Aubergine"
    bl_idname = 'color.aubergine'
    def execute(self, context):
        set_base_color(0x614051, self.bl_label)
        return {'FINISHED'}

class BAKER_MILLER_PINK(bpy.types.Operator):
    """Baker-Miller Pink"""
    bl_label = "Baker-Miller Pink"
    bl_idname = 'color.baker_miller_pink'
    def execute(self, context):
        set_base_color(0xFF91AF, self.bl_label)
        return {'FINISHED'}

class CRIMSON(bpy.types.Operator):
    """Crimson"""
    bl_label = "Crimson"
    bl_idname = 'color.crimson'
    def execute(self, context):
        set_base_color(0xDC143C, self.bl_label)
        return {'FINISHED'}

class ALIZARIN_CRIMSON(bpy.types.Operator):
    """Alizarin Crimson"""
    bl_label = "Alizarin Crimson"
    bl_idname = 'color.alizarin_crimson'
    def execute(self, context):
        set_base_color(0xE32636, self.bl_label)
        return {'FINISHED'}

class PIGEONS_BLOOD(bpy.types.Operator):
    """Pigeon’s Blood"""
    bl_label = "Pigeon’s Blood"
    bl_idname = 'color.pigeons_blood'
    def execute(self, context):
        set_base_color(0x9E1B20, self.bl_label)
        return {'FINISHED'}

class SETTLED_GRIEF(bpy.types.Operator):
    """Settled Grief"""
    bl_label = "Settled Grief"
    bl_idname = 'color.settled_grief'
    def execute(self, context):
        set_base_color(0x4A4646, self.bl_label)
        return {'FINISHED'}

class SAFETY_BLACK(bpy.types.Operator):
    """Safety Black"""
    bl_label = "Safety Black"
    bl_idname = 'color.safety_black'
    def execute(self, context):
        set_base_color(0x191919, self.bl_label)
        return {'FINISHED'}

class REAL_BLACK(bpy.types.Operator):
    """Real Black"""
    bl_label = "Real Black"
    bl_idname = 'color.real_black'
    def execute(self, context):
        set_base_color(0x292724, self.bl_label)
        return {'FINISHED'}

class TRUE_WHITE(bpy.types.Operator):
    """True White"""
    bl_label = "True White"
    bl_idname = 'color.true_white'
    def execute(self, context):
        set_base_color(0xE9E9E2, self.bl_label)
        return {'FINISHED'}

class REAL_WHITE(bpy.types.Operator):
    """Real White"""
    bl_label = "Real White"
    bl_idname = 'color.real_white'
    def execute(self, context):
        set_base_color(0xD6D8DB, self.bl_label)
        return {'FINISHED'}

class TRUE_BLACK(bpy.types.Operator):
    """True Black (Eigengrau)"""
    bl_label = "True Black (Eigengrau)"
    bl_idname = 'color.true_black'
    def execute(self, context):
        set_base_color(0x16161D, self.bl_label)
        return {'FINISHED'}

class CAPUT_MORTUUM(bpy.types.Operator):
    """Caput Mortuum"""
    bl_label = "Caput Mortuum"
    bl_idname = 'color.caput_mortuum'
    def execute(self, context):
        set_base_color(0x592720, self.bl_label)
        return {'FINISHED'}

class EGYPTIAN_BLUE(bpy.types.Operator):
    """Egyptian Blue"""
    bl_label = "Egyptian Blue"
    bl_idname = 'color.egyptian_blue'
    def execute(self, context):
        set_base_color(0x1034A6, self.bl_label)
        return {'FINISHED'}

class HAN_BLUE(bpy.types.Operator):
    """Han Blue"""
    bl_label = "Han Blue"
    bl_idname = 'color.han_blue'
    def execute(self, context):
        set_base_color(0x446CCF, self.bl_label)
        return {'FINISHED'}

class HAN_PURPLE(bpy.types.Operator):
    """Han Purple"""
    bl_label = "Han Purple"
    bl_idname = 'color.han_purple'
    def execute(self, context):
        set_base_color(0x5218FA, self.bl_label)
        return {'FINISHED'}

class INDIAN_YELLOW(bpy.types.Operator):
    """Indian Yellow"""
    bl_label = "Indian Yellow"
    bl_idname = 'color.indian_yellow'
    def execute(self, context):
        set_base_color(0xE3A857, self.bl_label)
        return {'FINISHED'}

class MAUVEINE(bpy.types.Operator):
    """Mauveine"""
    bl_label = "Mauveine"
    bl_idname = 'color.mauveine'
    def execute(self, context):
        set_base_color(0x8D029B, self.bl_label)
        return {'FINISHED'}

class MAYA_BLUE(bpy.types.Operator):
    """Maya Blue"""
    bl_label = "Maya Blue"
    bl_idname = 'color.maya_blue'
    def execute(self, context):
        set_base_color(0x73C2FB, self.bl_label)
        return {'FINISHED'}

class PRUSSIAN_BLUE(bpy.types.Operator):
    """Prussian Blue"""
    bl_label = "Prussian Blue"
    bl_idname = 'color.prussian_blue'
    def execute(self, context):
        set_base_color(0x003153, self.bl_label)
        return {'FINISHED'}

class TYRIAN_PURPLE(bpy.types.Operator):
    """Tyrian Purple"""
    bl_label = "Tyrian Purple"
    bl_idname = 'color.tyrian_purple'
    def execute(self, context):
        set_base_color(0x66023C, self.bl_label)
        return {'FINISHED'}

class OPAQUE_COUCHE(bpy.types.Operator):
    """Opaque Couché"""
    bl_label = "Opaque Couché"
    bl_idname = 'color.opaque_couche'
    def execute(self, context):
        set_base_color(0x4A412A, self.bl_label)
        return {'FINISHED'}

# QMC SELECT PANELS

class QMCSelectPanel(bpy.types.Panel):
    bl_idname = "QMC_SELECT_PT_Panel"
    bl_label = "  QMC Select"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Quick Tools"
    bl_parent_id = 'QMC_PT_Panel'
    bl_options = {'DEFAULT_CLOSED'}

    def draw(self, context):
        pass

class QMCSelectGeneralPanel(bpy.types.Panel):
    bl_idname = "QMC_SELECT_GENERAL_PT_Panel"
    bl_label = "    General"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Quick Tools"
    bl_parent_id = 'QMC_SELECT_PT_Panel'
    bl_options = {'DEFAULT_CLOSED'}
    finder_subcollection = True

    def draw(self, context):
        srow = self.layout.row()
        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.label(text="", icon_value=g.c_icons["scarlet"].icon_id)
        scol.label(text="", icon_value=g.c_icons["bears_ear"].icon_id)
        scol.label(text="", icon_value=g.c_icons["persian_orange"].icon_id)
        scol.label(text="", icon_value=g.c_icons["finally_healing"].icon_id)
        scol.label(text="", icon_value=g.c_icons["chou"].icon_id)
        scol.label(text="", icon_value=g.c_icons["serpent_green"].icon_id)
        scol.label(text="", icon_value=g.c_icons["celadon"].icon_id)
        scol.label(text="", icon_value=g.c_icons["gaslight_green"].icon_id)
        scol.label(text="", icon_value=g.c_icons["cerulean"].icon_id)
        scol.label(text="", icon_value=g.c_icons["cerulean_green"].icon_id)
        scol.label(text="", icon_value=g.c_icons["glaucous"].icon_id)
        scol.label(text="", icon_value=g.c_icons["pigeon_blue"].icon_id)
        scol.label(text="", icon_value=g.c_icons["deeply_uncomfortable"].icon_id)
        scol.label(text="", icon_value=g.c_icons["cerise"].icon_id)
        scol.label(text="", icon_value=g.c_icons["crimson"].icon_id)

        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.scale_x = 3.0
        scol.operator("color.scarlet", text="Scarlet")
        scol.operator("color.bears_ear", text="Bear’s Ear")
        scol.operator("color.persian_orange", text="Persian Orange")
        scol.operator("color.finally_healing", text="Finally Healing")
        scol.operator("color.chou", text="Chou")
        scol.operator("color.serpent_green", text="Serpent Green")
        scol.operator("color.celadon", text="Celadon")
        scol.operator("color.gaslight_green", text="Gaslight Green")
        scol.operator("color.cerulean", text="Deep Sky Blue")
        scol.operator("color.cerulean_green", text="Cerulean")
        scol.operator("color.glaucous", text="Glaucous")
        scol.operator("color.pigeon_blue", text="Pigeon Blue")
        scol.operator("color.deeply_uncomfortable", text="Deeply Uncomfortable")
        scol.operator("color.cerise", text="Cerise")
        scol.operator("color.crimson", text="Crimson")

class QMCSelectNeutralsPanel(bpy.types.Panel):
    bl_idname = "QMC_SELECT_NEUTRALS_PT_Panel"
    bl_label = "    Neutrals"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Quick Tools"
    bl_parent_id = 'QMC_SELECT_PT_Panel'
    bl_options = {'DEFAULT_CLOSED'}
    finder_subcollection = True

    def draw(self, context):
        srow = self.layout.row()
        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.label(text="", icon_value=g.c_icons["true_white"].icon_id)
        scol.label(text="", icon_value=g.c_icons["real_white"].icon_id)
        scol.label(text="", icon_value=g.c_icons["lost_lamb"].icon_id)
        scol.label(text="", icon_value=g.c_icons["elephants_breath"].icon_id)
        scol.label(text="", icon_value=g.c_icons["settled_grief"].icon_id)
        scol.label(text="", icon_value=g.c_icons["real_black"].icon_id)
        scol.label(text="", icon_value=g.c_icons["safety_black"].icon_id)
        scol.label(text="", icon_value=g.c_icons["true_black"].icon_id)

        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.scale_x = 3.0
        scol.operator("color.true_white", text="True White")
        scol.operator("color.real_white", text="Real White")
        scol.operator("color.lost_lamb", text="Lost Lamb")
        scol.operator("color.elephants_breath", text="Elephant’s Breath")
        scol.operator("color.settled_grief", text="Settled Grief")
        scol.operator("color.real_black", text="Real Black")
        scol.operator("color.safety_black", text="Safety Black")
        scol.operator("color.true_black", text="True Black (Eigengrau)")

class QMCSelectColorsFromNaturePanel(bpy.types.Panel):
    bl_idname = "QMC_SELECT_COLORS_FROM_NATURE_PT_Panel"
    bl_label = "    Colors from Nature"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Quick Tools"
    bl_parent_id = 'QMC_SELECT_PT_Panel'
    bl_options = {'DEFAULT_CLOSED'}
    finder_subcollection = True

    def draw(self, context):
        srow = self.layout.row()
        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.label(text="", icon_value=g.c_icons["persimmon"].icon_id)
        scol.label(text="", icon_value=g.c_icons["buff"].icon_id)
        scol.label(text="", icon_value=g.c_icons["amber"].icon_id)
        scol.label(text="", icon_value=g.c_icons["lavender"].icon_id)
        scol.label(text="", icon_value=g.c_icons["periwinkle"].icon_id)
        scol.label(text="", icon_value=g.c_icons["amethyst"].icon_id)
        scol.label(text="", icon_value=g.c_icons["lavender_floral"].icon_id)
        scol.label(text="", icon_value=g.c_icons["wisteria"].icon_id)
        scol.label(text="", icon_value=g.c_icons["heliotrope"].icon_id)
        scol.label(text="", icon_value=g.c_icons["aubergine"].icon_id)
        scol.label(text="", icon_value=g.c_icons["pigeons_blood"].icon_id)

        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.scale_x = 3.0
        scol.operator("color.persimmon", text="Persimmon")
        scol.operator("color.buff", text="Buff")
        scol.operator("color.amber", text="Amber")
        scol.operator("color.lavender", text="Lavender")
        scol.operator("color.periwinkle", text="Periwinkle")
        scol.operator("color.amethyst", text="Amethyst")
        scol.operator("color.lavender_floral", text="Lavender (Floral)")
        scol.operator("color.wisteria", text="Wisteria")
        scol.operator("color.heliotrope", text="Heliotrope")
        scol.operator("color.aubergine", text="Aubergine")
        scol.operator("color.pigeons_blood", text="Pigeon’s Blood")

class QMCSelectFunctionalColorsPanel(bpy.types.Panel):
    bl_idname = "QMC_SELECT_FUNCTIONAL_COLORS_PT_Panel"
    bl_label = "    Functional Colors"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Quick Tools"
    bl_parent_id = 'QMC_SELECT_PT_Panel'
    bl_options = {'DEFAULT_CLOSED'}
    finder_subcollection = True

    def draw(self, context):
        srow = self.layout.row()
        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.label(text="", icon_value=g.c_icons["international_orange_engineering"].icon_id)
        scol.label(text="", icon_value=g.c_icons["international_orange_aerospace"].icon_id)
        scol.label(text="", icon_value=g.c_icons["opaque_couche"].icon_id)
        scol.label(text="", icon_value=g.c_icons["feldgrau"].icon_id)
        scol.label(text="", icon_value=g.c_icons["mountbatten_pink"].icon_id)
        scol.label(text="", icon_value=g.c_icons["baker_miller_pink"].icon_id)

        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.scale_x = 3.0
        scol.operator("color.international_orange_engineering", text="International Orange (Engineering)")
        scol.operator("color.international_orange_aerospace", text="International Orange (Aerospace)")
        scol.operator("color.opaque_couche", text="Opaque Couché")
        scol.operator("color.feldgrau", text="Feldgrau")
        scol.operator("color.mountbatten_pink", text="Mountbatten Pink")
        scol.operator("color.baker_miller_pink", text="Baker-Miller Pink")

class QMCSelectPigmentsDyesPanel(bpy.types.Panel):
    bl_idname = "QMC_SELECT_PIGMENTS_DYES_PT_Panel"
    bl_label = "    Pigments & Dyes"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Quick Tools"
    bl_parent_id = 'QMC_SELECT_PT_Panel'
    bl_options = {'DEFAULT_CLOSED'}
    finder_subcollection = True

    def draw(self, context):
        srow = self.layout.row()
        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.label(text="", icon_value=g.c_icons["caput_mortuum"].icon_id)
        scol.label(text="", icon_value=g.c_icons["vermilion"].icon_id)
        scol.label(text="", icon_value=g.c_icons["indian_yellow"].icon_id)
        scol.label(text="", icon_value=g.c_icons["gamboge"].icon_id)
        scol.label(text="", icon_value=g.c_icons["saffron"].icon_id)
        scol.label(text="", icon_value=g.c_icons["aldehyde_green"].icon_id)
        scol.label(text="", icon_value=g.c_icons["phthalo_green"].icon_id)
        scol.label(text="", icon_value=g.c_icons["viridian"].icon_id)
        scol.label(text="", icon_value=g.c_icons["prussian_blue"].icon_id)
        scol.label(text="", icon_value=g.c_icons["maya_blue"].icon_id)
        scol.label(text="", icon_value=g.c_icons["yinmn_blue"].icon_id)
        scol.label(text="", icon_value=g.c_icons["han_blue"].icon_id)
        scol.label(text="", icon_value=g.c_icons["klein_blue"].icon_id)
        scol.label(text="", icon_value=g.c_icons["cerulean_blue"].icon_id)
        scol.label(text="", icon_value=g.c_icons["egyptian_blue"].icon_id)
        scol.label(text="", icon_value=g.c_icons["phthalo_blue"].icon_id)
        scol.label(text="", icon_value=g.c_icons["ultramarine"].icon_id)
        scol.label(text="", icon_value=g.c_icons["indigo"].icon_id)
        scol.label(text="", icon_value=g.c_icons["han_purple"].icon_id)
        scol.label(text="", icon_value=g.c_icons["mauveine"].icon_id)
        scol.label(text="", icon_value=g.c_icons["tyrian_purple"].icon_id)
        scol.label(text="", icon_value=g.c_icons["alizarin_crimson"].icon_id)

        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.scale_x = 3.0
        scol.operator("color.caput_mortuum", text="Caput Mortuum")
        scol.operator("color.vermilion", text="Vermilion")
        scol.operator("color.indian_yellow", text="Indian Yellow")
        scol.operator("color.gamboge", text="Gamboge")
        scol.operator("color.saffron", text="Saffron")
        scol.operator("color.aldehyde_green", text="Aldehyde Green (Emeraldine)")
        scol.operator("color.phthalo_green", text="Phthalo Green")
        scol.operator("color.viridian", text="Viridian")
        scol.operator("color.prussian_blue", text="Prussian Blue")
        scol.operator("color.maya_blue", text="Maya Blue")
        scol.operator("color.yinmn_blue", text="YInMn Blue")
        scol.operator("color.han_blue", text="Han Blue")
        scol.operator("color.klein_blue", text="Klein Blue")
        scol.operator("color.cerulean_blue", text="Cerulean Blue")
        scol.operator("color.egyptian_blue", text="Egyptian Blue")
        scol.operator("color.phthalo_blue", text="Phthalo Blue")
        scol.operator("color.ultramarine", text="Ultramarine")
        scol.operator("color.indigo", text="Indigo")
        scol.operator("color.han_purple", text="Han Purple")
        scol.operator("color.mauveine", text="Mauveine")
        scol.operator("color.tyrian_purple", text="Tyrian Purple")
        scol.operator("color.alizarin_crimson", text="Alizarin Crimson")

class QMCSelectResearchDiscoveryPanel(bpy.types.Panel):
    bl_idname = "QMC_SELECT_RESEARCH_DISCOVERY_PT_Panel"
    bl_label = "    Research & Discovery"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Quick Tools"
    bl_parent_id = 'QMC_SELECT_PT_Panel'
    bl_options = {'DEFAULT_CLOSED'}
    finder_subcollection = True

    def draw(self, context):
        srow = self.layout.row()
        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.label(text="", icon_value=g.c_icons["cosmic_latte"].icon_id)
        scol.label(text="", icon_value=g.c_icons["cosmic_spectrum_green"].icon_id)
        scol.label(text="", icon_value=g.c_icons["olo"].icon_id)
        scol.label(text="", icon_value=g.c_icons["marrs_green"].icon_id)

        scol = srow.column(align=True)
        scol.scale_y = 1.25
        scol.scale_x = 3.0
        scol.operator("color.cosmic_latte", text="Cosmic Latte")
        scol.operator("color.cosmic_spectrum_green", text="Cosmic Spectrum Green")
        scol.operator("color.olo", text="Olo")
        scol.operator("color.marrs_green", text="Marrs Green")

# QMC SELECT CLASSES
array_qmc_select = [
    QMCSelectPanel,
    QMCSelectGeneralPanel,
    QMCSelectNeutralsPanel,
    QMCSelectColorsFromNaturePanel,
    QMCSelectFunctionalColorsPanel,
    QMCSelectPigmentsDyesPanel,
    QMCSelectResearchDiscoveryPanel,
    INTERNATIONAL_ORANGE_ENGINEERING,
    SCARLET,
    VERMILION,
    ELEPHANTS_BREATH,
    BEARS_EAR,
    INTERNATIONAL_ORANGE_AEROSPACE,
    PERSIMMON,
    PERSIAN_ORANGE,
    BUFF,
    GAMBOGE,
    COSMIC_LATTE,
    AMBER,
    SAFFRON,
    LOST_LAMB,
    FINALLY_HEALING,
    CHOU,
    SERPENT_GREEN,
    ALDEHYDE_GREEN,
    CELADON,
    FELDGRAU,
    GASLIGHT_GREEN,
    COSMIC_SPECTRUM_GREEN,
    PHTHALO_GREEN,
    VIRIDIAN,
    OLO,
    MARRS_GREEN,
    CERULEAN,
    CERULEAN_GREEN,
    GLAUCOUS,
    YINMN_BLUE,
    KLEIN_BLUE,
    CERULEAN_BLUE,
    PIGEON_BLUE,
    PHTHALO_BLUE,
    LAVENDER,
    PERIWINKLE,
    ULTRAMARINE,
    INDIGO,
    AMETHYST,
    LAVENDER_FLORAL,
    WISTERIA,
    HELIOTROPE,
    DEEPLY_UNCOMFORTABLE,
    CERISE,
    MOUNTBATTEN_PINK,
    AUBERGINE,
    BAKER_MILLER_PINK,
    CRIMSON,
    ALIZARIN_CRIMSON,
    PIGEONS_BLOOD,
    SETTLED_GRIEF,
    SAFETY_BLACK,
    REAL_BLACK,
    TRUE_WHITE,
    REAL_WHITE,
    TRUE_BLACK,
    CAPUT_MORTUUM,
    EGYPTIAN_BLUE,
    HAN_BLUE,
    HAN_PURPLE,
    INDIAN_YELLOW,
    MAUVEINE,
    MAYA_BLUE,
    PRUSSIAN_BLUE,
    TYRIAN_PURPLE,
    OPAQUE_COUCHE,
]
