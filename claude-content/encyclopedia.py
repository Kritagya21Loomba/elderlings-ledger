import json
# (book index, chapter) helpers: 0 AA, 1 RA, 2 AQ, 3 SoM
def P(b,c): return {"book":str(b),"ch":str(c)}
def chid(b,c): return {0:"fa",1:"fr",2:"fq",3:"som"}[b]+f"{c:02d}"
E=[]
REGIONS={"x-six-duchies","x-mountain-kingdom","x-out-islands","x-chalced","x-pirate-isles"}
def e(id,name,kind,first,summary,sections=(),chars=(),related=(),chapters=(),aka="",map=None):
    d={"name":name,"kind":kind,"first":P(*first),"summary":summary,"aka":aka,
       "sections":[{"id":f"{id}-s{i}","heading":h,"at":P(*at),"text":t} for i,(h,at,t) in enumerate(sections)],
       "chars":list(chars),"related":list(related)}
    if map: d["map"]={"x":map[0],"y":map[1]}
    if id in REGIONS: d["region"]=True
    E.append((id,d,[chid(*c) for c in chapters]))

# ---------------- PLACES ----------------
e("x-six-duchies","The Six Duchies","place",(0,1),
  "The kingdom ruled by the Farseer line from Buckkeep. Four duchies face the sea (Bearns, Buck, Rippon and Shoaks) and two lie inland (Farrow and Tilth).",
  [("Coast against inland",(0,19),"As the raids get worse, the kingdom splits along a fault line: the coastal duchies bleed while the inland duchies, safe from the Red Ships, resent paying for a war that isn't theirs. Regal's support comes mostly from the inland side."),
   ("A kingdom divided",(1,25),"With Verity gone and Shrewd failing, Regal strips Buckkeep and moves the court inland to Tradeford, leaving the coast to defend itself."),
   ("After the war",(2,41),"Once the Red-Ship War ends, Kettricken rules on behalf of her son Dutiful, and the duchies slowly rebuild.")],
  chars=["f-shrewd","f-verity","f-regal","f-kettricken"],related=["x-buckkeep","x-red-ship-war","x-farseers"],
  chapters=[(0,1),(0,2),(0,19),(1,25),(2,8),(2,41)])
e("x-buckkeep","Buckkeep","place",(0,1),
  "The Farseer castle on the cliffs above the mouth of the Buck River, and the seat of the Six Duchies' kings.",
  [("Hidden ways",(0,4),"Behind its walls runs a maze of secret passages and spy-holes. Chade lives in a hidden room at the top of one stair, and uses the passages to move about unseen."),
   ("Abandoned by the court",(1,25),"Regal announces that the court will move inland to Tradeford. Over the following months Buckkeep is stripped of its stores and treasures."),
   ("The queen returns",(2,40),"Kettricken arrives back at Buckkeep carried by Verity's dragon, and the castle becomes the heart of the kingdom again.")],
  chars=["f-shrewd","f-chade","f-burrich","f-fitz"],related=["x-buckkeep-town","x-six-duchies","x-farseers"],
  chapters=[(0,1),(0,2),(0,3),(0,4),(1,2),(1,25),(1,29),(2,40)],map=(608,170))
e("x-buckkeep-town","Buckkeep Town","place",(0,2),
  "The busy harbour town below Buckkeep, where Fitz runs wild with the town children as a boy and meets Molly.",
  [("Molly's town",(0,6),"Molly's family runs a chandlery here, and her drunken father makes her life hard. Fitz slips down to see her whenever he can."),
   ("The wolf in the cage",(1,4),"Fitz buys a half-starved wolf cub from a trader who sells animals for fighting. The cub becomes Nighteyes.")],
  chars=["f-molly","f-fitz","f-nighteyes"],related=["x-buckkeep"],
  chapters=[(0,2),(0,6),(0,11),(1,3),(1,4)],map=(626,190))
e("x-forge","Forge","place",(0,9),
  "A small coastal village. It gives its name to the most frightening thing the Red Ships do.",
  [("The first Forging",(0,10),"Raiders seize Forge's people and demand a ransom. Those returned are alive but emptied of all human feeling, and their families can't reach them. 'Forged' becomes a word everyone fears."),
   ("Fitz's test",(0,17),"Galen leaves Fitz near Forge for his final Skill test. He sees Red-Ship raiders using the ruined village to resupply."),
   ("Fitz's home",(2,41),"Years after the war, old Fitz settles quietly near Forge.")],
  chars=["f-fitz","f-chade"],related=["x-forging","x-red-ship-war"],
  chapters=[(0,9),(0,10),(0,11),(0,17),(2,41)],map=(648,122))
