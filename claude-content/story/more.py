from stlib import *

# ---------- relationship arcs: v from -5 (enemies) to +5 (as close as it gets) ----------
A('f-fitz','f-burrich',"Fitz and Burrich",[
 ('fa01',1,"Duty","Burrich takes charge of the boy because he's told to."),('fa02',-1,"Nosy taken","He takes the puppy away to stop the Wit."),('fa03',2,"Losing him","Upset that Fitz will be raised in the keep."),
 ('fa15',4,"The fight for him","Nurses him all night; beat Galen at the Witness Stones."),('fa17',-3,"The Wit quarrel","Condemns the bond with Smithy."),('fa18',-4,"Banished","Bans Fitz from the stables."),
 ('fa22',3,"Rescue","Follows Fitz by the Wit and gets him out."),('fr00',3,"Seen as a man","Fitz sees him as a person and sends him home."),('fr13',2,"Axe lessons","Patches him up; asks questions Fitz won't answer."),
 ('fr22',3,"Roles reverse","Fitz takes the wounded Burrich in."),('fr26',3,"Straight talk","Calls Fitz self-destructive to his face."),('fr31',5,"The spit","Curses him and gives him the poison that saves him."),
 ('fr33',5,"The grave","Digs him up and calls him back."),('fq01',4,"Rehabilitation","Coaches him back into being human."),('fq02',-4,"Savaged","Fitz tears into him; he walks out."),
 ('fq03',-3,"Gone","Leaves Fitz behind."),('fq07',0,"With Molly","Fitz sees him with Molly."),('fq38',1,"Let go","Fitz sees they've accepted his death."),('fq41',1,"Separate lives","Burrich and Molly marry; Fitz stays hidden."),
])
A('f-fitz','f-chade',"Fitz and Chade",[
 ('fa04',3,"The stair","A teacher who actually talks to him."),('fa05',1,"The test","Part of a test of loyalty."),('fa09',3,"Lady Thyme","Partners on a mission."),('fa12',3,"Family secret","Shares he's the king's half-brother."),
 ('fa18',3,"Apology","Admits he neglected Fitz."),('fa19',2,"Expendable","Everyone is expendable for the kingdom."),('fr17',-1,"Lashing out","Fitz turns on him; apologies don't always mend."),
 ('fr20',0,"Drugging the king","Admits he has supplied Shrewd's drugs."),('fr27',2,"Conspirators","Plotting together to reach the king."),('fq01',3,"Overjoyed","Thrilled Fitz lives; Fitz resents it."),
 ('fq02',-1,"Pushing","Pushes him back to duty."),('fq21',-2,"The child","Clash over Fitz's daughter."),('fq23',1,"Seeing his side","The Fool helps Fitz understand him."),
])
A('f-fitz','f-verity',"Fitz and Verity",[
 ('fa01',0,"Amused","Verity's first reaction is a laugh."),('fa18',4,"A Farseer","Calls Fitz family; takes his strength."),('fa23',4,"Saved","Kills Galen through Fitz."),('fr03',4,"Warmth","Real affection in the tower."),
 ('fr07',2,"Leaking dreams","Fitz's private life spills into Verity's mind."),('fr13',2,"Still a servant","A sword and a reminder of rank."),('fr21',4,"Backing him","Supports Fitz's refusal to relay Shrewd's orders."),
 ('fq03',0,"Revenge first","Fitz puts killing Regal ahead of his king."),('fq09',2,"The command","Saves Fitz with an order he can't refuse."),('fq22',3,"Pleading","Visions of Verity asking for help."),
 ('fq33',3,"Found","A gaunt king, barely there."),('fq37',4,"Feeling again","Thanks Fitz for helping him feel."),('fq38',5,"One body","They swap bodies for a night."),('fq39',5,"Goodbye","Verity becomes his dragon."),
])
A('f-fitz','f-molly',"Fitz and Molly",[
 ('fa02',2,"Street friends","Two kids on the edges of the town."),('fa06',2,"Her mother's writing","Reconnecting."),('fa11',2,"Friends again","She's angry at the king; he listens."),('fa17',-1,"Drifting","He withdraws and loses touch."),
 ('fr03',-3,"Lies","Furious about his lies and drinking."),('fr08',4,"Confession","They admit their love."),('fr12',5,"Lovers","Despite Regal's warning."),('fr14',5,"Winterfest","One perfect night."),
 ('fr17',2,"The betrothal","She takes the news better than he does."),('fr23',-2,"Separate for safety","She rejects being kept away."),('fr27',-4,"She leaves","To protect someone she loves more."),
 ('fq07',-2,"From afar","He sees her with Burrich."),('fq11',0,"A daughter","He dreams their child's birth."),('fq38',-1,"Acceptance","She's mourned him and moved on."),
])
A('f-fitz','f-regal',"Fitz and Regal",[
 ('fa01',-2,"Get rid of him","Suggests quietly disposing of the boy."),('fa03',-2,"A lesson","Fitz is used as Regal's object lesson."),('fa21',-3,"Pressure","Demands progress on the murder."),('fa22',-5,"The frame","Sets Fitz up to take the blame."),
 ('fa24',-4,"Unpunished","Walks away clean."),('fr19',-4,"Stripping the kingdom","Fitz blocks his horse sale."),('fr29',-5,"King-in-Waiting","Takes the title; Fitz kills his coterie."),('fr31',-5,"Torture","Has Fitz tortured."),
 ('fq09',-5,"The attempt","Fitz tries to poison him."),('fq19',-5,"The hunt","Regal hunts him personally."),('fq40',-3,"The command","Fitz binds him to serve the queen instead of killing him."),
])
A('f-fitz','f-fool',"Fitz and the Fool",[
 ('fa03',0,"A pale face","Glimpsed at court."),('fa07',1,"First riddle","A prophecy Fitz can't parse."),('fa13',1,"Naming Smithy","Helps name the puppy."),('fa15',2,"Warnings","Warns that Galen may kill him."),
 ('fr04',1,"Teasing","Needling as affection."),('fr14',3,"Allies","Apologises; proposes standing together."),('fr15',3,"The truth","White Prophet and Catalyst."),('fr26',2,"Beaten","Reports Regal's schemes."),
 ('fq20',4,"Nursing","Takes Fitz in and hides him."),('fq21',2,"The lie","Fitz lies to him about the child."),('fq31',5,"A bond","A Skill-bond forms between them."),('fq39',4,"Staying","Insists on staying with Fitz."),
])
A('f-fitz','f-nighteyes',"Fitz and Nighteyes",[
 ('fr04',2,"The cage","Bought from a fighting-pit dealer."),('fr09',3,"Slipping in","The bond deepens despite Fitz."),('fr11',5,"A name","The wolf names himself; the bond is sealed."),('fr21',5,"Defender","Defends Fitz's mind against the Skill."),
 ('fr33',5,"One body","Fitz lives in the wolf."),('fq07',3,"The pack","Nighteyes leaves to run with wolves."),('fq15',5,"Back","Returns, bound by Verity's command too."),('fq19',4,"No hiding","Refuses to let Fitz escape into him."),('fq41',5,"Together","They grow old together."),
])
A('f-fitz','f-kettricken',"Fitz and Kettricken",[
 ('fa20',-1,"Poisoner","She poisons him to stop an assassin."),('fa21',0,"Understood","Rurisk explains why."),('fr05',3,"Adviser","He becomes her quiet counsellor."),('fr09',2,"On foot","He brings her back."),
 ('fr19',3,"Holding her back","Talks her out of moving against Regal."),('fr27',4,"Co-conspirators","She fakes a miscarriage for the plan."),('fq21',-2,"The heir","She wants his daughter as heir."),('fq26',2,"The journey","He keeps the party together."),('fq38',3,"For Verity","He lends Verity his body for her."),
])
A('f-verity','f-kettricken',"Verity and Kettricken",[
 ('fa23',1,"Married through Fitz","The marriage sealed by Skill."),('fr07',-1,"Scolded","He rebukes her in public."),('fr08',2,"Bold","Her funeral march lifts him."),('fr11',1,"Distracted","He treats her as someone to keep busy."),
 ('fr18',3,"Her idea","He seizes her Elderlings idea."),('fq20',-1,"Mourning","She believes him dead."),('fq33',-2,"Unrecognisable","She flees from him."),('fq34',3,"Embrace","She holds him again."),('fq38',5,"One night","Through Fitz's body."),('fq39',4,"Goodbye","He leaves in the dragon."),
])
A('f-verity','f-regal',"Verity and Regal",[
 ('fa01',-1,"Brothers","Verity ignores Regal's suggestion."),('fr06',-1,"Trust","Verity waves off Regal's interest in his wife."),('fr18',-4,"Rivalry","Half-brothers' hostility shows."),('fr25',-5,"Reported dead","Regal profits from his 'death'."),('fq40',-3,"Defeated","Regal steps aside for Verity's heir."),
])
A('f-burrich','f-molly',"Burrich and Molly",[
 ('fr20',0,"Messenger","She knows his history with Patience."),('fr23',1,"Nursing a drunk","She tends him at Patience's request."),('fq01',2,"Nights out","He comes home smelling of a woman."),('fq07',3,"Together","Fitz sees them."),
 ('fq11',4,"The birth","He helps deliver her baby."),('fq36',4,"The bees","She saves him and Nettle."),('fq38',5,"Love","They've grieved Fitz and love each other."),('fq41',5,"Married","Marriage and more children."),
])
A('f-fitz','f-starling',"Fitz and Starling",[
 ('fq11',1,"A curious minstrel","She seeks his company."),('fq12',1,"The song","She sings of the Witted Bastard."),('fq13',2,"A debt","He once saved her brother."),('fq16',0,"Blunt","She says Molly was never going to wait."),
 ('fq17',1,"Her fingers","Hurt because of him."),('fq21',-1,"Told","She tells Kettricken about the child."),('fq30',1,"Offer","He deflects."),('fq38',3,"Yes","He accepts her."),
])
A('f-fitz','f-shrewd',"Fitz and Shrewd",[
 ('fa03',1,"The covenant","Hired, not adopted."),('fa05',-2,"The test","Cold dismissal; later an apology."),('fr01',2,"Inside his mind","Fitz feels the old king's weight."),('fr14',2,"Tending him","Fitz cleans his rooms."),
 ('fr16',-2,"Refused","Won't let him marry Molly."),('fr17',-2,"Betrothal","Orders him to marry Celerity."),('fr26',2,"Borrowed strength","Lends Fitz strength to reach Verity."),('fr29',3,"The last Skill","Dies reaching Verity through him."),
])
A('f-fitz','f-patience',"Fitz and Patience",[
 ('fa12',0,"A strange lady","He doesn't know who she is."),('fa13',2,"Smithy","She gives him a dog and grieves."),('fa19',3,"The earring","Gives him Chivalry's earring."),('fr03',3,"Care","Spots the poison's after-effects."),
 ('fr04',1,"Warnings","Warns him off Molly."),('fr12',3,"Confidante","He confides in her."),('fr30',4,"In the dungeon","Visits and keeps him informed."),('fq00',2,"Mourning","She believes he's dead."),
])
A('f-fitz','f-galen',"Fitz and Galen",[
 ('fa12',-2,"Hostile","Hates him before lessons begin."),('fa14',-3,"Singled out","Cruelty in class."),('fa15',-5,"The beating","Beats him; the students join in."),('fa16',-5,"False lessons","Pushes him towards suicide."),('fa23',-5,"Galen dies","Killed by Verity through Fitz."),
])
A('ronica','davad',"Ronica and Davad",[
 ('som03',-2,"The offer","She refuses to sell; they blame the Satrap."),('som03',2,"Old friends","They reaffirm the friendship as he leaves."),
])
A('althea','kyle',"Althea and Kyle",[
 ('som02',-4,"Confined","He denies her the ship, hits her and confines her."),
])
A('kennit','sorcor',"Kennit and Sorcor",[
 ('som04',1,"Captain and mate","Sorcor waves off Kennit's ambition with Divvytown's custom."),
])

