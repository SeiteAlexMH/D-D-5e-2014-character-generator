#Dungeons and Dragons random Character Generator
#By Alexandre Seite
import random
import math
import pdfrw
import background_gen
Scores = [0,0,0,0,0,0]
Mods = [0,0,0,0,0,0]
race_array = []
Player_dictionary = {'PlayerName':'',
                     'Race ':'',
                     'ClassLevel':'',
                     'Background':'',
                     'Alignment':'',
                     'STR':0,'STRmod':0,
                     'DEX':0,'DEXmod ':0,
                     'CON':0,'CONmod':0,
                     'INT':0,'INTmod':0,
                     'WIS':0,'WISmod':0,
                     'CHA':0,'CHamod':0,
                     'ProfBonus':2,
                     'Check Box 11':False,'ST Strength':0,
                     'Check Box 18':False,'ST Dexterity':0,
                     'Check Box 19':False,'ST Constitution':0,
                     'Check Box 20':False,'ST Intelligence':0,
                     'Check Box 21':False,'ST Wisdom':0,
                     'Check Box 22':False,'ST Charisma':0,
                     'Check Box 23':False,'Acrobatics':0,
                     'Check Box 24':False,'Animal':0,
                     'Check Box 25':False,'Arcana':0,
                     'Check Box 26':False,'Athletics':0,
                     'Check Box 27':False,'Deception ':0,
                     'Check Box 28':False,'History ':0,
                     'Check Box 29':False,'Insight':0,
                     'Check Box 30':False,'Intimidation':0,
                     'Check Box 31':False,'Investigation ':0,
                     'Check Box 32':False,'Medicine':0,
                     'Check Box 33':False,'Nature':0,
                     'Check Box 34':False,'Perception ':0,
                     'Check Box 35':False,'Performance':0,
                     'Check Box 36':False,'Persuasion':0,
                     'Check Box 37':False,'Religion':0,
                     'Check Box 38':False,'SleightofHand':0,
                     'Check Box 39':False,'Stealth ':0,
                     'Check Box 40':False,'Survival':0,
                     'Passive':0,
                     'Speed':0,
                     'Initiative':0,
                     'AC':10,
                     'HPMax':0,
                     'HD':'',
                     'HDTotal':1,
	             'ProficienciesLang':'',
	             'PersonalityTraits ':'',
	             'Ideals':'',
	       	     'Bonds':'',
	       	     'Flaws':'',
	       	     'Features and Traits':'',
	       	     'Feat+Traits':'',
	       	     'GP':0,
	             'Wpn Name':'',
        	     'Wpn1 AtkBonus':'',
        	     'Wpn1 Damage':'',
	       	     'Wpn Name 2':'',
        	     'Wpn2 AtkBonus ':'',
        	     'Wpn2 Damage ':'',
	       	     'Wpn Name 3':'',
	             'Wpn3 AtkBonus  ':'',
	             'Wpn3 Damage ':'',
        	     'Treasure':'',
	             'Equipment':'',
	             'Spellcasting Class 2':'',
	             'SpellcastingAbility 2':'',
	             'SpellSaveDC  2':'',
	             'SpellAtkBonus 2':''}

Skills = [['Acrobatics','23'],['Animal','24'],['Arcana','25'],['Athletics','26'],['Deception ','27'],['History ','28'],['Insight','29'],['Intimidation','30'],
	  ['Investigation ','31'],['Medicine','32'],['Nature','33'],['Perception ','34'],['Performance','35'],['Persuasion','36'],['Religion','37'],
	  ['SleightofHand','38'],['Stealth ','39'],['Survival','40']]

Common_races = [['Human',[1,1,1,1,1,1],30,['Common']],
         ['Dragonborn',[2,0,0,0,0,1],30,['Common','Draconic']],
         ['Dwarf'],['Elf'],['Gnome'],
         ['Half Elf',[0,0,0,0,0,2],30,['Common','Elvish']],
         ['Halfling'],
         ['Half Orc',[2,0,1,0,0,0],30,['Common','Orc']],
         ['Tiefling',[0,0,0,1,0,2],30,['Common','Infernal']]]

Dwarves = [['Hill Dwarf',[0,0,2,0,1,0],25,['Common','Dwarvish']],
         ['Mountain Dwarf',[2,0,2,0,0,0],25,['Common','Dwarvish']]]

Duergar = [['Duergar',[1,0,2,0,0,0],25,['Common','Dwarvish','Undercommon']]]

All_Elves = ['Dark Elf', 'High Elf', 'Wood Elf', 'Eladrin', 'Sea Elf', 'Shadar-Kai']

Elves = [['Dark Elf',[0,2,0,0,0,1],30,['Common','Elvish']],
         ['High Elf',[0,2,0,1,0,0],30,['Common','Elvish']],
         ['Wood Elf',[0,2,0,0,1,0],35,['Common','Elvish']]]