e("x-rippon","Rippon","place",(0,7),
  "One of the coastal duchies. Its lord, Kelvar, has let his watchtowers fall into neglect.",
  [("Fitz's first assignment",(0,8),"Fitz travels to Rippon in Verity's party, secretly charged with killing Kelvar if he proves disloyal. He wins over Kelvar's young wife, Lady Grace, instead, and the towers are manned again.")],
  chars=["f-kelvar","f-grace"],related=["x-six-duchies"],chapters=[(0,7),(0,8),(0,9),(0,11)],map=(604,258))
e("x-bearns","Bearns","place",(1,5),
  "The northernmost coastal duchy, ruled by the hard-bitten Duke Brawndy.",
  [("Insulted and abandoned",(1,20),"When Brawndy comes to Buckkeep asking for help against the Raiders, Regal slights him on purpose, and the crown gives him nothing."),
   ("The fall of Bearns",(2,8),"Fitz dreams of Bearns falling to the Red Ships, and of Brawndy's daughters Faith and Celerity fighting on to the end.")],
  chars=["f-brawndy","f-celerity","f-faith"],related=["x-red-ship-war"],chapters=[(1,5),(1,20),(1,21),(1,28),(2,8)],map=(612,62))
e("x-tradeford","Tradeford","place",(1,25),
  "An inland river town on the Buck River, far from the raided coast.",
  [("Regal's court",(1,25),"Regal moves the royal court here, out of reach of the Red Ships."),
   ("The King's Circle",(2,8),"When Fitz arrives, Regal has built a grand palace and a 'King's Circle' where the accused fight beasts or each other as the king's justice."),
   ("After Regal",(2,41),"Patience ends up running Tradeford, and it becomes a thriving farming centre.")],
  chars=["f-regal","f-patience"],related=["x-six-duchies"],chapters=[(1,25),(2,8),(2,9),(2,10),(2,41)],map=(500,205))
e("x-moonseye","Moonseye","place",(0,1),
  "A garrison town near the Mountain Kingdom border. Fitz's story begins here.",
  [("Where it began",(0,1),"Fitz's maternal grandfather hands him over to the soldiers at Moonseye, saying he is Prince Chivalry's son."),
   ("Prisoner",(2,18),"Years later, Fitz is held in a guarded cell at Moonseye before escaping as fires spread through the town.")],
  chars=["f-fitz","f-verity"],related=["x-mountain-kingdom"],chapters=[(0,1),(2,17),(2,18)],map=(392,252))
e("x-mountain-kingdom","The Mountain Kingdom","place",(0,18),
  "The mountain realm west of the Six Duchies, ruled from Jhaampe. Kettricken's homeland.",
  [("Ruled by a Sacrifice",(0,20),"Its rulers think of themselves as servants of their people rather than masters. The royal family wait on their own guests, which startles the Six Duchies party."),
   ("Refuge",(2,20),"Kettricken flees back here after Shrewd's death, and Fitz arrives half-dead with an arrowhead in his back.")],
  chars=["f-eyod","f-kettricken","f-rurisk","f-jonqui"],related=["x-jhaampe","x-mountain-folk"],chapters=[(0,18),(0,19),(0,20),(2,20),(2,23)])
e("x-jhaampe","Jhaampe","place",(0,19),
  "The capital of the Mountain Kingdom, built to sit lightly among the forest rather than dominate it.",
  [("A wedding and a poisoning",(0,20),"Fitz is poisoned here soon after arriving, by Kettricken herself, who takes him for an assassin."),
   ("Rurisk's death",(0,22),"Regal's plot kills Prince Rurisk and nearly kills Fitz. Verity's Skill and Burrich's loyalty save him.")],
  chars=["f-kettricken","f-rurisk","f-eyod","f-jonqui","f-regal"],related=["x-mountain-kingdom"],chapters=[(0,19),(0,20),(0,21),(0,22),(0,23),(0,24),(2,20),(2,21),(2,22)],map=(292,242))