# ---------- rules of magic, as the books reveal them ----------
R('x-skill',[("Runs in the Farseer bloodline; royal bastards were traditionally not taught it.",'fa12'),
 ("Using it brings an intoxicating pleasure that can pull a user out of himself.",'fa15'),
 ("A coterie is a group of Skill-users joined to each other, traditionally to serve the king.",'fa16'),
 ("Strength can be lent through a Skill-link, at a real cost to the one giving it.",'fa18'),
 ("It can kill at a distance, through another person's link.",'fa23'),
 ("A Skilled mind can be invaded and left with suggestions that linger.",'fa16'),
 ("Heavy use wastes the body: the user stops eating, sleeping and caring for himself.",'fr11'),
 ("Strength can also be taken from someone without their consent.",'fr29'),
 ("A strong user can command another's will, even against their wishes.",'fq09'),
 ("The Skill-river is a vast current of raw magic that can dissolve a user.",'fq22'),
 ("Old roads and standing stones are steeped in Skill and can carry or swallow a traveller.",'fq24'),
 ("Touching raw Skill marks the skin.",'fq34'),
 ("Stone dragons are made by coteries pouring their memories and lives into the carving.",'fq35')])
R('x-wit',[("Lets a person share senses and feelings with an animal.",'fa02'),
 ("It is widely despised, and the Witted are persecuted.",'fa02'),
 ("A Witted person can sense living things, and the Forged don't register at all.",'fa10'),
 ("Losing a bonded partner is a wound that affects the human directly.",'fa17'),
 ("The bond can defend a mind against Skill attacks.",'fr21'),
 ("Bonded partners can call each other across distance.",'fa22'),
 ("A dying mind can pass into its bonded animal.",'fr32'),
 ("The bond is two-way: the animal changes the human too, including his sense of time.",'fq05'),
 ("The Old Blood bond as adults, carefully, and think early bonds are dangerous.",'fq06'),
 ("Blood and the Wit can wake the stone dragons.",'fq39')])