Elves_exotic = [['Eladrin',[0,2,0,0,0,1],30,['Common','Elvish']],
	 ['Sea Elf',[0,2,1,0,0,0],30,['Common','Elvish','Aquan']],
         ['Shadar-Kai',[0,2,1,0,0,0],30,['Common','Elvish']]]
	 
Gnomes = [['Forest Gnome',[0,1,0,2,0,0],25,['Common','Gnomish']],
         ['Rock Gnome',[0,0,1,2,0,0],25,['Common','Gnomish']]]

Gnomes_exotic = [['Svirfneblin',[0,1,0,2,0,0],25,['Common','Gnomish','Undercommon']]]

Halflings = [['Lightfoot Halfling',[0,2,0,0,0,1],25,['Common','Halfling']],
         ['Stout Halfling',[0,2,1,0,0,0],25,['Common','Halfling']]]

Halflings_exotic=[['Ghostwise Halfling',[0,2,0,0,1,0],25,['Common','Halfling']]]

Tieflings = [['Tiefling, Asmodeus',[0,0,0,1,0,2],30,['Common','Infernal']],
         ['Tiefling, Ballzebul',[0,0,0,1,0,2],30,['Common','Infernal']],
         ['Tiefling, Dispater',[0,1,0,0,0,2],30,['Common','Infernal']],
         ['Tiefling, Fierna',[0,0,0,0,1,2],30,['Common','Infernal']],
         ['Tiefling, Glasya',[0,1,0,0,0,2],30,['Common','Infernal']],
         ['Tiefling, levistus',[0,0,0,1,0,2],30,['Common','Infernal']],
         ['Tiefling, Mammon',[0,0,0,1,0,2],30,['Common','Infernal']],
         ['Tiefling, Mephistopheles',[0,0,0,1,0,2],30,['Common','Infernal']],
         ['Tiefling, Zariel',[1,0,0,0,0,2],30,['Common','Infernal']]]

Exotic_races = [['Aarakocra',[0,2,0,0,1,0],25,['Common','Aarakocra','Auran']],
	 ['Aasimar'],
	 ['Firbolg',[1,0,0,0,2,0],30,['Common','Elvish','Giant']],
	 ['Genasi'],
	 ['Goliath',[2,0,1,0,0,0],30,['Common','Giant']],
	 ['Gith'],
	 ['Kenku',[0,2,0,0,1,0],30,['Common','Auran']],
	 ['Lizardfolk',[0,0,2,0,1,0],30,['Common','Draconic']],
	 ['Tabaxi',[0,2,0,0,0,1],30,['Common']],
	 ['Tieflings'],
	 ['Triton',[1,0,1,0,0,1],30,['Common','Primordial']]]

Aasimars = [['Protector Aasimar',[0,0,0,0,1,2],30,['Common','Celestial']],
         ['Scourge Aasimar',[0,0,1,0,0,2],30,['Common','Celestial']],
         ['Fallen Aasimar',[1,0,0,0,0,2],30,['Common','Celestial']]]

Genasis = [['Air Genasi',[0,1,2,0,0,0],30,['Common','Primordial']],
         ['Earth Genasi',[1,0,2,0,0,0],30,['Common','Primordial']],
         ['Fire Genasi',[0,0,2,1,0,0],30,['Common','Primordial']],
         ['Water Genasi',[0,0,2,0,1,0],30,['Common','Primordial']]]

Giths = [['Githyanki',[2,0,0,1,0,0],30,['Common','Gith']],
         ['Githzerai',[0,0,0,1,2,0],30,['Common','Gith']]]

Monster_races = [['Bugbear',[2,1,0,0,0,0],30,['Common','Goblin']],
         ['Goblin',[0,2,1,0,0,0],30,['Common','Goblin']],
         ['Hobgoblin',[0,0,2,1,0,0],30,['Common','Goblin']],
         ['Kobold',[0,2,0,0,0,0],30,['Common','Draconic']],
         ['Orc',[2,0,1,0,0,0],30,['Common','Orc']],
         ['Yuan-ti',[0,0,0,1,0,2],30,['Common','Draconic','Abyssal']]]

races = []

All_backgrounds = ['Acolyte','Charlatan','Criminal','Entertainer','Folk Hero','Guild Artisan','Hermit','Noble','Outlander','Sage','Sailor','Soldier','Urchin']

Class_backgrounds = {'Artificer':['Guild Artisan','Sage','Noble'],
	'Barbarian':['Folk Hero','Outlander','Soldier'],
	'Bard':['Entertainer','Acolyte','Sage','Sailor'],
	'Cleric':['Acolyte','Noble','Soldier','Urchin'],
	'Druid':['Hermit','Outlander','Sage'],
	'Fighter':['Soldier','Sailor','Folk Hero'],
	'Monk':['Hermit','Urchin','Soldier'],
	'Paladin':['Acolyte','Sage','Noble','Soldier'],
	'Ranger':['Hermit','Outlander','Soldier','Folk Hero'],
	'Rogue':['Charlatan','Criminal','Urchin'],
	'Sorcerer':['Acolyte','Entertainer','Sage'],
	'Warlock':['Hermit','Criminal','Urchin'],
	'Wizard':['Sage','Noble','Acolyte']}

