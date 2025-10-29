from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors

# Register Chinese font
pdfmetrics.registerFont(TTFont('SimSun', 'C:\\Windows\\Fonts\\simsun.ttc'))
# Register Arial font for pinyin
pdfmetrics.registerFont(TTFont('Arial', 'C:\\Windows\\Fonts\\arial.ttf'))

# Data for Chinese radicals
radicals = [
    {"num": 1, "char": "一", "pinyin": "yī", "meaning": "one", "illustration": "A single horizontal line, representing unity."},
    {"num": 2, "char": "丨", "pinyin": "gǔn", "meaning": "line", "illustration": "A vertical line, like a standing pole."},
    {"num": 3, "char": "丶", "pinyin": "zhǔ", "meaning": "dot", "illustration": "A small dot, like a period."},
    {"num": 4, "char": "丿", "pinyin": "piě", "meaning": "slash", "illustration": "A diagonal line from top right to bottom left."},
    {"num": 5, "char": "乙", "pinyin": "yǐ", "meaning": "second", "illustration": "A hook shape, like the second position."},
    {"num": 6, "char": "亅", "pinyin": "jué", "meaning": "hook", "illustration": "A vertical line with a hook at the bottom."},
    {"num": 7, "char": "二", "pinyin": "èr", "meaning": "two", "illustration": "Two horizontal lines stacked."},
    {"num": 8, "char": "亠", "pinyin": "tóu", "meaning": "lid", "illustration": "A horizontal line with a vertical line in the middle, like a lid."},
    {"num": 9, "char": "人", "pinyin": "rén", "meaning": "man", "illustration": "A figure of a person standing."},
    {"num": 10, "char": "儿", "pinyin": "ér", "meaning": "legs", "illustration": "Two legs walking."},
    {"num": 11, "char": "入", "pinyin": "rù", "meaning": "enter", "illustration": "A person entering a door."},
    {"num": 12, "char": "八", "pinyin": "bā", "meaning": "eight", "illustration": "A figure eight or split lines."},
    {"num": 13, "char": "冂", "pinyin": "jiōng", "meaning": "down box", "illustration": "An open box from the top."},
    {"num": 14, "char": "冖", "pinyin": "mì", "meaning": "over", "illustration": "A cover over something."},
    {"num": 15, "char": "冫", "pinyin": "bīng", "meaning": "ice", "illustration": "Ice crystals."},
    {"num": 16, "char": "几", "pinyin": "jī", "meaning": "table", "illustration": "A small table."},
    {"num": 17, "char": "凵", "pinyin": "kǎn", "meaning": "open box", "illustration": "An open container."},
    {"num": 18, "char": "刀", "pinyin": "dāo", "meaning": "knife", "illustration": "A knife blade."},
    {"num": 19, "char": "力", "pinyin": "lì", "meaning": "power", "illustration": "A muscle or strength symbol."},
    {"num": 20, "char": "勹", "pinyin": "bāo", "meaning": "wrap", "illustration": "Wrapping arms."},
    {"num": 21, "char": "匕", "pinyin": "bǐ", "meaning": "spoon", "illustration": "A spoon shape."},
    {"num": 22, "char": "匚", "pinyin": "fāng", "meaning": "right open box", "illustration": "A box open on the right."},
    {"num": 23, "char": "匸", "pinyin": "xǐ", "meaning": "hiding enclosure", "illustration": "A hidden enclosure."},
    {"num": 24, "char": "十", "pinyin": "shí", "meaning": "ten", "illustration": "A cross, like ten."},
    {"num": 25, "char": "卜", "pinyin": "bǔ", "meaning": "mysticism", "illustration": "A divination symbol."},
    {"num": 26, "char": "卩", "pinyin": "jié", "meaning": "seal", "illustration": "A seal impression."},
    {"num": 27, "char": "厂", "pinyin": "hǎn", "meaning": "cliff", "illustration": "A cliff edge."},
    {"num": 28, "char": "厶", "pinyin": "sī", "meaning": "private", "illustration": "A private mark."},
    {"num": 29, "char": "又", "pinyin": "yòu", "meaning": "again", "illustration": "A hand again."},
    {"num": 30, "char": "口", "pinyin": "kǒu", "meaning": "mouth", "illustration": "An open mouth."},
    {"num": 31, "char": "囗", "pinyin": "wéi", "meaning": "enclosure", "illustration": "A square enclosure."},
    {"num": 32, "char": "土", "pinyin": "tǔ", "meaning": "earth", "illustration": "A mound of earth."},
    {"num": 33, "char": "士", "pinyin": "shì", "meaning": "scholar", "illustration": "A scholar's hat."},
    {"num": 34, "char": "夂", "pinyin": "zhǐ", "meaning": "go", "illustration": "Walking slowly."},
    {"num": 35, "char": "夊", "pinyin": "suī", "meaning": "go slowly", "illustration": "Slow walking."},
    {"num": 36, "char": "夕", "pinyin": "xī", "meaning": "evening", "illustration": "Sunset."},
    {"num": 37, "char": "大", "pinyin": "dà", "meaning": "big", "illustration": "A big person."},
    {"num": 38, "char": "女", "pinyin": "nǚ", "meaning": "woman", "illustration": "A woman sitting."},
    {"num": 39, "char": "子", "pinyin": "zǐ", "meaning": "child", "illustration": "A child."},
    {"num": 40, "char": "宀", "pinyin": "mián", "meaning": "roof", "illustration": "A house roof."},
    {"num": 41, "char": "寸", "pinyin": "cùn", "meaning": "inch", "illustration": "A hand with inch."},
    {"num": 42, "char": "小", "pinyin": "xiǎo", "meaning": "small", "illustration": "Small dots."},
    {"num": 43, "char": "尢", "pinyin": "wāng", "meaning": "lame", "illustration": "A lame leg."},
    {"num": 44, "char": "尸", "pinyin": "shī", "meaning": "corpse", "illustration": "A body lying."},
    {"num": 45, "char": "屮", "pinyin": "chè", "meaning": "sprout", "illustration": "A plant sprout."},
    {"num": 46, "char": "山", "pinyin": "shān", "meaning": "mountain", "illustration": "Mountain peaks."},
    {"num": 47, "char": "巛", "pinyin": "chuān", "meaning": "river", "illustration": "Winding river."},
    {"num": 48, "char": "工", "pinyin": "gōng", "meaning": "work", "illustration": "Tools for work."},
    {"num": 49, "char": "己", "pinyin": "jǐ", "meaning": "oneself", "illustration": "Self coiled."},
    {"num": 50, "char": "巾", "pinyin": "jīn", "meaning": "turban", "illustration": "A cloth turban."},
    {"num": 51, "char": "干", "pinyin": "gān", "meaning": "dry", "illustration": "Dry shield."},
    {"num": 52, "char": "幺", "pinyin": "yāo", "meaning": "short thread", "illustration": "Short thread."},
    {"num": 53, "char": "广", "pinyin": "yǎn", "meaning": "dotted cliff", "illustration": "Cliff with dots."},
    {"num": 54, "char": "廴", "pinyin": "yǐn", "meaning": "long stride", "illustration": "Long step."},
    {"num": 55, "char": "廾", "pinyin": "gǒng", "meaning": "two hands", "illustration": "Two hands."},
    {"num": 56, "char": "弋", "pinyin": "yì", "meaning": "shoot", "illustration": "Arrow shooting."},
    {"num": 57, "char": "弓", "pinyin": "gōng", "meaning": "bow", "illustration": "A bow."},
    {"num": 58, "char": "彐", "pinyin": "jì", "meaning": "snout", "illustration": "Pig snout."},
    {"num": 59, "char": "彡", "pinyin": "shān", "meaning": "bristle", "illustration": "Hair bristles."},
    {"num": 60, "char": "彳", "pinyin": "chì", "meaning": "step", "illustration": "First step."},
    {"num": 61, "char": "心", "pinyin": "xīn", "meaning": "heart", "illustration": "A heart shape."},
    {"num": 62, "char": "戈", "pinyin": "gē", "meaning": "halberd", "illustration": "A halberd weapon."},
    {"num": 63, "char": "戶", "pinyin": "hù", "meaning": "door", "illustration": "A door."},
    {"num": 64, "char": "手", "pinyin": "shǒu", "meaning": "hand", "illustration": "A hand."},
    {"num": 65, "char": "支", "pinyin": "zhī", "meaning": "branch", "illustration": "Tree branch."},
    {"num": 66, "char": "攴", "pinyin": "pū", "meaning": "rap", "illustration": "Striking hand."},
    {"num": 67, "char": "文", "pinyin": "wén", "meaning": "script", "illustration": "Written script."},
    {"num": 68, "char": "斗", "pinyin": "dǒu", "meaning": "dipper", "illustration": "A measuring dipper."},
    {"num": 69, "char": "斤", "pinyin": "jīn", "meaning": "axe", "illustration": "An axe."},
    {"num": 70, "char": "方", "pinyin": "fāng", "meaning": "square", "illustration": "A square shape."},
    {"num": 71, "char": "无", "pinyin": "wú", "meaning": "not", "illustration": "Not present."},
    {"num": 72, "char": "日", "pinyin": "rì", "meaning": "sun", "illustration": "The sun."},
    {"num": 73, "char": "曰", "pinyin": "yuē", "meaning": "say", "illustration": "Speaking mouth."},
    {"num": 74, "char": "月", "pinyin": "yuè", "meaning": "moon", "illustration": "The moon."},
    {"num": 75, "char": "木", "pinyin": "mù", "meaning": "tree", "illustration": "A tree."},
    {"num": 76, "char": "欠", "pinyin": "qiàn", "meaning": "lack", "illustration": "Yawning mouth."},
    {"num": 77, "char": "止", "pinyin": "zhǐ", "meaning": "stop", "illustration": "Stopping foot."},
    {"num": 78, "char": "歹", "pinyin": "dǎi", "meaning": "death", "illustration": "Evil remains."},
    {"num": 79, "char": "殳", "pinyin": "shū", "meaning": "weapon", "illustration": "A club."},
    {"num": 80, "char": "毋", "pinyin": "wú", "meaning": "do not", "illustration": "Do not symbol."},
    {"num": 81, "char": "比", "pinyin": "bǐ", "meaning": "compare", "illustration": "Comparing two."},
    {"num": 82, "char": "毛", "pinyin": "máo", "meaning": "fur", "illustration": "Animal fur."},
    {"num": 83, "char": "氏", "pinyin": "shì", "meaning": "clan", "illustration": "Clan symbol."},
    {"num": 84, "char": "气", "pinyin": "qì", "meaning": "steam", "illustration": "Rising steam."},
    {"num": 85, "char": "水", "pinyin": "shuǐ", "meaning": "water", "illustration": "Flowing water."},
    {"num": 86, "char": "火", "pinyin": "huǒ", "meaning": "fire", "illustration": "Flames."},
    {"num": 87, "char": "爪", "pinyin": "zhǎo", "meaning": "claw", "illustration": "Animal claws."},
    {"num": 88, "char": "父", "pinyin": "fù", "meaning": "father", "illustration": "A father figure."},
    {"num": 89, "char": "爻", "pinyin": "yáo", "meaning": "double x", "illustration": "Crossed lines."},
    {"num": 90, "char": "爿", "pinyin": "qiáng", "meaning": "half tree trunk", "illustration": "Half trunk."},
    {"num": 91, "char": "片", "pinyin": "piàn", "meaning": "slice", "illustration": "A slice."},
    {"num": 92, "char": "牙", "pinyin": "yá", "meaning": "fang", "illustration": "Sharp teeth."},
    {"num": 93, "char": "牛", "pinyin": "niú", "meaning": "cow", "illustration": "A cow."},
    {"num": 94, "char": "犬", "pinyin": "quǎn", "meaning": "dog", "illustration": "A dog."},
    {"num": 95, "char": "玄", "pinyin": "xuán", "meaning": "profound", "illustration": "Deep mystery."},
    {"num": 96, "char": "玉", "pinyin": "yù", "meaning": "jade", "illustration": "Jade stone."},
    {"num": 97, "char": "瓜", "pinyin": "guā", "meaning": "melon", "illustration": "A melon."},
    {"num": 98, "char": "瓦", "pinyin": "wǎ", "meaning": "tile", "illustration": "Roof tiles."},
    {"num": 99, "char": "甘", "pinyin": "gān", "meaning": "sweet", "illustration": "Sweet taste."},
    {"num": 100, "char": "生", "pinyin": "shēng", "meaning": "life", "illustration": "Growing plant."},
    {"num": 101, "char": "用", "pinyin": "yòng", "meaning": "use", "illustration": "Using a tool."},
    {"num": 102, "char": "田", "pinyin": "tián", "meaning": "field", "illustration": "Rice field."},
    {"num": 103, "char": "疋", "pinyin": "pǐ", "meaning": "bolt of cloth", "illustration": "Cloth bolt."},
    {"num": 104, "char": "疒", "pinyin": "nè", "meaning": "sickness", "illustration": "Sick in bed."},
    {"num": 105, "char": "癶", "pinyin": "bō", "meaning": "dotted tent", "illustration": "Tent with dots."},
    {"num": 106, "char": "白", "pinyin": "bái", "meaning": "white", "illustration": "White color."},
    {"num": 107, "char": "皮", "pinyin": "pí", "meaning": "skin", "illustration": "Animal skin."},
    {"num": 108, "char": "皿", "pinyin": "mǐn", "meaning": "dish", "illustration": "A dish."},
    {"num": 109, "char": "目", "pinyin": "mù", "meaning": "eye", "illustration": "An eye."},
    {"num": 110, "char": "矛", "pinyin": "máo", "meaning": "spear", "illustration": "A spear."},
    {"num": 111, "char": "矢", "pinyin": "shǐ", "meaning": "arrow", "illustration": "An arrow."},
    {"num": 112, "char": "石", "pinyin": "shí", "meaning": "stone", "illustration": "A stone."},
    {"num": 113, "char": "示", "pinyin": "shì", "meaning": "spirit", "illustration": "Spiritual altar."},
    {"num": 114, "char": "禸", "pinyin": "róu", "meaning": "track", "illustration": "Animal tracks."},
    {"num": 115, "char": "禾", "pinyin": "hé", "meaning": "grain", "illustration": "Grain stalks."},
    {"num": 116, "char": "穴", "pinyin": "xué", "meaning": "cave", "illustration": "A cave."},
    {"num": 117, "char": "立", "pinyin": "lì", "meaning": "stand", "illustration": "Standing tall."},
    {"num": 118, "char": "竹", "pinyin": "zhú", "meaning": "bamboo", "illustration": "Bamboo stalks."},
    {"num": 119, "char": "米", "pinyin": "mǐ", "meaning": "rice", "illustration": "Rice grains."},
    {"num": 120, "char": "糸", "pinyin": "mì", "meaning": "silk", "illustration": "Silk threads."},
    {"num": 121, "char": "缶", "pinyin": "fǒu", "meaning": "jar", "illustration": "A jar."},
    {"num": 122, "char": "网", "pinyin": "wǎng", "meaning": "net", "illustration": "A net."},
    {"num": 123, "char": "羊", "pinyin": "yáng", "meaning": "sheep", "illustration": "A sheep."},
    {"num": 124, "char": "羽", "pinyin": "yǔ", "meaning": "feather", "illustration": "Bird feathers."},
    {"num": 125, "char": "老", "pinyin": "lǎo", "meaning": "old", "illustration": "Old person."},
    {"num": 126, "char": "而", "pinyin": "ér", "meaning": "and", "illustration": "Connecting."},
    {"num": 127, "char": "耒", "pinyin": "lěi", "meaning": "plow", "illustration": "A plow."},
    {"num": 128, "char": "耳", "pinyin": "ěr", "meaning": "ear", "illustration": "An ear."},
    {"num": 129, "char": "聿", "pinyin": "yù", "meaning": "brush", "illustration": "A writing brush."},
    {"num": 130, "char": "肉", "pinyin": "ròu", "meaning": "meat", "illustration": "Meat chunks."},
    {"num": 131, "char": "臣", "pinyin": "chén", "meaning": "minister", "illustration": "A minister."},
    {"num": 132, "char": "自", "pinyin": "zì", "meaning": "self", "illustration": "Self nose."},
    {"num": 133, "char": "至", "pinyin": "zhì", "meaning": "arrive", "illustration": "Arrival arrow."},
    {"num": 134, "char": "臼", "pinyin": "jiù", "meaning": "mortar", "illustration": "A mortar."},
    {"num": 135, "char": "舌", "pinyin": "shé", "meaning": "tongue", "illustration": "A tongue."},
    {"num": 136, "char": "舛", "pinyin": "chuǎn", "meaning": "oppose", "illustration": "Opposing directions."},
    {"num": 137, "char": "舟", "pinyin": "zhōu", "meaning": "boat", "illustration": "A boat."},
    {"num": 138, "char": "艮", "pinyin": "gèn", "meaning": "stopping", "illustration": "Stopping eye."},
    {"num": 139, "char": "色", "pinyin": "sè", "meaning": "color", "illustration": "Colors."},
    {"num": 140, "char": "艸", "pinyin": "cǎo", "meaning": "grass", "illustration": "Grass plants."},
    {"num": 141, "char": "虍", "pinyin": "hū", "meaning": "tiger", "illustration": "A tiger."},
    {"num": 142, "char": "虫", "pinyin": "chóng", "meaning": "insect", "illustration": "An insect."},
    {"num": 143, "char": "血", "pinyin": "xuè", "meaning": "blood", "illustration": "Blood drops."},
    {"num": 144, "char": "行", "pinyin": "xíng", "meaning": "walk enclosure", "illustration": "Walking path."},
    {"num": 145, "char": "衣", "pinyin": "yī", "meaning": "clothes", "illustration": "Clothing."},
    {"num": 146, "char": "襾", "pinyin": "yà", "meaning": "west", "illustration": "Western view."},
    {"num": 147, "char": "見", "pinyin": "jiàn", "meaning": "see", "illustration": "An eye seeing."},
    {"num": 148, "char": "角", "pinyin": "jiǎo", "meaning": "horn", "illustration": "Animal horns."},
    {"num": 149, "char": "言", "pinyin": "yán", "meaning": "speech", "illustration": "Speaking words."},
    {"num": 150, "char": "谷", "pinyin": "gǔ", "meaning": "valley", "illustration": "A valley."},
    {"num": 151, "char": "豆", "pinyin": "dòu", "meaning": "bean", "illustration": "Beans."},
    {"num": 152, "char": "豕", "pinyin": "shǐ", "meaning": "pig", "illustration": "A pig."},
    {"num": 153, "char": "豸", "pinyin": "zhì", "meaning": "badger", "illustration": "A badger."},
    {"num": 154, "char": "貝", "pinyin": "bèi", "meaning": "shell", "illustration": "Shells."},
    {"num": 155, "char": "赤", "pinyin": "chì", "meaning": "red", "illustration": "Red color."},
    {"num": 156, "char": "走", "pinyin": "zǒu", "meaning": "run", "illustration": "Running feet."},
    {"num": 157, "char": "足", "pinyin": "zú", "meaning": "foot", "illustration": "A foot."},
    {"num": 158, "char": "身", "pinyin": "shēn", "meaning": "body", "illustration": "A body."},
    {"num": 159, "char": "車", "pinyin": "chē", "meaning": "cart", "illustration": "A cart."},
    {"num": 160, "char": "辛", "pinyin": "xīn", "meaning": "bitter", "illustration": "Bitter taste."},
    {"num": 161, "char": "辰", "pinyin": "chén", "meaning": "morning", "illustration": "Morning star."},
    {"num": 162, "char": "辵", "pinyin": "chuò", "meaning": "walk", "illustration": "Walking."},
    {"num": 163, "char": "邑", "pinyin": "yì", "meaning": "city", "illustration": "A city."},
    {"num": 164, "char": "酉", "pinyin": "yǒu", "meaning": "wine", "illustration": "Wine jar."},
    {"num": 165, "char": "釆", "pinyin": "biàn", "meaning": "distinguish", "illustration": "Distinguishing."},
    {"num": 166, "char": "里", "pinyin": "lǐ", "meaning": "village", "illustration": "A village."},
    {"num": 167, "char": "金", "pinyin": "jīn", "meaning": "gold", "illustration": "Gold metal."},
    {"num": 168, "char": "長", "pinyin": "cháng", "meaning": "long", "illustration": "Long hair."},
    {"num": 169, "char": "門", "pinyin": "mén", "meaning": "gate", "illustration": "A gate."},
    {"num": 170, "char": "阜", "pinyin": "fù", "meaning": "mound", "illustration": "A hill."},
    {"num": 171, "char": "隶", "pinyin": "lì", "meaning": "slave", "illustration": "A slave."},
    {"num": 172, "char": "隹", "pinyin": "zhuī", "meaning": "short tailed bird", "illustration": "A bird."},
    {"num": 173, "char": "雨", "pinyin": "yǔ", "meaning": "rain", "illustration": "Rain drops."},
    {"num": 174, "char": "靑", "pinyin": "qīng", "meaning": "blue", "illustration": "Blue color."},
    {"num": 175, "char": "非", "pinyin": "fēi", "meaning": "wrong", "illustration": "Wrong sign."},
    {"num": 176, "char": "面", "pinyin": "miàn", "meaning": "face", "illustration": "A face."},
    {"num": 177, "char": "革", "pinyin": "gé", "meaning": "leather", "illustration": "Leather."},
    {"num": 178, "char": "韋", "pinyin": "wéi", "meaning": "tanned leather", "illustration": "Tanned leather."},
    {"num": 179, "char": "韭", "pinyin": "jiǔ", "meaning": "leek", "illustration": "Leek plant."},
    {"num": 180, "char": "音", "pinyin": "yīn", "meaning": "sound", "illustration": "Sound waves."},
    {"num": 181, "char": "頁", "pinyin": "yè", "meaning": "leaf", "illustration": "A page."},
    {"num": 182, "char": "風", "pinyin": "fēng", "meaning": "wind", "illustration": "Wind blowing."},
    {"num": 183, "char": "飛", "pinyin": "fēi", "meaning": "fly", "illustration": "Flying."},
    {"num": 184, "char": "食", "pinyin": "shí", "meaning": "eat", "illustration": "Eating."},
    {"num": 185, "char": "首", "pinyin": "shǒu", "meaning": "head", "illustration": "A head."},
    {"num": 186, "char": "香", "pinyin": "xiāng", "meaning": "fragrant", "illustration": "Fragrant smell."},
    {"num": 187, "char": "馬", "pinyin": "mǎ", "meaning": "horse", "illustration": "A horse."},
    {"num": 188, "char": "骨", "pinyin": "gǔ", "meaning": "bone", "illustration": "Bones."},
]