e("x-blue-lake","Blue Lake","place",(1,22),
  "A large inland lake on the road west toward the mountains.",
  [("Ambush",(1,22),"Verity's party is attacked near Blue Lake by suspiciously well-armed 'bandits', and Burrich comes home wounded."),
   ("Crossing",(2,13),"Fitz reaches the lake town hoping for passage, and learns Regal is personally hunting him.")],
  chars=["f-verity","f-burrich","f-fitz"],chapters=[(1,22),(2,13),(2,14)],map=(424,266))
e("x-neatbay","Neatbay","place",(1,24),
  "A coastal town under siege by Raiders.",
  [("The battle",(1,24),"Fitz and Burrich ride to Neatbay's defence. Fitz fights in a berserk rage and only comes back to himself afterwards.")],
  chars=["f-fitz","f-burrich","f-grace"],related=["x-red-ship-war"],chapters=[(1,24)],map=(632,232))
e("x-siltbay","Siltbay","place",(1,1),
  "A coastal town raided by the Red Ships.",
  [("Seen through Shrewd's eyes",(1,1),"Fitz, far away in the mountains, finds himself inside King Shrewd's mind as news of the attack on Siltbay arrives.")],
  chars=["f-shrewd","f-fitz"],related=["x-red-ship-war","x-skill"],chapters=[(1,1)],map=(642,206))
e("x-witness-stones","The Witness Stones","place",(0,14),
  "Standing stones near Buckkeep where a quarrel can be settled by combat, and the outcome is held to be just.",
  [("Burrich and Galen",(0,15),"After Galen beats Fitz half to death, Burrich challenges him at the Witness Stones and wins, forcing Galen to take Fitz back into his lessons.")],
  chars=["f-burrich","f-galen"],chapters=[(0,14),(0,15)],map=(586,150))
e("x-elderling-city","The Elderling city","place",(2,27),
  "An ancient, empty city beyond the mountains, reached by a road soaked in Skill.",
  [("Echoes",(2,27),"Its stones hold memories of the people who once lived there. Walking its streets drags Fitz into visions, and he finds a map Verity must have followed.")],
  chars=["f-fitz","f-verity"],related=["x-skill-road","x-elderlings","x-skill-pillars"],chapters=[(2,27),(2,28),(2,29)],map=(112,146))
e("x-skill-road","The Skill road","place",(2,24),
  "An old road through the mountains, built by Elderlings and so steeped in Skill that a Skilled traveller can lose himself walking it.",
  [("Losing the way",(2,24),"Fitz drifts on the road for hours and sees visions. Kettle keeps pace with him and won't camp on it."),
   ("Anchors",(2,26),"Nighteyes and the others have to keep pulling Fitz back to himself as the land forces them onto the road.")],
  chars=["f-fitz","f-kettle","f-nighteyes"],related=["x-elderling-city","x-skill"],chapters=[(2,24),(2,25),(2,26)],map=(226,152))
e("x-stone-garden","The stone garden","place",(2,30),
  "A place in the mountains full of carved stone dragons, so lifelike that Fitz senses something alive in them.",
  [("Waking the dragons",(2,39),"Blood and the Wit wake the stone dragons, and they rise to fly east against the Red Ships.")],
  chars=["f-fitz","f-nighteyes","f-fool"],related=["x-dragons","x-skill-pillars"],chapters=[(2,30),(2,36),(2,39)],map=(160,104))
e("x-quarry","The dragon quarry","place",(2,33),
  "The quarry where the party finally finds Verity, carving a dragon out of black stone.",
  [("Verity's dragon",(2,33),"Verity has been working himself to the bone, carving and pouring his memories into the stone. Kettle helps him finish it.")],
  chars=["f-verity","f-kettle","f-kettricken","f-girldragon"],related=["x-dragons","x-verity-quest"],chapters=[(2,33),(2,34),(2,35),(2,37),(2,38),(2,39)],map=(126,200))
e("x-out-islands","The Out Islands","place",(0,7),
  "A cold chain of islands across the sea from the Six Duchies, home of the Outislanders and the Red-Ship Raiders.",
  [("Old enemies",(2,36),"The two peoples have a long history of raiding and trading. The present war is led by Kebal Rawbread.")],
  related=["x-outislanders","x-red-ship-war"],chars=["f-rawbread"],chapters=[(0,7),(2,36)])