Backgrounds = {'Acolyte':[['Insight','29'],     ['Religion','37'],     2,15],
	'Charlatan':    [['Deception ','27'],   ['SleightofHand','38'],0,15],
	'Criminal':     [['Deception ','27'],   ['Stealth ','39'],     0,15],
	'Entertainer':  [['Acrobatics','23'],   ['Performance','35'],  0,15],
	'Folk Hero':    [['Animal','24'],       ['Survival','40'],     0,10],
	'Guild Artisan':[['Insight','29'],      ['Persuasion','36'],   1,15],
	'Hermit':       [['Medicine','32'],     ['Religion','37'],     1,5],
	'Noble':        [['History ','28'],     ['Persuasion','36'],   1,25],
	'Outlander':    [['Athletics','26'],    ['Survival','40'],     1,10],
	'Sage':         [['Arcana','25'],       ['History ','28'],     2,10],
	'Sailor':       [['Athletics','26'],    ['Perception ','34'],  0,10],
	'Soldier':      [['Athletics','26'],    ['Intimidation','30'], 0,10],
	'Urchin':       [['SleightofHand','38'],['Stealth ','39'],     0,10]}

Personality = []
Ideals = []
Bonds = []
Flaws = []

Languages = ['Common','Dwarvish','Elvish','Giant','Gnomish','Goblin','Halfling','Orc']
Exotic_language = ['Abyssal','Celestial','Deep Speech','Draconic','Infernal','Primordial','Sylvan','Undercommon']
Player_lang = []

All_Classes = ['Artificer','Barbarian','Bard','Cleric','Druid','Fighter','Monk','Paladin','Ranger','Rogue','Sorcerer','Warlock','Wizard']

Class_ability = {'STR':['Barbarian','Fighter','Monk','Ranger'],
	'DEX':['Ranger','Monk','Rogue','Bard'],
	'INT':['Artificer','Druid','Rogue','Wizard'],
	'WIS':['Cleric','Druid','Paladin','Warlock','Wizard'],
	'CHA':['Bard','Cleric','Paladin','Sorcerer','Warlock']}

Classes = {'Artificer':['d8',  8,['Constitution','19'],['Intelligence','20'],[2,2,5,8,9,10,11,15]],
	   'Barbarian':['d12',12,['Strength','11'],    ['Constitution','18'],[2,1,3,7,10,11,17]],
           'Bard'     :['d8',  8,['Dexterity','19'],   ['Charisma','22'],    [3,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17]],
           'Cleric'   :['d8',  8,['Wisdom','21'],      ['Charisma','22'],    [2,5,6,9,13,14]],
           'Druid'    :['d8',  8,['Intelligence','20'],['Wisdom','21'],      [2,1,2,6,9,10,11,14,17]],
           'Fighter'  :['d10',10,['Strength','11'],    ['Constitution','19'],[2,0,1,3,5,6,7,11,17]],
           'Monk'     :['d8',  8,['Strength','11'],    ['Dexterity','18'],   [2,0,3,5,6,14,16]],
           'Paladin'  :['d10',10,['Wisdom','21'],      ['Charisma','22'],    [2,3,6,7,9,13,14]],
           'Ranger'   :['d10',10,['Strength','11'],    ['Dexterity','18'],   [3,1,3,6,8,10,11,16,17]],
           'Rogue'    :['d8',  8,['Dexterity','18'],   ['Intelligence','20'],[4,0,3,4,6,7,8,11,12,13,15,16]],
           'Sorcerer' :['d6',  6,['Constitution','19'],['Charisma','22'],    [2,2,4,6,7,13,14]],
           'Warlock'  :['d8',  8,['Wisdom','21'],      ['Charisma','22'],    [2,2,4,5,7,8,10,14]],
           'Wizard'   :['d6',  6,['Intelligence','20'],['Wisdom','21'],      [2,2,5,6,8,9,14]]}

ANNOT_KEY = '/Annots'
ANNOT_FIELD_KEY = '/T'
ANNOT_VAL_KEY = '/V'
ANNOT_RECT_KEY = '/Rect'
SUBTYPE_KEY = '/Subtype'
WIDGET_SUBTYPE_KEY = '/Widget'

def fill_pdf(input_pdf_path, output_pdf_path, data_dict):
    template_pdf = pdfrw.PdfReader(input_pdf_path)
    for page in template_pdf.pages:
        annotations = page[ANNOT_KEY]
        for annotation in annotations:
            if annotation[SUBTYPE_KEY] == WIDGET_SUBTYPE_KEY:
                if annotation[ANNOT_FIELD_KEY]:
                    key = annotation[ANNOT_FIELD_KEY][1:-1]
                    if key in data_dict.keys():
                        if type(data_dict[key]) == bool:
                            if data_dict[key] == True:
                                annotation.update(pdfrw.PdfDict(
                                    AS=pdfrw.PdfName('Yes')))
                        else:
                            annotation.update(
                                pdfrw.PdfDict(V='{}'.format(data_dict[key]))
                            )
                            annotation.update(pdfrw.PdfDict(AP=''))
    template_pdf.Root.AcroForm.update(pdfrw.PdfDict(NeedAppearances=pdfrw.PdfObject('true')))
    pdfrw.PdfWriter().write(output_pdf_path, template_pdf)

