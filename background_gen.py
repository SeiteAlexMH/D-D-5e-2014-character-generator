#this is your life
import random
dwarves_elves = ['Hill Dwarf','Mountain Dwarf','Duergar','Dark Elf','Eladrin','High Elf','Sea Elf','Shadar-Kai','Wood Elf']
Tieflings = ['Tiefling','Tiefling, Asmodeus','Tiefling, Ballzebul','Tiefling, Dispater','Tiefling, Fierna','Tiefling, Glasya','Tiefling, levistus','Tiefling, Mammon','Tiefling, Mephistopheles','Tiefling, Zariel']

def cause_of_death():
	cause = random.randint(1,12)
	if cause == 1:
		return('Unknown cause')
	elif cause == 2:
		return('Murdered')
	elif cause == 3:
		return('Killed in battle')
	elif cause == 4:
		return('Accident related to occupation')
	elif cause == 5:
		return('Accident unrelated to occupation')
	elif cause == 6 or cause == 7:
		return('Natural cause')
	elif cause == 8:
		return('Apparent suicide')
	elif cause == 9:
		return('Torn by an animal or natural disaster')
	elif cause == 10:
		return('Consumed by a monster')
	elif cause == 11:
		return('Executed for a crime or tortured to death')
	else:
		return('Bizarre event')

def roll_dice(dice_size,dice_count):
	output = 0
	for i in range(dice_count):
		output += random.randint(1,dice_size)
	return(output)

def rand_years(max_years):
	years = random.randint(1,max_years)
	if years == 1:
		return('a year')
	else: 
		return(str(years) + ' years')