e("x-chalced","Chalced","place",(2,1),
  "A slave-holding land to the south of the Six Duchies.",
  [("Slavery",(2,1),"Chalced is known for its slave trade, and Burrich's trick to get Fitz out of the dungeons leans on that grim reputation.")],
  chapters=[(2,1)])
e("x-bingtown","Bingtown","place",(3,2),
  "A trading city of old merchant families, the Bingtown Traders, and home port of the liveships.",
  [("Changing times",(3,3),"Ronica sees Bingtown changing for the worse: women pushed out of running family estates, newcomers buying in, and a growing trade in slaves. Many blame the Satrap who rules over Bingtown.")],
  chars=["ronica","davad","mingsley","althea"],related=["x-bingtown-traders","x-liveships","x-newcomers"],chapters=[(3,2),(3,3)],map=(512,478))
e("x-divvytown","Divvytown","place",(3,4),
  "A ramshackle pirate settlement in the Pirate Isles, with docks, brothels and a tattoo artist.",
  [("Pirate custom",(3,4),"Captains here offer to buy their crew's shares of the plunder. Some sailors accept and some don't, and everyone treats that as how things are done.")],
  chars=["kennit","sorcor","etta","ivro"],related=["x-pirate-isles"],chapters=[(3,4)],map=(634,592))
e("x-others-island","Others' Island","place",(3,1),
  "A strange island where odd treasures wash up on the beach and the Others give prophecies, at a price.",
  [("Kennit's visit",(3,1),"Kennit and Gankis go ashore. Kennit outwits an Other who tries to bewitch him, gets his answer, and leaves in a hurry when his charm warns him.")],
  chars=["kennit","gankis","others","charm"],related=["x-the-others","x-pirate-isles"],chapters=[(3,1)],map=(716,664))
e("x-pirate-isles","The Pirate Isles","place",(3,1),
  "A scatter of islands to the south where pirates live outside any king's law.",
  [("Kennit's ambition",(3,4),"Kennit wants to rule them. His first mate Sorcor thinks the pirates only want to be free.")],
  chars=["kennit","sorcor"],related=["x-divvytown","x-others-island"],chapters=[(3,1),(3,4)])

# ---------------- PEOPLES & CULTURES ----------------
e("x-farseers","The Farseers","people",(0,1),
  "The royal line of the Six Duchies. Royal children are named for a virtue the family hopes they'll grow into.",
  [("Names and bastards",(0,1),"A bastard gets the plain name 'Fitz', marking his birth. Fitz's clothes carry the Farseer buck crossed with a red bar for the same reason."),
   ("The Skill",(0,12),"The Skill runs strongly in the Farseer blood, and it has long been taught to royal children and a few chosen others."),
   ("The heir",(2,41),"Kettricken's son Dutiful carries the line forward.")],
  chars=["f-shrewd","f-chivalry","f-verity","f-regal","f-fitz","f-chade","f-dutiful"],related=["x-skill","x-buckkeep","x-king-in-waiting"],chapters=[(0,1),(0,4),(0,12)])
e("x-outislanders","Outislanders and the Red Ships","people",(0,7),
  "The raiders from the Out Islands who strike the Six Duchies' coast in red-hulled ships.",
  [("Terror, not plunder",(1,20),"Chade notes that the Red Ships seem to want terror more than loot."),
   ("Their leader",(2,36),"The war is led by Kebal Rawbread.")],
  chars=["f-rawbread"],related=["x-red-ship-war","x-forging","x-out-islands"],chapters=[(0,7),(0,10),(1,16),(1,24),(2,36),(2,40)])
e("x-mountain-folk","Mountain folk and the Sacrifice","people",(0,20),
  "The people of the Mountain Kingdom, whose ruler is called the Sacrifice and lives to serve them.",
  [("Kettricken's upbringing",(0,23),"Kettricken was raised to serve rather than be served, which makes her an unusual and unsettling queen at Buckkeep.")],
  chars=["f-eyod","f-kettricken","f-rurisk","f-jonqui"],related=["x-mountain-kingdom"],chapters=[(0,20),(1,8)])