Player_dictionary['PlayerName'] = input('player name? ')
print('What selection of races would you like?')
print('1) Only PHB  2) Only Volo and Mordenkainen  3) Only Monster')
print('4) Volo and Mordenkainen + Monsters  5) PHB + monster  6) PHB + Volo and Mordenkainen  7) All races')

races_parm = input()

if races_parm == '1':
	races = Common_races

elif races_parm == '2':
	races = Exotic_races
	races += Duergar + Gnomes_exotic + Halflings_exotic + [['Elves, exotic']]

elif races_parm == '3':
	races = Monster_races

elif races_parm == '4':
	races = Exotic_races + Monster_races
	races += Duergar + Gnomes_exotic + Halflings_exotic + [['Elves, exotic']]

elif races_parm == '5':
	races = Common_races + Monster_races

elif races_parm == '6':
	Common_races.pop()
	Dwarves += Duergar
	Elves += Elves_exotic
	Gnomes += Gnomes_exotic
	Halflings += Halflings_exotic
	races = Common_races + Exotic_races

else:
	Common_races.pop()
	Dwarves += Duergar
	Elves += Elves_exotic
	Gnomes += Gnomes_exotic
	Halflings += Halflings_exotic
	races = Common_races + Exotic_races + Monster_races

print('Include exotic language? Y/N')
Lang_parm = input().upper()

if Lang_parm == 'Y':
	Languages.extend(Exotic_language)
    
print('what type of score rolls do you want?')
print('1) 4d6 down the line.  2) 3d6 down line  3) Standard array random')
roll_parm = str(input())

print('Match background and class? Y/N')
Matching_background = input().upper()

print('Match Class to scores? Y/N')
Matching_class = input().upper()

i=0
if roll_parm == "1":
	while i < 6:
		temp = []
		y = 0
		while y < 4:
			temp.append(random.randint(1,6))
			y +=1
		Scores[i] = sum(temp)- min(temp)
		i+=1
elif roll_parm == "2":
	while i < 6:
		Scores[i] = background_gen.roll_dice(6,3)
		i+=1
else:
	array=[15,14,13,12,10,8]
	while i < 6:
		Scores[i] = array.pop(random.randint(0,len(array)-1))
		i+=1

race = random.randint(0,len(races)-1)
if races[race][0] == 'Dwarf':
	race_array = Dwarves[random.randint(0,len(Dwarves)-1)]
elif races[race][0] == 'Elf':
	race_array = Elves[random.randint(0,len(Elves)-1)]
elif races[race][0] == 'Elves, exotic':
	race_array = Elves_exotic[random.randint(0,len(Elves_exotic)-1)]
elif races[race][0] == 'Gnome':
	race_array = Gnomes[random.randint(0,len(Gnomes)-1)]
elif races[race][0] == 'Halfling':
	race_array = Halflings[random.randint(0,len(Halflings)-1)]
elif races[race][0] == 'Tieflings':
	race_array = Tieflings[random.randint(0,len(Tieflings)-1)]
elif races[race][0] == 'Aasimar':
	race_array = Aasimars[random.randint(0,len(Aasimars)-1)]
elif races[race][0] == 'Genasi':
	race_array = Genasis[random.randint(0,len(Genasis)-1)]
elif races[race][0] == 'Gith':
	race_array = Giths[random.randint(0,len(Giths)-1)]
else:
	race_array = races[race]

#Force race for testing
#race_array = ['Shadar-Kai',[0,2,1,0,0,0],30,['Common','Elvish']]

if race_array[0] == 'Half Elf':
	temp = [0,1,2,3,4]
	Scores[temp.pop(random.randint(0,len(temp)-1))] +=1
	Scores[temp.pop(random.randint(0,len(temp)-1))] +=1

i=0
while i < 6:
	Scores[i] += race_array[1][i]
	Mods[i] = int(math.floor((Scores[i]-10)/2))
	i+=1

Player_dictionary['STR']=Scores[0]
Player_dictionary['DEX']=Scores[1]
Player_dictionary['CON']=Scores[2]
Player_dictionary['INT']=Scores[3]
Player_dictionary['WIS']=Scores[4]
Player_dictionary['CHA']=Scores[5]