R('x-forging',[("The Forged come back without feeling or connection to others.",'fa10'),
 ("The Wit can't sense them.",'fa10'),
 ("No one has found a way to restore them.",'fa18'),
 ("Its purpose, as Chade sees it, is terror.",'fr20')])
R('x-liveships',[("Built from wizardwood.",'som02'),
 ("A liveship wakes once three members of the family, from successive generations, have died aboard.",'som02')])
R('x-wizardwood',[("Even a small carved charm can speak.",'som01'),
 ("Liveships are made of it.",'som02')])
R('x-elfbark',[("Eases Skill-pain and exhaustion.",'fq05'),
 ("It's used to keep slaves docile.",'fq05'),
 ("Long use creates dependence; giving it up hurts.",'fq31')])
R('x-carris-seed',[("A powerful stimulant that keeps someone going past exhaustion, at a cost.",'fa10')])
R('x-the-others',[("Can cast glamours to bewitch visitors.",'som01'),
 ("Will answer a question, for a price.",'som01')])
R('x-sea-serpents',[("They shed their skins as they travel.",'som00'),
 ("Some carry ancient memories, marked by golden false-eyes.",'som00')])

# ---------- video titles and one-line pitches ----------
TITLES['b-0']=("A bastard with no name is raised by a stablemaster, trained by an assassin, and caught between two forbidden magics.",
 ["The Royal Bastard Turned Assassin","The King's Secret Weapon Is a Child","Raised in a Stable, Trained to Kill","No Name, Two Magics, One Bastard","The Most Unwanted Boy in the Kingdom"])