e("x-old-blood","The Old Blood","people",(2,6),
  "What Witted people call themselves: families who live openly bonded with animals, in hiding from those who hang them for it.",
  [("Hunted",(2,7),"Regal begins hunting the Old Blood, and they warn Fitz through a hawk."),
   ("Their ways",(2,6),"Black Rolf teaches Fitz that the Wit has customs and dangers, and that bonding so young, as Fitz did, is risky.")],
  chars=["f-rolf","f-holly","f-hilda","f-sleet","f-fitz"],related=["x-wit"],chapters=[(2,6),(2,7)])
e("x-bingtown-traders","The Bingtown Traders","people",(3,2),
  "The old merchant families of Bingtown. The oldest and richest own liveships.",
  [("Old families",(3,2),"A Trader family's liveship is its pride and its fortune. Brashen comes from a leading Trader family that disowned him."),
   ("Under pressure",(3,3),"Ronica clings to the old Trader traditions while Davad argues that those ways are finished.")],
  chars=["ephron","ronica","althea","keffria","davad","brashen"],related=["x-bingtown","x-liveships","x-newcomers"],chapters=[(3,2),(3,3)])
e("x-newcomers","Newcomers","people",(3,2),
  "Outsiders settling in Bingtown and buying their way in. Mingsley is one of them.",
  [("Blamed on the Satrap",(3,3),"Bingtown's old families, like Ronica and Davad, blame the Satrap for the changes the newcomers are bringing.")],
  chars=["mingsley"],related=["x-bingtown","x-bingtown-traders"],chapters=[(3,2),(3,3)])
e("x-the-others","The Others","creature",(3,1),
  "Strange beings who give their island its name. They trade prophecies, and try to bewitch whoever comes to them.",
  [],chars=["others","kennit"],related=["x-others-island"],chapters=[(3,1)])

# ---------------- MAGIC ----------------
e("x-skill","The Skill","magic",(0,12),
  "The Farseers' mind magic, used to reach and influence other minds at a distance. Using it brings a dangerous pleasure that can swallow the user.",
  [("Galen's lessons",(0,14),"Galen teaches the Skill through cruelty and humiliation, and seems determined that Fitz will fail."),
   ("Verity's war",(0,18),"Verity uses the Skill to cloud the Red Ships' minds and turn them from the coast. It is wearing him out, and Fitz lends him strength."),
   ("The Skill-link",(0,23),"Fitz and Verity become bound through the Skill. Verity can see through Fitz's eyes and, in a crisis, act through him."),
   ("Drained",(1,29),"Serene and Justin secretly drain Shrewd's strength through the Skill until it kills him."),
   ("The river",(2,22),"Fitz glimpses what Verity has found: a vast river of raw Skill that can drown anyone who touches it unprepared."),
   ("Stone and memory",(2,37),"Dragons are carved and then fed with memories and feeling through the Skill.")],
  chars=["f-verity","f-galen","f-fitz","f-shrewd","f-will","f-kettle"],related=["x-coteries","x-elfbark","x-skill-pillars","x-farseers"],chapters=[(0,12),(0,14),(0,15),(0,16),(0,18),(0,23),(1,1),(1,26),(2,9),(2,22),(2,24),(2,35)])
e("x-wit","The Wit","magic",(0,2),
  "The ability to bond with an animal and share its senses and feelings. Most people in the Six Duchies despise it and kill the Witted.",
  [("Burrich's horror",(0,2),"When Burrich realises Fitz has been sharing a puppy's mind, he is horrified and takes the puppy away."),
   ("Smithy",(0,17),"Fitz feels his dog Smithy die through their bond."),
   ("Brothers",(1,11),"Fitz and the wolf Nighteyes bond fully. The Wit lets them hunt and fight as one."),
   ("Escape into the wolf",(1,32),"As his body dies in Regal's dungeon, Fitz lets his mind pass into Nighteyes and lives as a wolf."),
   ("Waking dragons",(2,39),"Blood and the Wit turn out to be what wakes the stone dragons.")],
  chars=["f-fitz","f-burrich","f-nighteyes","f-rolf","f-nosy","f-smithy"],related=["x-old-blood"],chapters=[(0,2),(0,13),(0,17),(1,11),(1,32),(1,33),(2,6),(2,39)])