Player_dictionary['STRmod'] =Player_dictionary['ST Strength']=Player_dictionary['Athletics']=Mods[0]
Player_dictionary['DEXmod ']=Player_dictionary['ST Dexterity']=Player_dictionary['Acrobatics']=Player_dictionary['SleightofHand']=Player_dictionary['Stealth ']=Player_dictionary['Initiative']=Mods[1]
Player_dictionary['CONmod'] =Player_dictionary['ST Constitution']=Mods[2]
Player_dictionary['INTmod'] =Player_dictionary['ST Intelligence']=Player_dictionary['Arcana']=Player_dictionary['History ']= Player_dictionary['Investigation ']=Player_dictionary['Nature']=Player_dictionary['Religion']=Mods[3]
Player_dictionary['WISmod'] =Player_dictionary['ST Wisdom']=Player_dictionary['Animal']=Player_dictionary['Insight']= Player_dictionary['Medicine']=Player_dictionary['Perception ']=Player_dictionary['Survival']=Mods[4]
Player_dictionary['CHamod'] =Player_dictionary['ST Charisma']=Player_dictionary['Deception ']=Player_dictionary['Intimidation']=Player_dictionary['Performance']=Player_dictionary['Persuasion']=Mods[5]

Player_dictionary['Race ']=race_array[0]
Player_dictionary['Speed']=race_array[2]

if Player_dictionary['Race '] in All_Elves:
	Player_dictionary['Perception ']+=2
	Player_dictionary['Check Box 34']=True
elif Player_dictionary['Race '] == 'Half-orc':
	Player_dictionary['Intimidation']+=2
	Player_dictionary['Check Box 30']=True
elif Player_dictionary['Race '] == 'Goliath':
	Player_dictionary['Athletics']+=2
	Player_dictionary['Check Box 26']=True
elif Player_dictionary['Race '] == 'Kenku':
	kenku_skills=[['Acrobatics','23'],['Deception ','27'],['Stealth ','39'],['SleightofHand','38']]
	for i in range(2):
		skill=kenku_skills.pop(random.randint(0,len(kenku_skills)-1))
		Player_dictionary['Check Box '+skill[1]]=True
		Player_dictionary[skill[0]]+=2
elif Player_dictionary['Race '] == 'Tabaxi':
	Player_dictionary['Perception ']+=2
	Player_dictionary['Check Box 34']=True
	Player_dictionary['Stealth ']+=2
	Player_dictionary['Check Box 39']=True
elif Player_dictionary['Race '] == 'Bugbear':
	Player_dictionary['Stealth ']+=2
	Player_dictionary['Check Box 39']=True
elif Player_dictionary['Race '] == 'Lizardfolk':
	Lizardfolk_skills=[['Animal','24'],['Nature','33'],['Perception ','34'],['Stealth ','39'],['Survival','40']]
	for i in range(2):
		skill=Lizardfolk_skills.pop(random.randint(0,len(Lizardfolk_skills)-1))
		Player_dictionary['Check Box '+skill[1]]=True
		Player_dictionary[skill[0]]+=2
elif Player_dictionary['Race '] == 'Orc':
	Orc_skills=[['Animal','24'],['Insight','29'],['Intimidation','30'],['Medicine','32'],['Nature','33'],['Perception ','34'],['Survival','40']]
	for i in range(2):
		skill=Orc_skills.pop(random.randint(0,len(Orc_skills)-1))
		Player_dictionary['Check Box '+skill[1]]=True
		Player_dictionary[skill[0]]+=2

for language in race_array[3]:
	Player_lang.append(language)
	
if Player_dictionary['Race '] in ['Human','High Elf','Githyanki','Half Elf','Tabaxi']:
	Extra_language = False
	while not Extra_language:
		i = random.randint(0,len(Languages)-1)
		if Languages[i] not in Player_lang:
			Player_lang.append(Languages[i])
			Extra_language = True

Best_ability = 'STR'
if Player_dictionary['STR'] < Player_dictionary['DEX']:
	Best_ability = 'DEX'
if Player_dictionary[Best_ability] < Player_dictionary['INT']:
	Best_ability = 'INT'
if Player_dictionary[Best_ability] < Player_dictionary['WIS']:
	Best_ability = 'WIS'
if Player_dictionary[Best_ability] < Player_dictionary['CHA']:
	Best_ability = 'CHA'

if Matching_class == 'Y':
	classes = Class_ability[Best_ability][random.randint(0,len(Class_ability[Best_ability])-1)]
else:
	classes = All_Classes[random.randint(0,len(All_Classes)-1)]

#Force class for testing
#classes = 'Paladin'

Player_dictionary['ClassLevel']=classes
Player_dictionary['HD']=Classes[classes][0]
Player_dictionary['HPMax']=Player_dictionary['CONmod']+Classes[classes][1]
Player_dictionary['Check Box '+Classes[classes][2][1]]=True
Player_dictionary['ST '+ Classes[classes][2][0]]+=2
Player_dictionary['Check Box '+Classes[classes][3][1]]=True
Player_dictionary['ST '+ Classes[classes][3][0]]+=2

if Player_dictionary['Race '] == 'Hill Dwarf':
	Player_dictionary['HPMax']+=1

if Matching_background =='Y':
	length = len(Class_backgrounds[Player_dictionary['ClassLevel']])-1
	background = Class_backgrounds[Player_dictionary['ClassLevel']][random.randint(0,length)]