def create_background(Character_name,Character_race,Charisma_mod,Character_class,Character_background):
	new_sheet = open('PDF outputs/{}_this_is_your_life.txt'.format(Character_name),'w')
	Parentage = random.randint(1,100)
	if Parentage < 96:
		new_sheet.write('You know who your parents are or were.\n')
		Parents = random.randint(1,8)
		if Character_race == 'Half-elf':
			if Parents == 6:
				new_sheet.write('One parent was an elf and the other a half-elf.\n')
			elif Parents == 7:
				new_sheet.write('One parent was a human and the other a half-elf.\n')
			elif Parents == 8:
				new_sheet.write('Both parents were half-elves.\n')
			else:
				new_sheet.write('One parent was an elf and the other a human.\n')
		if Character_race == 'Half-orc':
			if Parents in range(1,3) :
				new_sheet.write('One parent was an Orc and the other a human.\n')
			elif Parents in range(4,5):
				new_sheet.write('One parent was an orc and the other a half-orc.\n')
			elif Parents in range(6,7):
				new_sheet.write('One parent was a human and the other a half-orc.\n')
			else:
				new_sheet.write('Both parents were half-orcs.\n')
		if Character_race in Tieflings:
			if Parents in range(1,4):
				new_sheet.write('Both parents were human, their infernal heritage dormant until you came along.\n')
			elif Parents in range(5,6):
				new_sheet.write('One parent was a tiefling and the other was a human.\n')
			elif Parents == 7:
				new_sheet.write('One parent was a tiefling and the other was a devil.\n')
			else:
				new_sheet.write('One parent was a human and the other was a devil.\n')
	else:
		new_sheet.write('You do not know who your parents were.\n')

	birthplace = random.randint(1,100)
	if birthplace in range(1,50):
		new_sheet.write('You were born at Home.\n')
	elif birthplace in range(51,55):
		new_sheet.write('You were born at the home of a family friend.\n')
	elif birthplace in range(56,63):
		new_sheet.write('You were born at the home of a healer or midwife.\n')
	elif birthplace in range(64,65):
		new_sheet.write('You were born in a carriage, cart, or wagon.\n')
	elif birthplace in range(66,68):
		new_sheet.write('You were born in a barn, shed, or other outbuilding.\n')
	elif birthplace in range(69,70):
		new_sheet.write('You were born in a cave.\n')
	elif birthplace in range(71,72):
		new_sheet.write('You were born in a field.\n')
	elif birthplace in range(73,74):
		new_sheet.write('You were born in a forest.\n')
	elif birthplace in range(75,77):
		new_sheet.write('You were born in a temple.\n')
	elif birthplace == 78:
		new_sheet.write('You were born on a battlefield.\n')
	elif birthplace in range(79,80):
		new_sheet.write('You were born in an alley or street.\n')
	elif birthplace in range(81,82):
		new_sheet.write('You were born in a brothel, tavern, or inn.\n')
	elif birthplace in range(83,84):
		new_sheet.write('You were born in a castle, keep, tower, or palace.\n')
	elif birthplace == 85:
		new_sheet.write('You were born in a sewer or rubbish heap.\n')
	elif birthplace in range(86,88):
		new_sheet.write('You were born among people of a different race.\n')
	elif birthplace in range(89,91):
		new_sheet.write('You were born on board of a boat or a ship.\n')
	elif birthplace in range(92,93):
		new_sheet.write('You were born in a prison or the headquarters of a secret organization.\n')
	elif birthplace in range(94,95):
		new_sheet.write("You were born in a sage's laboratory.\n")
	elif birthplace == 96:
		new_sheet.write('You were born in the Feywild.\n')
	elif birthplace == 97:
		new_sheet.write('You were born in the Shadowfell.\n')
	elif birthplace == 98:
		new_sheet.write('You were born on tyhe Astral Plane or the Ethereal Plane.\n')
	elif birthplace == 99:
		new_sheet.write('You were born on an Inner Plane of your choice.\n')
	else:
		new_sheet.write('You were born on an Outer Plane of your choice.\n')

	sibling_roll = random.randint(1,10)
	sibling_count = 0
	if Character_race in dwarves_elves:
		sibling_roll += -2
	if sibling_roll < 3:
		new_sheet.write('You are an only child.\n')
	else:
		if sibling_roll in range (3,4):
			sibling_count=random.randint(1,3)
		elif sibling_roll in range(5,6):
			sibling_count=random.randint(1,4) + 1
		elif sibling_roll in range(7,8):
			sibling_count = random.randint(1,6) + 2
		else:
			sibling_count = random.randint(1,8) + 3
		new_sheet.write('You have '+str(sibling_count)+' siblings:\n')
	if sibling_count > 0:
		for i in range(sibling_count):
			new_sheet.write(str(i+1)+': ')
			age = roll_dice(6,2)
			if age == 2:
				new_sheet.write('A twin, triplet, or Quadruplet, ')
			elif age in range(3,7):
				new_sheet.write('An older sibling, ')
			else:
				new_sheet.write('A younger sibling, ')
			alignment = roll_dice(6,3)
			flip = random.randint(1,2)
			if alignment == 3:
				if flip == 1:
					new_sheet.write('a Chaotic Evil ')
				else:
					new_sheet.write('a Chaotic Neutral ')
			elif alignment in range(4,5):
				new_sheet.write('a Lawful Evil ')
			elif alignment in range(6,8):
				new_sheet.write('a Neutral Evil ')
			elif alignment in range(9,12):
				new_sheet.write('a Neutral ')
			elif alignment in range(13,15):
				new_sheet.write('a Neutral Good ')
			elif alignment in range(16,17):
				if flip == 1:
					new_sheet.write('a Lawful Good ')
				else:
					new_sheet.write('a Lawful Neutral ')
			else:
				if flip == 1:
					new_sheet.write('a Chaotic Good ')
				else:
					new_sheet.write('a Chaotic Neutral ')

			occupation = random.randint(1,100)
			if occupation in range(1,5):
				new_sheet.write('Academic, ')
			elif occupation in range(6,10):
				npc_classes = random.randint(1,100)
				if npc_classes in range(1,7):
					new_sheet.write('adventuring Barbarian, ')
				elif npc_classes in range(8,14):
					new_sheet.write('adventuring Bard, ')
				elif npc_classes in range(15,29):
					new_sheet.write('adventuring Cleric, ')
				elif npc_classes in range(30,36):
					new_sheet.write('adventuring Druid, ')
				elif npc_classes in range(37,52):
					new_sheet.write('adventuring Fighter, ')
				elif npc_classes in range(53,58):
					new_sheet.write('adventuring Monk, ')
				elif npc_classes in range(59,64):
					new_sheet.write('adventuring Paladin, ')
				elif npc_classes in range(65,70):
					new_sheet.write('adventuring Ranger, ')
				elif npc_classes in range(71,84):
					new_sheet.write('adventuring Rogue, ')
				elif npc_classes in range(85,89):
					new_sheet.write('adventuring Sorcerer, ')
				elif npc_classes in range(90,94):
					new_sheet.write('adventuring Warlock, ')
				else:
					new_sheet.write('adventuring Wizard, ')
			elif occupation == 11:
				new_sheet.write('Aristocrat, ')
			elif occupation in range(12,26):
				new_sheet.write('Artisan or Guild Member, ')
			elif occupation in range(27,31):
				new_sheet.write('Criminal, ')
			elif occupation in range(32,36):
				new_sheet.write('Entertainer, ')
			elif occupation in range(37,38):
				new_sheet.write('Exile, Hermit, or Refugee, ')
			elif occupation in range(39,43):
				new_sheet.write('Explorer or Wanderer, ')
			elif occupation in range(44,55):
				new_sheet.write('Farmer or Herder, ')
			elif occupation in range(56,60):
				new_sheet.write('Hunter or Trapper, ')
			elif occupation in range(61,75):
				new_sheet.write('Laborer, ')
			elif occupation in range(76,80):
				new_sheet.write('Merchant, ')
			elif occupation in range(81,85):
				new_sheet.write('Politician or Bureaucrat, ')
			elif occupation in range(86,90):
				new_sheet.write('Priest, ')
			elif occupation in range(91,95):
				new_sheet.write('Sailor, ')
			else:	
				new_sheet.write('Soldier, ')
			new_sheet.write('currently ')
			status = roll_dice(6,3)			
			if status == 3:
				new_sheet.write('dead ('+ cause_of_death() +'), ')
			elif status in range(4,5):
				new_sheet.write('missing or unknown, ')
			elif status in range(6,8):
				new_sheet.write('alive but doing poorly, ')
			elif status in range(9,12):
				new_sheet.write('alive and well, ')
			elif status in range(13,15):
				new_sheet.write('alive and quite successful, ')
			elif status in range(16,17):
				new_sheet.write('alive and infamous, ')
			else:
				new_sheet.write('alive and famous, ')
			relation = roll_dice(4,3)
			if relation in range(3,4):
				new_sheet.write('who hates you.\n')
			elif relation in range(5,10):
				new_sheet.write('who likes you.\n')
			else:
				new_sheet.write('who is indifferent to you.\n')

	upbringing = random.randint(1,100)
	if upbringing == 1:
		new_sheet.write('You grew up by yourself, because ')
	elif upbringing == 2:
		new_sheet.write('You grew up in an institution, such as an asylum, because ')
	elif upbringing == 3:
		new_sheet.write('You grew up in a temple, because ')
	elif upbringing in range(4,5):
		new_sheet.write('You grew up in an orphanage, because ')
	elif upbringing in range(6,7):
		new_sheet.write('You grew up with a guardian, because ')
	elif upbringing in range(8,15):
		new_sheet.write('You grew up with your aunt, uncle, or other extended family, because ')
	elif upbringing in range(16,25):
		new_sheet.write('You grew up with some of your grandparents, because ')
	elif upbringing in range(26,35):
		new_sheet.write('You grew up with an adoptive family, because ')
	elif upbringing in range(36,55):
		new_sheet.write('You grew up with a single father or stepfather, because ')
	elif upbringing in range(56,75):
		new_sheet.write('You grew up with a single mother or stepmother, because ')
	else:
		new_sheet.write('You grew up with both your mother and father.\n')

	if upbringing < 76:
		cause = random.randint(1,4)
		if cause == 1:
			new_sheet.write('one or more of your parents died (' + cause_of_death() +').\n')
		elif cause == 2:
			new_sheet.write('one or more of your parents was imprisoned, enslaved, or otherwise taken away.\n')
		elif cause == 3:
			new_sheet.write('one or more of your parents abandoned you.\n')
		else:
			new_sheet.write('one or more of your parents disappeared to an unknown fate.\n')

	lifestyle = roll_dice(6,3)
	mod = 0
	if lifestyle == 3:
		mod = -40
		new_sheet.write('Your lifstyle was wretched, living ')
	elif lifestyle in range(4,5):
		mod = -20
		new_sheet.write('Your Lifestyle was squalid, living ')
	elif lifestyle in range(6,8):
		mod = -10
		new_sheet.write('Your lifestyle was poor, living ')
	elif lifestyle in range(9,12):
		new_sheet.write('Your lifestyle was modest, living ')
	elif lifestyle in range(13,15):
		mod = 10
		new_sheet.write('Your lifestyle was Comfortable, living ')
	elif lifestyle in range(16,17):
		mod = 20
		new_sheet.write('Your lifestyle was wealthy, living ')
	else:
		mod = 40
		new_sheet.write('your lifestyle was aristocratic, living ')

	home = random.randint(1,100) + mod
	if home < 1:
		new_sheet.write('in the streets.\n')
	elif home in range(1,20):
		new_sheet.write('in a rundown shack.\n')
	elif home in range(21,30):
		new_sheet.write('nomadically, moving around a lot.\n')
	elif home in range(31,40):
		new_sheet.write('in an emcampment or village in the wilderness.\n')
	elif home in range(41,50):
		new_sheet.write('in an apartment in a rundown neighborhood.\n')
	elif home in range(51,70):
		new_sheet.write('in a small house.\n')
	elif home in range(71,90):
		new_sheet.write('in a large house.\n')
	elif home in range(91,110):
		new_sheet.write('in a mansion.\n')
	else:
		new_sheet.write('in a palace or castle.\n')

	memories = roll_dice(6,3) + Charisma_mod
	if memories < 4:
		new_sheet.write('You are haunted by your childhood, when you were treated badly by your peers.\n')
	elif memories in range(4,5):
		new_sheet.write('You spent most of your childhood alone, with no close friends.\n')
	elif memories in range(6,8):
		new_sheet.write('Others saw you as being different or strange, so you had few companions.\n')
	elif memories in range(9,12):
		new_sheet.write('You had a few close friends and lived an oridinary childhood.\n')
	elif memories in range(13,15):
		new_sheet.write('You had several friends, and your childhood was generally a happy one.\n')
	elif memories in range(16,17):
		new_sheet.write('You always found it easy to make friends, and you loved being around people.\n')
	else:
		new_sheet.write('Everyone knew who you were, and you had friends everywhere you went.\n')

	age = random.randint(1,100)
	event_count = 0
	if age in range(1,20):
		event_count = 1
		new_sheet.write('You are 20 years old or younger, and had 1 major life event.\n')
	elif age in range(21,59):
		event_count = random.randint(1,4)
		new_sheet.write('You are between 21 and 30 years old, and had ' + str(event_count) + ' major life events.\n')
	elif age in range(60,69):
		event_count = random.randint(1,6)
		new_sheet.write('You are between 31 and 40 years old, and had ' + str(event_count) + ' major life events.\n')
	elif age in range(70,89):
		event_count = random.randint(1,8)
		new_sheet.write('You are between 41 and 50 years old, and had ' + str(event_count) + ' major life events.\n')
	elif age in range(90,99):
		event_count = random.randint(1,10)
		new_sheet.write('You are between 51 and 60 years old, and had ' + str(event_count) + ' major life events.\n')
	else:
		event_count = random.randint(1,12)
		new_sheet.write('You are 61 years old or older, and had ' + str(event_count) + ' major life events.\n')

	married = False
	extra_money = 0
	for i in range(event_count):
		new_sheet.write(str(i+1) +': ')
		event = random.randint(1,100)
		#event = 55
		if event in range(1,10):
			new_sheet.write('You suffered a tragedy: ')
			tragedy = random.randint(1,12)
			if tragedy in range(1,2):
				new_sheet.write('A family member or a close friend died (' + cause_of_death() + ').\n')
			elif tragedy == 3:
				new_sheet.write('A friendship ended bitterly, and the other person is now hostile.\n')
			elif tragedy == 4:
				new_sheet.write('You lost all your possessions in a disaster, and you had to rebuild your life.\n')
			elif tragedy == 5:
				new_sheet.write('You were imprisoned for a crime you did not commit and spent ' + rand_years(6))
				new_sheet.write(' at hard labor, in jail, or shackled to an oar in a slave galley.\n')
			elif tragedy == 6:
				new_sheet.write('War ravaged your home community, reducing everything to rubble and ruin.\n')
				new_sheet.write('   In the aftermath, you either helped your town rebuild or moved somewhere else.\n')
			elif tragedy == 7:
				new_sheet.write('A lover disappeared without a trace. You have been looking for them ever since.\n')
			elif tragedy == 8:
				new_sheet.write('A terrible blight in your home community caused crops to fail, and many starved. You lost a sibling or a family member.\n')
			elif tragedy == 9:
				new_sheet.write('You did something that brought terrible shame to you in the eyes of your family.\n')
				new_sheet.write('   You might have been involved in a scandal, dabbled in dark magic, or offended someone important.\n')
				new_sheet.write('   The attitude of your family memebers toward you becomes indifferent at best, though they might eventually forgive you.\n') 
			elif tragedy == 10:
				new_sheet.write('For a reason you were never told told, you were exiled from your community.\n')
				new_sheet.write('   You then either wondered in the wilderness for a time or promptly found a new place to live.\n')
			elif tragedy == 11:
				new_sheet.write('A romantic relationship ended ')
				flip = random.randint(1,2)
				if flip == 1:
					new_sheet.write('with bad feelings.\n')
				else:
					new_sheet.write('amicably.\n')
			else:
				new_sheet.write('A current or propestive romantic partner of yours died (')
				cause = cause_of_death()
				if cause == 'Murdered':
					flip = random.randint(1,12)
					if flip == 1:
						new_sheet.write('Murdered, and you were partly responsible).\n')
					else:
						new_sheet.write('Murdered).\n')
				else:
					new_sheet.write(cause + ').\n')

		elif event in range(11,20):
			new_sheet.write('You gained a bit of good fortune: ')
			boon = random.randint(1,10)
			if boon == 1:
				new_sheet.write('A friendly wizard gave you a spell scroll containing a cantrip (see GM for detail).\n')
			elif boon == 2:
				new_sheet.write('You saved the life of a commoner, who now owes you a life debt.\n')
				new_sheet.write('   This individual accompanies you on your travels and performs mundane tasks for you, but will leave if neglected,\n')
				new_sheet.write('   abused, or imperiled. Determine details of the character with your GM.\n')
			elif boon == 3:
				new_sheet.write('You found a riding horse.\n')
			elif boon == 4:
				Start_fund = random.randint(1,20)
				extra_money += Start_fund
				new_sheet.write('You found some money. You have ' + str(Start_fund) + ' gp in addition to your regular starting funds.\n')
			elif boon == 5:
				new_sheet.write('A relative bequeathed you a simple weapon of your choice.\n')
			elif boon == 6:
				new_sheet.write('You found something interresting. You gain an additional trinket.\n')
			elif boon == 7:
				new_sheet.write('You once performed a service for a local temple.\n')
				new_sheet.write('   The next time you visit the temple, you can receive healing up to your hit point maximum.\n')
			elif boon == 8:
				new_sheet.write('A firendly alchemist gifted you with a potion of healing or a flask of acid, as you choose.\n')
			elif boon == 9:
				new_sheet.write('You found a treasure map.\n')
			else:
				new_sheet.write('A distant relative left you a stipend that enables you to live at the comfortable lifestyle for ' + rand_years(20) +'.\n')
				new_sheet.write('   If you choose to live at a higher lifestyle, you reduce the price of the lifestyle by 2 gp during that time period.\n')

		elif event in range(21,30):
			if married == False:
				new_sheet.write('You fell in love and got married.\n')
				married = True
			else:
				new_sheet.write('You had a child.\n')

		elif event in range(31,40):
			new_sheet.write('You made an enemy of an adventurer, ')
			flip = random.randint(1,2)
			if flip == 1:
				new_sheet.write('and you were to blame. See GM for detail.\n')
			else:
				new_sheet.write('and it was not your fault. See GM for details.\n')

		elif event in range(41,50):
			new_sheet.write('You made a friend of an adventurer. See GM for details.\n')

		elif event in range(51,70):
			Job_money = roll_dice(6,2)
			extra_money += Job_money
			new_sheet.write('You spent time working in a job related to your background. Start the game with an extra ' +str(Job_money) + ' gp.\n')

		elif event in range(71,75):
			new_sheet.write('You met someone important. See GM for detials.\n')

		elif event in range(76,80):
			new_sheet.write('You went on an adventure: ')
			adventure = random.randint(1,100)
			if adventure in range(1,10):
				new_sheet.write('You nearly died! You have nasty scars on your body, and you are missing an ear, ' 
						+str(random.randint(1,3)) +' fingers, or ' + str(random.randint(1,4)) + ' toes.\n') 
			elif adventure in range(11,20):
				new_sheet.write('You suffered a grievous injury. Although the wound healed, it still pains you from time to times.\n')
			elif adventure in range(21,30):
				new_sheet.write('You were wounded, but in time you fully recovered.\n')
			elif adventure in range(31,40):
				new_sheet.write('You contracted a disease while exploring a filthy warren. you recovered from the disease,\n')
				new_sheet.write('   but you have a persistent cough, pockmarks on your skin, or prematurely gray hair.\n')
			elif adventure in range(41,50):
				new_sheet.write('You were poisoned by a trap or a monster. You recovered, but the next time you make a saving\n')
				new_sheet.write('   throw agaisnt poison, you make the saving throw with disadvantage.\n')
			elif adventure in range(51,60):
				new_sheet.write('You lost something of sentimental value to you during your adventure. Remove a trinket.\n')
			elif adventure in range(61,70):
				new_sheet.write('You were terribly frightened by something you encountered and ran away, abandoning you companions to their fate.\n')
			elif adventure in range(71,80):
				new_sheet.write('You learned a great deal during your adventure. The next time you make an ability check or a saving throw,\n')
				new_sheet.write('   you have adventage on the roll.\n')
			elif adventure in range(81,90):
				treasure = roll_dice(6,2)
				extra_money += treasure
				new_sheet.write('You found some treasure on your adventure. You still have ' +str(treasure)+' gp left from your share of it.\n')
			elif adventure in range(91,99):
				treasure = random.randint(1,20)+50
				extra_money += treasure
				new_sheet.write('You found considerable treasure on your adventure. You still have ' +str(treasure)+' gp left from your share of it.\n')
			else:
				new_sheet.write("You came across a common magic item ( of the GM's Choice).\n")

		elif event in range(81,85):
			new_sheet.write('You had a supernatural experience: ')
			Supernatural = random.randint(1,100)
			if Supernatural in range(1,5):
				new_sheet.write('You were ensorcelled by a fey and enslaved for ' + rand_years(6) + ' before you escaped.\n')
			elif Supernatural in range(6,10):
				new_sheet.write('You saw a demon and ran away before it could do anything to you.\n')
			elif Supernatural in range(11,15):
				treasure = random.randint(1,20)+50
				extra_money += treasure
				new_sheet.write('A devil tempted you. Make a DC 10 Wisdom saving throw. On a failed save, your alignment shifts one step towards evil,\n')
				new_sheet.write('   and you start the game with an additional ' + str(treasure) + ' gp.\n')
			elif Supernatural in range(16,20):
				new_sheet.write('You woke up one morning miles away from your home, with no idea how you got there.\n')
			elif Supernatural in range(21,30):
				new_sheet.write('You visited a holy site and felt the presence of the divine there.\n')
			elif Supernatural in range(31,40):
				new_sheet.write('You witnessed a falling red star, a face appearing in the forst, or some bizarre happening.\n')
				new_sheet.write('   You are certain that it was an omen of some sort.\n')
			elif Supernatural in range(41,50):
				new_sheet.write('You escaped certain death and you believe it was the intervention of a god that saved you.\n')
			elif Supernatural in range(51,60):
				new_sheet.write('You witnessed a minor miracle.\n')
			elif Supernatural in range(61,70):
				new_sheet.write('You explored an empty house and found it to be haunted.\n')
			elif Supernatural in range(71,75):
				new_sheet.write('You were briefly possessed by ')
				creature = random.randint(1,6)
				if creature == 1:
					new_sheet.write('a celestial.\n')
				elif creature == 2:
					new_sheet.write('a devil.\n')
				elif creature == 3:
					new_sheet.write('a demon.\n')
				elif creature == 4:
					new_sheet.write('a fey.\n')
				elif creature == 5:
					new_sheet.write('an elemental.\n')
				else:
					new_sheet.write('an undead.\n')
			elif Supernatural in range(76,80):
				new_sheet.write('You saw a ghost.\n')
			elif Supernatural in range(81,85):
				new_sheet.write('You saw a ghoul feed on a corpse.\n')
			elif Supernatural in range(86,90):
				new_sheet.write('A celestial or a fiend visited you in your dreams to give a warning of dangers to come.\n')
			elif Supernatural in range(91,95):
				new_sheet.write('You briefly visited the Feywild or the Shadowfell.\n')
			else:
				new_sheet.write('You saw a portal that yoiu believe leads to another plane of existence.\n')

		elif event in range(86,90):
			new_sheet.write('You fought in a battle: ')
			battle = random.randint(1,12)
			if battle == 1:
				new_sheet.write('You were knocked out and left for dead. You woke up hours later with no recollection of the battle.\n')
			elif battle == 2 or battle == 3:
				new_sheet.write('You were badly injured in the fight, and you still bear the awfull scars of those wounds.\n')
			elif battle == 4:
				new_sheet.write('You ran away from the battle to save your life, but you still feel shame for your cowardice.\n')
			elif battle in range(5,7):
				new_sheet.write('You suffered only minor injuries, and the wounds all healed without leaving scars.\n')
			elif battle == 8 or battle == 9:
				new_sheet.write('You survived the battle, but you suffered from terrible nightmares in which you relive the experience.\n')
			elif battle == 10 or battle == 11:
				new_sheet.write('You escaped the battle unscathed, though many of your friends were injured or lost.\n')
			else:
				new_sheet.write('You acquitted yourself well in battle and are remembered as a hero. You might have recieved a medal for your bravery.\n')

		elif event in range(91,95):
			new_sheet.write('You committed a crime or were wrongly accussed of doing so:\n   The crime was ')
			crime = random.randint(1,8)
			if crime == 1:
				new_sheet.write('murder')
			elif crime == 2:
				new_sheet.write('theft')
			elif crime == 3:
				new_sheet.write('burglary')
			elif crime == 4:
				new_sheet.write('assault')
			elif crime == 5:
				new_sheet.write('smuggling')
			elif crime == 6:
				new_sheet.write('kidnapping')
			elif crime == 7:
				new_sheet.write('extortion')
			else:
				new_sheet.write('counterfeiting')
			punish = random.randint(1,12)
			if punish in range(1,3):
				new_sheet.write(', but you did not commit the crime and were exonerated after being accused.\n')
			elif punish in range(4,6):
				new_sheet.write(', you committed the crime or helped to do so, but nonetheless the authority found you not guilty.\n')
			elif punish in range(7,8):
				new_sheet.write(', you were nearly caught in the act. You had to flee and are wanted in the community where the crime occurred.\n')
			else:
				new_sheet.write(', you were caught and convicted. You spent time in jail, chained to an oar, or performed hard labour.\n')
				new_sheet.write('   You served a sentence of ' + rand_years(4) + ' or succeeded in escaping after that much times. \n')

		elif event in range(96,99):
			new_sheet.write('You encountered something magical: ')
			magic = random.randint(1,10)
			if magic == 1:
				new_sheet.write('You were charmed or frightened by a spell.\n')
			elif magic == 2:
				new_sheet.write('You were injured by the effect of a spell.\n')
			elif magic == 3:
				new_sheet.write('You witnessed a powerfull spell being cast by a cleric, a druid, a sorcerer, a warlock, or a wizard.\n')
			elif magic == 4:
				new_sheet.write("You drank a potion (GM's Choice).\n")
			elif magic == 5:
				new_sheet.write("You found a spell scroll (GM's choice) and succeeded in casting the spell it contained.\n")
			elif magic == 6:
				new_sheet.write('You were affected by teleportation magic.\n')
			elif magic == 7:
				new_sheet.write('You were turned invisible for a time.\n')
			elif magic == 8:
				new_sheet.write('You identified an illusion for what it was.\n')
			elif magic == 9:
				new_sheet.write('You saw a creature being conjured by magic.\n')
			else:
				new_sheet.write('Your fortune was read by a diviner. (extra rolls are '+str(random.randint(1,100)) + ' and ' +str(random.randint(1,100)) +')\n')
		else:
			new_sheet.write('Something truly strange happened to you: ')
			weird = random.randint(1,12)
			if weird == 1:
				new_sheet.write('You were turned into a toad and remained in that form for ')
				weeks = random.randint(1,4)
				if weeks == 1:
					new_sheet.write('a week.\n')
				else:
					new_sheet.write(str(weeks) +' weeks.\n')
			elif weird == 2:
				new_sheet.write('You were petrified and remained a stone statue for a time untilsomeone freed you.\n')
			elif weird == 3:
				new_sheet.write("You were enslaved by a hag, a satyr, or some other being and lived in that's creature thrall for "
						+ rand_years(6) +'.\n')
			elif weird == 4:
				new_sheet.write('A dragon held you as a prisoner for ')
				months = random.randint(1,4)
				if months == 1:
					new_sheet.write('a month')
				else:
					new_sheet.write(str(months) +' months')
				new_sheet.write(' until adventurers killed it.\n')
			elif weird == 5:
				new_sheet.write('You were taken captive by a race of evil humanoids such as Drow, kuo-toa, or Quaggoths.\n   You lived as a slave in the Underdark until you escaped.\n')
			elif weird == 6:
				new_sheet.write('You served a powerful adventurer as a hireling. You have only recently left that service. See GM for details.\n')
			elif weird == 7:
				new_sheet.write('You went insane for ' +rand_years(6) + ' and recently gained your sanity. A tic or some other bit of odd behavior might linger.\n')
			elif weird == 8:
				new_sheet.write('A lover of yours was secretly a silver dragon.\n')
			elif weird == 9:
				new_sheet.write('You were captured by a cult and nearly sacrificed on an altar to the foul being the cultists served.\n   You escaped but fear they will find you.\n')
			elif weird == 10:
				new_sheet.write('You met a demigod, an archdevil, an archfey, a demon lord, or a titan, and you lived to tell the tale.\n')
			elif weird == 11:
				new_sheet.write('You were swallowed by a giant fish and spent a month in its gullet before you escaped.\n')
			else:
				new_sheet.write('A powerful being granted you a wish, but you squandered it on something frivolous.\n')

	background = open('Background/{}_life'.format(Character_background),'r')
	intro = str(background.readline())
	new_sheet.write(intro.rstrip('\n'))
	for i in range(random.randint(1,6)):
		reason = str(background.readline())
	new_sheet.write(reason)	

	if Character_class == 'Artificer':
		pass
	else:
		class_training = open('Background/{}_life'.format(Character_class),'r')
		intro = str(class_training.readline())
		new_sheet.write(intro.rstrip('\n'))
		for i in range(random.randint(1,6)):
			reason = str(class_training.readline()).format('\n')
		new_sheet.write(reason)
	return(extra_money)