e("x-forging","Forging","magic",(0,10),
  "What the Red Ships do to their captives: they return them alive but stripped of feeling, conscience and family bonds.",
  [("Empty to the Wit",(0,10),"Fitz can't sense the Forged with his Wit at all, as if they were no longer quite alive."),
   ("Drifting to Buckkeep",(1,6),"Forged Ones begin gathering around Buckkeep, and Verity asks Fitz to quietly kill them."),
   ("Desperate measures",(0,19),"Some coastal people start carrying poison so they can't be taken and Forged.")],
  chars=["f-fitz","f-chade","f-verity"],related=["x-forge","x-red-ship-war","x-outislanders"],chapters=[(0,10),(0,11),(0,17),(0,18),(1,6),(1,13),(2,4)])
e("x-coteries","Coteries","magic",(0,16),
  "Small groups of Skill-users trained to work together, and to lend their strength to a king.",
  [("Galen's coterie",(0,16),"Galen's surviving students form a coterie loyal to him, and through him to Regal."),
   ("An older coterie",(2,35),"Kettle reveals she belonged to a coterie long ago, and was punished for killing one of its members through the Skill."),
   ("Dragon-making",(2,35),"Coteries of old carved dragons together and poured themselves into the stone.")],
  chars=["f-galen","f-serene","f-justin","f-will","f-carrod","f-burl","f-august","f-kettle"],related=["x-skill"],chapters=[(0,16),(0,17),(1,21),(1,22),(2,28),(2,35)])
e("x-skill-pillars","Skill pillars","magic",(2,27),
  "Carved standing stones that move a Skill-user from one place to another in a single step.",
  [("Through the stone",(2,36),"Verity sends Fitz through a pillar to the garden of stone dragons."),
   ("Dragged through",(2,39),"Will flees through a pillar and drags Fitz and Nighteyes after him.")],
  chars=["f-fitz","f-verity","f-will"],related=["x-skill","x-elderling-city"],chapters=[(2,27),(2,36),(2,39)])
e("x-wizardwood","Wizardwood","magic",(3,1),
  "A rare wood with some kind of life of its own. Liveships are built from it, and so is Kennit's talking charm.",
  [("A charm that speaks",(3,1),"Kennit's wrist charm, carved in his own likeness, talks to him and warns him off Others' Island."),
   ("Ships that wake",(3,2),"A ship built of wizardwood eventually quickens and comes alive.")],
  chars=["charm","kennit","vivacia","paragon"],related=["x-liveships"],chapters=[(3,1),(3,2),(3,4)])
e("x-liveships","Liveships","ship",(3,2),
  "Trading ships built of wizardwood that come alive once three generations of their family have died aboard. The figurehead wakes and can speak.",
  [("The Vivacia",(3,2),"The Vestrit family's liveship is close to waking: Ephron would be the third generation."),
   ("The mad ship",(3,2),"Paragon is a liveship that went wrong: blinded, beached and blamed for the deaths of his crews.")],
  chars=["vivacia","paragon","ephron","althea"],related=["x-wizardwood","x-bingtown-traders"],chapters=[(3,2),(3,3)])
e("x-marietta","The Marietta","ship",(3,1),
  "Kennit's pirate ship. Sorcor is her first mate.",
  [("Into Divvytown",(3,4),"Kennit brings the Marietta into Divvytown and sells off most of her plunder.")],
  chars=["kennit","sorcor","gankis"],related=["x-divvytown"],chapters=[(3,1),(3,4)])

# ---------------- OBJECTS ----------------
e("x-elfbark","Elfbark","object",(2,5),
  "A bitter bark brewed into a tea. It eases Skill pain and exhaustion, but dulls the Skill, and in Chalced it's used to keep slaves docile.",
  [("Giving it up",(2,31),"Kettle discovers how long Fitz and Verity have been using it. Fitz stops, and suffers for it.")],
  chars=["f-fitz","f-verity","f-kettle"],related=["x-skill","x-chalced"],chapters=[(2,5),(2,7),(2,17),(2,22),(2,28),(2,31)])
e("x-carris-seed","Carris seed","object",(0,10),
  "A dangerous stimulant that gives great energy, followed by a crash.",
  [("Chade's habit",(0,10),"Chade rides through the night on carris seed, and Fitz scolds him for it.")],
  chars=["f-chade","f-fitz"],chapters=[(0,10)])