else:
	background = All_backgrounds[random.randint(0,len(Backgrounds)-1)]

Player_dictionary['Background'] = background
if not Player_dictionary['Check Box ' + Backgrounds[background][0][1]]:
	Player_dictionary['Check Box ' + Backgrounds[background][0][1]]=True
	Player_dictionary[Backgrounds[background][0][0]] += 2

if not Player_dictionary['Check Box ' + Backgrounds[background][1][1]]:
	Player_dictionary['Check Box ' + Backgrounds[background][1][1]]=True
	Player_dictionary[Backgrounds[background][1][0]] += 2

if  Backgrounds[background][2] > 0:
	lang_added = 0
	while lang_added < Backgrounds[background][2]:
		i = random.randint(0,len(Languages)-1)
		if Languages[i] not in Player_lang:
			Player_lang.append(Languages[i])
			lang_added +=1

Player_dictionary['ProficienciesLang'] += 'Languages: '
for language in Player_lang:
	Player_dictionary['ProficienciesLang'] += language +', '

Player_dictionary['ProficienciesLang'] = Player_dictionary['ProficienciesLang'].rstrip(', ')
Player_dictionary['ProficienciesLang'] += '\n'


Player_dictionary['GP'] += Backgrounds[background][3]

traits = open('Background/{}_traits'.format(Player_dictionary['Background']),'r')
for i in range(8):
	Personality.append(traits.readline())
for i in range(6):
	Ideals.append(traits.readline())
for i in range(6):
	Bonds.append(traits.readline())
for i in range(6):
	Flaws.append(traits.readline())

Player_dictionary['PersonalityTraits ']=Personality[random.randint(0,7)].rstrip()
Player_dictionary['Ideals']=Ideals[random.randint(0,5)].rstrip()
Player_dictionary['Bonds']=Bonds[random.randint(0,5)].rstrip()
Player_dictionary['Flaws']=Flaws[random.randint(0,5)].rstrip()

i=0
while i < Classes[classes][4][0]:
	skill=Skills[Classes[classes][4].pop(random.randint(1,len(Classes[classes][4])-1))]
	if not Player_dictionary['Check Box '+skill[1]]:
		Player_dictionary['Check Box '+skill[1]]=True
		Player_dictionary[skill[0]]+=2
		i+=1

if Player_dictionary['Race '] == 'Half Elf':
	i=0
	while i<2:
		Skills2 = Skills
		skill=Skills2.pop(random.randint(0,len(Skills2)-1))
		if not Player_dictionary['Check Box '+skill[1]]:
			Player_dictionary['Check Box '+skill[1]]=True
			Player_dictionary[skill[0]]+=2
			i+=1
elif Player_dictionary['Race '] == 'Githyanki':
	i=0
	while i<1:
		Skills2 = Skills
		skill=Skills2.pop(random.randint(0,len(Skills2)-1))
		if not Player_dictionary['Check Box '+skill[1]]:
			Player_dictionary['Check Box '+skill[1]]=True
			Player_dictionary[skill[0]]+=2
			i+=1

Player_dictionary['Passive'] = 10 + Player_dictionary['Perception ']

if Player_dictionary['Race '] == 'Human':
	pass
else:
	with open('Race_traits/{}_traits'.format(Player_dictionary['Race '])) as Racial_traits:
		for line in Racial_traits:
			Player_dictionary['Feat+Traits'] += line

with open('Background/{}_feature'.format(Player_dictionary['Background'])) as Background_feature:
	for line in Background_feature:
		Player_dictionary['Feat+Traits'] += line

with open('Equipment/{}_equipment'.format(Player_dictionary['Background'])) as Background_equipment:
	for line in Background_equipment:
		Player_dictionary['Equipment'] += line.rstrip()

with open('Equipment/{}_equipment'.format(Player_dictionary['ClassLevel'])) as Class_equipment:
	for line in Class_equipment:
		Player_dictionary['Equipment'] += line

if Player_dictionary['ClassLevel'] == 'Artificer':
	Player_dictionary['AC'] = 12 + Player_dictionary['DEXmod ']
elif Player_dictionary['ClassLevel'] == 'Barbarian':
	Player_dictionary['AC'] += Player_dictionary['DEXmod '] + Player_dictionary['CONmod']
elif Player_dictionary['ClassLevel'] == 'Monk':
	Player_dictionary['AC'] += Player_dictionary['DEXmod '] + Player_dictionary['WISmod']
elif Player_dictionary['ClassLevel'] == 'Cleric':
	Player_dictionary['AC'] = 16 + min([2,Player_dictionary['DEXmod ']])
elif Player_dictionary['ClassLevel'] in ['Fighter','Paladin']:
	Player_dictionary['AC'] = 15 + min([2,Player_dictionary['DEXmod ']])
elif Player_dictionary['ClassLevel'] in ['Sorcerer','Wizard']:
	Player_dictionary['AC'] += Player_dictionary['DEXmod ']
elif Player_dictionary['ClassLevel'] in ['Bard','Druid','Ranger','Rogue','Warlock']:
	Player_dictionary['AC'] = 11 + Player_dictionary['DEXmod ']