doc = SimpleDocTemplate("chinese_radicals.pdf", pagesize=letter)
styles = getSampleStyleSheet()
title_style = styles['Heading1']
char_style = ParagraphStyle('Char', fontSize=48, alignment=1, fontName='SimSun')
pinyin_style = ParagraphStyle('Pinyin', fontSize=14, fontName='Arial')
meaning_style = styles['Normal']
illustration_style = styles['Italic']
grey_style = ParagraphStyle('Grey', fontSize=24, textColor=colors.lightgrey, fontName='SimSun', alignment=1)

story = []
counter = 0
for radical in radicals:
    story.append(Paragraph(f"Radical {radical['num']}", title_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph(radical['char'], char_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph(f"Pinyin: {radical['pinyin']}", pinyin_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph(f"Meaning: {radical['meaning']}", meaning_style))
    story.append(Spacer(1, 6))
    story.append(Paragraph(f"Illustration: {radical['illustration']}", illustration_style))
    story.append(Spacer(1, 6))
    # Practice boxes with grey characters
    data = [[Paragraph(radical['char'], grey_style) for _ in range(8)]]
    table = Table(data, colWidths=[1*inch]*8, rowHeights=[1*inch])
    table.setStyle(TableStyle([('GRID', (0,0), (-1,-1), 1, colors.black), ('VALIGN', (0,0), (-1,-1), 'MIDDLE')]))
    story.append(table)
    counter += 1
    if counter % 3 == 0:
        story.append(PageBreak())
    else:
        story.append(Spacer(1, 24))

doc.build(story)