TITLES['b-1']=("A kingdom rots from the inside while one loyal assassin tries to hold on to everyone he loves.",
 ["Loyalty Will Get You Killed","The Wolf, the King and the Traitor Prince","How to Steal a Throne Without a War","The Assassin Who Couldn't Save His King","A Kingdom Rotting From the Inside"])
TITLES['b-2']=("Back from the dead, a broken assassin crosses a kingdom to find his missing king.",
 ["Back From the Dead, Out for Revenge","One Man, One Wolf, One Missing King","The Road That Eats Your Mind","What It Costs to Wake a Legend","Hunting the King Who Vanished"])
TITLES['b-3']=("Living ships, a pirate who wants a crown, and a family tearing itself apart over who gets to sail.",
 ["The Ships Are Alive","A Pirate Who Wants to Be King","Pirates, Priests and Living Ships","The Family Ship Is Waking Up","Serpents Rising"])
TITLES['s-farseer']=("The bastard who gave everything to a crown that never claimed him.",
 ["Fantasy's Most Heartbreaking Hero","The Assassin, the Wolf and the Fool","Born Nameless, Raised to Kill","Duty Until It Breaks You","The Bastard Who Saved a Kingdom"])
TITLES['s-liveship']=("Living ships, sea serpents and pirates, in a trading town where the old ways are dying.",
 ["Living Ships and a Pirate King","Fantasy on the High Seas","Where Ships Remember Their Dead","Bingtown Is Changing","The Trilogy Without Fitz"])
TITLES['s-realm']=("One world, two very different ways of telling it.",
 ["From Assassins to Liveships","One World, Two Stories","What Farseer Fans Should Know Before Liveship"])