if Player_dictionary['ClassLevel'] == 'Artificer':
	Player_dictionary['Wpn Name'] = 'Mace'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn1 Damage'] = '1d6 + ' + str(Player_dictionary['STRmod']) + ' bludgeoning'
	Player_dictionary['Wpn Name 2'] = 'Handaxe'
	Player_dictionary['Wpn2 AtkBonus '] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn2 Damage '] = '1d6 + ' + str(Player_dictionary['STRmod']) + ' slashing'
	Player_dictionary['Wpn Name 3'] = 'Light Crossbow'
	Player_dictionary['Wpn3 AtkBonus  '] = 2 + Player_dictionary['DEXmod ']
	Player_dictionary['Wpn3 Damage '] = '1d8 + ' + str(Player_dictionary['DEXmod ']) + ' piercing'
	
elif Player_dictionary['ClassLevel'] == 'Barbarian':
	Player_dictionary['Wpn Name'] = 'Greataxe'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn1 Damage'] = '1d12 + ' + str(Player_dictionary['STRmod']) + ' slashing'
	Player_dictionary['Wpn Name 2'] = 'Handaxe'
	Player_dictionary['Wpn2 AtkBonus '] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn2 Damage '] = '1d6 + ' + str(Player_dictionary['STRmod']) + ' slashing'
	Player_dictionary['Wpn Name 3'] = 'Javelin'
	Player_dictionary['Wpn3 AtkBonus  '] = 2 + Player_dictionary['DEXmod ']
	Player_dictionary['Wpn3 Damage '] = '1d6 + ' + str(Player_dictionary['DEXmod ']) + ' piercing'

elif Player_dictionary['ClassLevel'] == 'Bard':
	Player_dictionary['Wpn Name'] = 'Rapier'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn1 Damage'] = '1d8 + ' + str(Player_dictionary['STRmod']) + ' piercing'
	Player_dictionary['Wpn Name 2'] = 'Dagger'
	Player_dictionary['Wpn2 AtkBonus '] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn2 Damage '] = '1d4 + ' + str(Player_dictionary['STRmod']) + ' slashing'

elif Player_dictionary['ClassLevel'] == 'Cleric':
	Player_dictionary['Wpn Name'] = 'Mace'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn1 Damage'] = '1d6 + ' + str(Player_dictionary['STRmod']) + ' bludgeoning'
	Player_dictionary['Wpn Name 2'] = 'Light Crossbow'
	Player_dictionary['Wpn2 AtkBonus '] = 2 + Player_dictionary['DEXmod ']
	Player_dictionary['Wpn2 Damage '] = '1d8 + ' + str(Player_dictionary['DEXmod ']) + ' piercing'

elif Player_dictionary['ClassLevel'] == 'Druid':
	Player_dictionary['Wpn Name'] = 'Scimitar'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn1 Damage'] = '1d6 + ' + str(Player_dictionary['STRmod']) + ' slashing'

elif Player_dictionary['ClassLevel'] == 'Fighter':
	Player_dictionary['Wpn Name'] = 'Longsword'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn1 Damage'] = '1d8 + ' + str(Player_dictionary['STRmod']) + ' slashing'
	Player_dictionary['Wpn Name 2'] = 'Light Crossbow'
	Player_dictionary['Wpn2 AtkBonus '] = 2 + Player_dictionary['DEXmod ']
	Player_dictionary['Wpn2 Damage '] = '1d8 + ' + str(Player_dictionary['DEXmod ']) + ' piercing'

elif Player_dictionary['ClassLevel'] == 'Monk':
	Player_dictionary['Wpn Name'] = 'Shortsword'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn1 Damage'] = '1d6 + ' + str(Player_dictionary['STRmod']) + ' slashing'
	Player_dictionary['Wpn Name 2'] = 'Darts'
	Player_dictionary['Wpn2 AtkBonus '] = 2 + Player_dictionary['DEXmod ']
	Player_dictionary['Wpn2 Damage '] = '1d4 + ' + str(Player_dictionary['DEXmod ']) + ' piercing'

elif Player_dictionary['ClassLevel'] == 'Paladin':
	Player_dictionary['Wpn Name'] = 'Morningstar'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn1 Damage'] = '1d8 + ' + str(Player_dictionary['STRmod']) + ' piercing'
	Player_dictionary['Wpn Name 2'] = 'Javelin'
	Player_dictionary['Wpn2 AtkBonus '] = 2 + Player_dictionary['DEXmod ']
	Player_dictionary['Wpn2 Damage '] = '1d6 + ' + str(Player_dictionary['DEXmod ']) + ' piercing'

elif Player_dictionary['ClassLevel'] == 'Ranger':
	Player_dictionary['Wpn Name'] = 'Shortsword'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn1 Damage'] = '1d6 + ' + str(Player_dictionary['STRmod']) + ' slashing'
	Player_dictionary['Wpn Name 2'] = 'Longbow'
	Player_dictionary['Wpn2 AtkBonus '] = 2 + Player_dictionary['DEXmod ']
	Player_dictionary['Wpn2 Damage '] = '1d8 + ' + str(Player_dictionary['DEXmod ']) + ' piercing'