e("x-earring","Chivalry's earring","object",(0,19),
  "An earring Patience puts in Fitz's ear before he leaves for the mountains, reminding him who his father was.",
  [("Burrich's",(0,23),"Burrich recognises the earring and is badly shaken by it."),
   ("Its history",(2,4),"The earring had belonged to Burrich before Chivalry; Fitz keeps it even after losing nearly everything else."),
   ("Not for sale",(2,10),"Someone offers Fitz gold for the earring and its story. He refuses.")],
  chars=["f-patience","f-fitz","f-burrich","f-chivalry"],chapters=[(0,19),(0,23),(2,4),(2,10)])
e("x-shrewds-pin","Shrewd's silver pin","object",(0,3),
  "The pin King Shrewd gives Fitz when Fitz swears himself to the king's service.",
  [("Lost",(2,4),"Fitz realises he lost the pin to a Forged One he killed on the river road.")],
  chars=["f-shrewd","f-fitz"],chapters=[(0,3),(2,4)])

# ---------------- CREATURES ----------------
e("x-sea-serpents","Sea serpents","creature",(3,0),
  "Huge serpents of the open sea. In their own speech the sea is 'the Plenty' and the air above it 'the Lack'.",
  [("The tangle",(3,0),"A group of serpents travelling together is a tangle. Maulkin, whose golden false-eyes mark him as a keeper of old memories, leads his north."),
   ("A strange pull",(3,2),"Brashen remembers the first serpent he saw, and the odd pull it seemed to have on him.")],
  chars=["maulkin","brashen"],chapters=[(3,0),(3,2)])
e("x-dragons","Dragons","creature",(2,27),
  "In the Six Duchies, dragons are the stuff of carvings and old stories.",
  [("Stone dragons",(2,30),"In the mountains, the party finds carved stone dragons that feel strangely alive."),
   ("Made, not born",(2,35),"These dragons were made: carved by coteries of old and filled with their memories."),
   ("They fly",(2,39),"Verity's dragon wakes, and blood and the Wit rouse the others to fly against the Red Ships.")],
  chars=["f-verity","f-girldragon","f-kettle"],related=["x-quarry","x-stone-garden","x-elderlings"],chapters=[(2,27),(2,30),(2,33),(2,34),(2,37),(2,39),(2,40)])
e("x-elderlings","The Elderlings","people",(1,3),
  "A legendary people said to have helped King Wisdom defend the Six Duchies long ago.",
  [("A desperate hope",(1,18),"Kettricken suggests seeking the Elderlings' help again, and Verity leaves to find them."),
   ("What they really were",(2,39),"The Elderlings of the old stories turn out to have been dragons: stone carved and filled by Skill-users who gave themselves up to make them.")],
  chars=["f-verity","f-kettricken"],related=["x-verity-quest","x-dragons","x-elderling-city"],chapters=[(1,3),(1,18),(1,19),(2,27),(2,39)])

# ---------------- EVENTS ----------------
e("x-red-ship-war","The Red-Ship War","event",(0,7),
  "The war of raids the Outislanders wage on the Six Duchies' coast, marked by burned towns and Forged captives.",
  [("Ships of our own",(1,16),"Verity launches warships to fight back. Fitz serves on the Rurisk and fights at Antler Island."),
   ("The coast abandoned",(1,25),"Regal withdraws the court inland, leaving the coastal duchies to fight alone."),
   ("Dragons",(2,40),"Verity and the waking dragons fall on the Red Ships and break them."),
   ("The end",(2,41),"Old Fitz looks back on how the war ended.")],
  chars=["f-verity","f-shrewd","f-regal","f-rawbread"],related=["x-outislanders","x-forging","x-six-duchies"],chapters=[(0,7),(0,10),(1,16),(1,24),(2,8),(2,36),(2,40),(2,41)])