# ---------- key lines (paraphrased: add the exact wording from your copy) ----------
L('fa01','f-fitz',"Old Fitz explains that Farseer children are named for the virtues they're expected to grow into, before admitting he was given no name at all.","The whole trilogy in one opening move: a family of meaningful names, and a boy outside it.",'pattern',"names belonging")
L('fa01','f-burrich',"Burrich, asked what to call the boy, settles on 'Fitz', a word that only means bastard.","His first name is a label. Watch how every later name Fitz gets is something he earns or chooses.",'character',"names")
L('fa02','f-burrich',"Burrich tells the boy the Wit is a shameful perversion that will make him less than a man.","Too fierce to be just disapproval. On a reread you can hear a man talking about himself.",'hint',"wit secrets")
L('fa03','f-shrewd',"Shrewd pins the silver pin on Fitz and spells out the bargain: food, education and protection, in exchange for being the king's man.","The founding contract of Fitz's life: loyalty as a transaction.",'character',"duty power")
L('fa04','f-chade',"Chade doesn't dress it up: he will teach Fitz to kill quietly for the king.","Honesty as kindness. Chade never lies to Fitz about what the work is.",'character',"mentors")
L('fa05','f-chade',"Chade apologises for the theft test and promises Fitz he will never be tested that way again.","An adult apologising to a child, rare in this court, and a promise the life they lead makes hard to keep.",'character',"mentors secrets")
L('fa07','f-fool',"The Fool stops Fitz in a corridor and gives him a riddling warning that sounds like nonsense.","The first prophecy. Keep a list of every 'nonsense' line the Fool says to Fitz.",'hint',"prophecy")
L('fa10','f-chade',"Chade names what was done to the people of Forge: they've been Forged, cut off from all human feeling.","A new word for a new horror. The series defines humanity by what Forging removes.",'reference',"forging monsters")
L('fa12','f-chade',"Chade lets slip that he is the king's half-brother, refused the Skill as a bastard.","Fitz's future written in someone else's past: a royal bastard kept in the shadows.",'reference',"belonging skill")
L('fa13','f-patience',"Patience, seeing Chivalry's face in Fitz, cries that he should have been her son.","The woman most wronged by Fitz's existence wishes he were hers. Grief and love in one line.",'character',"family love")
L('fa15','f-fool',"The Fool tells Fitz that Burrich went to the Witness Stones and fought Galen for him, and won.","Burrich's love is reported second-hand, never spoken. That's how Burrich loves.",'character',"mentors")
L('fa18','f-verity',"Verity, after taking Fitz's strength, apologises and calls him a Farseer.","The first time anyone gives him the family name.",'character',"names belonging")
L('fa19','f-chade',"Chade tells Fitz that everyone is expendable for the good of the kingdom, himself and Fitz included.","The creed of the trilogy, stated plainly. Fitz spends three books testing it.",'pattern',"duty")
L('fa20','f-kettricken',"Fitz realises the Mountain royals have been serving their guests themselves.","A whole philosophy of rule shown in one image.",'reference',"mountain power")
L('fa22','f-regal',"Regal gloats over the captured Fitz, laying out how the blame will fall on him.","The villain monologue, done straight. Regal wants Fitz to know he lost.",'craft',"power")
L('fa24','f-fitz',"The epilogue ends with old Fitz's friend quietly telling him 'No'.","A tiny, unexplained exchange that tells you the narrator has a whole present-day life.",'hint',"memory")
L('fr00','f-fitz',"Old Fitz asks whether he has any right to write about magics and traditions he never truly belonged to.","The narrator doubting his own authority.",'craft',"memory belonging")
L('fr03','f-molly',"Molly tells Fitz she's sick of his lies and his drinking, and that her family has suffered while he was away.","She names his double life as a betrayal before he understands it is one.",'character',"love secrets")
L('fr10','f-fool',"The Fool mocks Fitz for never asking why so few people have the Skill any more.","A question the book wants you to ask, and it's answered a book later.",'hint',"skill")
L('fr11','f-nighteyes',"The wolf tells Fitz his name: Nighteyes.","A name chosen, not given. The opposite of 'Fitz'.",'pattern',"names wit")
L('fr13','f-verity',"Verity tells Burrich that none of them have a choice any more.","The war has eaten everyone's freedom, the prince's included.",'character',"duty war")
L('fr15','f-fool',"The Fool explains that he is a White Prophet and Fitz his Catalyst, the one who changes the course of things.","The trilogy's private mythology, spelled out.",'reference',"prophecy")
L('fr17','f-chade',"Chade warns Fitz that an apology doesn't always mend what was broken.","Fitz's sharp tongue is a theme. This is the warning label.",'pattern',"love")
L('fr20','f-molly',"Molly reveals that Patience once loved Burrich, and that Burrich chose his oath to Chivalry over her.","A whole tragedy in a line of gossip, and the key to Burrich.",'reference',"duty love")
L('fr25','f-fool',"The Fool insists Verity is alive and begs Fitz not to harm the king.","Loyalty without evidence, from the person who sees furthest.",'character',"prophecy")
L('fr28','f-burrich',"Burrich and Nighteyes scold Fitz for thanking them for doing what anyone loyal would do.","Duty as something you don't get thanked for.",'pattern',"duty")
L('fr31','f-burrich',"Burrich, apparently drunk, curses Fitz and spits on him, and the spit carries a merciful poison.","Love disguised as contempt. Burrich's finest moment.",'craft',"love duty")
L('fr33','f-burrich',"Burrich calls Fitz back again and again while Fitz runs as a wolf.","The man who raised him refuses to let him go.",'character',"mentors")
L('fq00','f-fitz',"Old Fitz describes coming back from death as being returned to his duties as much as to life.","Resurrection as a debt.",'craft',"duty")
L('fq05','f-nighteyes',"Nighteyes puts it simply: kill Regal and his pack, or be hunted forever.","Wolf logic cuts through human hesitation.",'character',"wit")
L('fq06','f-rolf',"Black Rolf's people worry that Fitz and Nighteyes bonded far too young.","An insider's verdict on how Fitz learned the Wit: alone and wrong.",'reference',"wit belonging")
L('fq16','f-starling',"Starling tells Fitz bluntly that he was a fool to expect Molly to wait for him.","The harsh truth from the only person not invested in his romance.",'character',"love women")
L('fq19','f-nighteyes',"When Fitz tries to escape into him, Nighteyes refuses to let him.","The wolf insists Fitz stay human.",'pattern',"wit")
L('fq21','f-fitz',"Fitz denies that the child is his.","Protection by self-erasure, his worst habit.",'character',"family secrets")
L('fq26','f-starling',"Starling claims the Fool is a woman, and in love with Fitz.","A claim Fitz dismisses. The book leaves it there.",'hint',"gender love")
L('fq28','f-kettle',"Kettle confesses she was exiled for killing a member of her own coterie with the Skill.","Her guilt mirrors Fitz's: two killers looking for a way to make it mean something.",'character',"skill")
L('fq35','f-kettle',"Kettle reveals that dragons were always shared work, made by whole coteries, and takes back her name, Kestrel.","The Elderlings mystery answered, and another name reclaimed.",'reference',"elderlings names")
L('fq37','f-verity',"Verity thanks Fitz for helping him feel again.","Even his king's love comes through the Skill.",'character',"duty")
L('fq38','f-fitz',"Fitz bargains with Verity: his memories for the dragon, in exchange for one last look at Molly.","He gives up the past to see the future he can't have.",'craft',"love memory")
L('fq40','f-fitz',"Instead of killing Regal, Fitz burns a single command into his mind: serve Kettricken and her heir.","Revenge turned into control.",'character',"power")
L('fq41','f-fitz',"Fitz and Nighteyes still dream of carving dragons.","The last image of the trilogy is a longing.",'craft',"memory elderlings")
L('som00','maulkin',"Maulkin rouses the tangle, sure it's time to go, while the others hesitate.","Leadership by half-memory.",'pattern',"memory power")
L('som01','kennit',"Kennit sees through the Other's glamour, takes his answer, smashes its bauble and mocks it.","Kennit introduced in three verbs: see through, take, break.",'character',"power")
L('som01','charm',"Kennit's wizardwood charm speaks up and sends him back to his ship in a hurry.","Who is talking, and on whose side?",'hint',"")
L('som01','berandol',"Berandol tells Wintrow he must go home because his grandfather is dying.","Duty to family, delivered by the faith Wintrow chose instead.",'character',"duty family")
L('som02','kyle',"Kyle tells Althea she'll never captain the Vivacia: one of his sons will.","Inheritance, gender and power in one sentence.",'character',"women family power")
L('som02','paragon',"Paragon listens as Davad and Mingsley discuss breaking him up for salvage.","A living ship hearing himself discussed as timber.",'craft',"ships")
L('som03','ronica',"Ronica refuses Davad's offer, citing tradition and the family's history.","Tradition as resistance, and as a trap.",'character',"trade women")
L('som04','sorcor',"Sorcor tells Kennit that Divvytown's people just want to stay free.","The plainest statement of what Kennit's ambition is up against.",'pattern',"freedom power")
L('som04','kennit',"Kennit pays Ivro and takes the pain as punishment for a bad decision.","He punishes himself carefully and in private.",'character',"body")