elif Player_dictionary['ClassLevel'] == 'Rogue':
	Player_dictionary['Wpn Name'] = 'Rapier'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn1 Damage'] = '1d8 + ' + str(Player_dictionary['STRmod']) + ' piercing'
	Player_dictionary['Wpn Name 2'] = 'Shortbow'
	Player_dictionary['Wpn2 AtkBonus '] = 2 + Player_dictionary['DEXmod ']
	Player_dictionary['Wpn2 Damage '] = '1d6 + ' + str(Player_dictionary['DEXmod ']) + ' piercing'
	Player_dictionary['Wpn Name 3'] = 'Dagger'
	Player_dictionary['Wpn3 AtkBonus  '] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn3 Damage '] = '1d4 + ' + str(Player_dictionary['STRmod']) + ' piercing'

elif Player_dictionary['ClassLevel'] == 'Sorcerer':
	Player_dictionary['Wpn Name'] = 'Light Crossbow'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['DEXmod ']
	Player_dictionary['Wpn1 Damage'] = '1d8 + ' + str(Player_dictionary['DEXmod ']) + ' piercing'
	Player_dictionary['Wpn Name 2'] = 'Dagger'
	Player_dictionary['Wpn2 AtkBonus '] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn2 Damage '] = '1d4 + ' + str(Player_dictionary['STRmod']) + ' slashing'

elif Player_dictionary['ClassLevel'] == 'Warlock':
	Player_dictionary['Wpn Name'] = 'Light Crossbow'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['DEXmod ']
	Player_dictionary['Wpn1 Damage'] = '1d8 + ' + str(Player_dictionary['DEXmod ']) + ' piercing'
	Player_dictionary['Wpn Name 2'] = 'Spear'
	Player_dictionary['Wpn2 AtkBonus '] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn2 Damage '] = '1d6 + ' + str(Player_dictionary['STRmod']) + ' piercing'
	Player_dictionary['Wpn Name 3'] = 'Dagger'
	Player_dictionary['Wpn3 AtkBonus  '] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn3 Damage '] = '1d4 + ' + str(Player_dictionary['STRmod']) + ' slashing'

elif Player_dictionary['ClassLevel'] == 'Wizard':
	Player_dictionary['Wpn Name'] = 'Quarterstaff'
	Player_dictionary['Wpn1 AtkBonus'] = 2 + Player_dictionary['STRmod']
	Player_dictionary['Wpn1 Damage'] = '1d6 + ' + str(Player_dictionary['STRmod']) + ' blugeoning'

if Player_dictionary['ClassLevel'] in ['Artificer','Bard','Cleric','Druid','Paladin','Ranger','Sorcerer','Warlock','Wizard']:
	Player_dictionary['Spellcasting Class 2'] = Player_dictionary['ClassLevel']
	if Player_dictionary['ClassLevel'] in ['Bard','Paladin','Sorcerer','Warlock']:
		Player_dictionary['SpellcastingAbility 2'] = 'Charisma ' + str(Player_dictionary['CHA'])
		Player_dictionary['SpellSaveDC  2'] = 10 + Player_dictionary['CHamod']
		Player_dictionary['SpellAtkBonus 2'] =2 + Player_dictionary['CHamod']
	elif Player_dictionary['ClassLevel'] in ['Cleric','Druid','Ranger']:
		Player_dictionary['SpellcastingAbility 2'] = 'Wisdom ' + str(Player_dictionary['WIS'])
		Player_dictionary['SpellSaveDC  2'] = 10 + Player_dictionary['WISmod']
		Player_dictionary['SpellAtkBonus 2'] = 2 + Player_dictionary['WISmod']
	elif Player_dictionary['ClassLevel'] in ['Artificer','Wizard']:
		Player_dictionary['SpellcastingAbility 2'] = 'Intelligence ' + str(Player_dictionary['INT'])
		Player_dictionary['SpellSaveDC  2'] = 10 + Player_dictionary['INTmod']
		Player_dictionary['SpellAtkBonus 2'] = 2 + Player_dictionary['INTmod']
    
trinket = open('Equipment/Trinkets','r')
for i in range(random.randint(1,100)):
	Trinket_roll = trinket.readline()
Player_dictionary['Treasure'] += 'Trinket: ' + Trinket_roll.rstrip()

money = background_gen.create_background(Player_dictionary['PlayerName'],Player_dictionary['Race '],Player_dictionary['CHamod'],Player_dictionary['ClassLevel'],Player_dictionary['Background'])
Player_dictionary['GP'] += money

pdf_template = "DnD_5E_CharacterSheet_FormFillable.pdf"
pdf_output = "PDF outputs/"+Player_dictionary['PlayerName']+"_output.pdf"
fill_pdf(pdf_template, pdf_output, Player_dictionary)