e("x-verity-quest","Verity's quest","event",(1,18),
  "Verity's journey into the mountains to find the Elderlings and bring them back to save the kingdom.",
  [("Departure",(1,19),"Verity sets out with a party. Regal mocks the idea and sees a rival leaving."),
   ("Reported dead",(1,25),"Word comes that Verity is dead. Fitz and Burrich suspect Regal is behind the story."),
   ("Found",(2,33),"Fitz, Kettricken and the others find Verity at the quarry, carving a dragon."),
   ("The last of Verity",(2,39),"Verity gives himself to his dragon and flies to war.")],
  chars=["f-verity","f-kettricken","f-fitz","f-kettle","f-fool","f-starling"],related=["x-elderlings","x-quarry"],chapters=[(1,18),(1,19),(1,22),(1,25),(2,23),(2,33),(2,39)])
e("x-regals-seizure","Regal's seizure of the crown","event",(1,29),
  "The night Regal becomes King-in-Waiting, Shrewd dies, and Fitz is taken prisoner.",
  [("One night",(1,29),"Regal is invested as King-in-Waiting. Shrewd dies while Skilling through Fitz, drained by Serene and Justin. Fitz kills them both and is captured."),
   ("The dungeon",(1,31),"Regal tortures Fitz and charges him with using the Wit."),
   ("King Regal",(1,33),"Regal is crowned and takes power.")],
  chars=["f-regal","f-shrewd","f-fitz","f-serene","f-justin","f-kettricken"],related=["x-six-duchies"],chapters=[(1,29),(1,30),(1,31),(1,32),(1,33)])

# ---------------- CONCEPTS ----------------
e("x-white-prophet","The White Prophet and the Catalyst","concept",(1,15),
  "The Fool believes he is a White Prophet, born to steer the world onto a better path, and that Fitz is the Catalyst who makes change possible.",
  [],chars=["f-fool","f-fitz"],chapters=[(1,15),(2,21)])
e("x-king-in-waiting","King-in-Waiting","concept",(0,1),
  "The title of the heir to the Six Duchies' throne.",
  [("Chivalry steps down",(0,1),"Chivalry gives up being King-in-Waiting in shame over his bastard, and the title passes to Verity."),
   ("Regal takes it",(1,29),"With Verity reported dead, Regal has himself named King-in-Waiting.")],
  chars=["f-chivalry","f-verity","f-regal"],related=["x-farseers"],chapters=[(0,1),(1,1),(1,29)])

ops=[]
by_ch={}
for id,d,chs in E:
    ops.append({"op":"set","col":"codex","id":id,"data":d})
    for c in chs: by_ch.setdefault(c,[]).append(id)
for c,ids in sorted(by_ch.items()):
    ops.append({"op":"merge","col":"chapters","id":c,"data":{"codex":ids},"ifMissing":"skip"})
ops.append({"op":"set","col":"meta","id":"progress","data":{"book":"3","ch":"4"}})
NEWMAP={"x-buckkeep":(690,186),"x-buckkeep-town":(676,202),"x-forge":(668,118),"x-rippon":(732,318),"x-bearns":(618,52),"x-tradeford":(548,228),"x-moonseye":(440,232),"x-jhaampe":(340,200),"x-blue-lake":(466,256),"x-neatbay":(726,262),"x-siltbay":(712,228),"x-witness-stones":(650,168),"x-elderling-city":(40,150),"x-skill-road":(180,172),"x-stone-garden":(110,104),"x-quarry":(60,216),"x-bingtown":(432,476),"x-divvytown":(522,640),"x-others-island":(642,762)}
for o in ops:
    if o["col"]=="codex" and o["id"] in NEWMAP: o["data"]["map"]={"x":NEWMAP[o["id"]][0],"y":NEWMAP[o["id"]][1]}
mops=[{"op":"merge","col":"codex","id":k,"data":{"map":{"x":v[0],"y":v[1]}},"ifMissing":"skip"} for k,v in NEWMAP.items()]
upd={"updates":[{"id":"2026-12-07-encyclopedia","note":"Encyclopedia for Farseer and Ship of Magic chapters 1–4, and your bookmark","ops":ops},{"id":"2026-12-07-map-layout","note":"Map pins moved to the new map layout","ops":mops}]}
json.dump(upd,open('/home/claude/elderlings-ledger/updates.json','w'),ensure_ascii=False,indent=1)
print(len(E),'entries',len(by_ch),'chapter tags',len(ops),'ops')
# sanity: related ids exist
ids={x[0] for x in E}
bad=[(i,r) for i,d,_ in E for r in d['related'] if r not in ids]
print('bad related:',bad)
