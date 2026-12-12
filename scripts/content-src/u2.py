"""After Test 1: Nation and country, Israel's 2026 election and parties, Chanukah, current events, and (decks 6-11, from
sinai.py) Sinai to the Shoftim. The class treats everything after Test 1 as one section.
Sources (David's Drive, School 2026-27 / Jewish Studies):
  Unit 2 - Becoming a Nation / "Nation & Country - Judaics" (David's paper: Britannica, VOA, Oxford)
  Israel's Election 2026 / "Israel Election 2026 - 10th grade honors" (David's JTA tracker assignment) and
    "Political Parties in the Running Israel's Election" (Unpacked for Educators guide; summarized, not copied)
  Holidays / "At home assignment - Chanukah reading & reflection" (David's answers; the article itself is not in Drive)
The rest of Unit 2 (through Lesson 2.3) is already in Test 1, decks 3 and 5."""
DIR = "unit-02-nation-and-israel-today"
KEY = "N"

DECKS = [
 ("Nation and Country", "The two words are not the same. A nation is about who people are: a shared history, culture, language and sense of unity. A country is about who governs a piece of land. The Torah's story shows a nation that existed long before it had a country.", [
  ("Two different words", "Your paper's three sources (Britannica, VOA and Oxford) agree on the core difference: identity versus government.", [
   ("Nation", "A group of people who share an identity: a common history, culture, language and a sense of unity.", "Who the people are.",
    ("A group shares one language, history and holidays, but lives across three countries and governs none of them. By your paper's definitions, what are they?", "A nation without a country",
     [("A country", "A country needs its own government and borders; they have neither."), ("A nation-state", "A nation-state is one nation with its own country."), ("Not a nation, since they have no land", "A nation is defined by shared identity; land is not required.")],
     "Shared identity makes a nation; governing land would make a country.")),
   ("Country (state)", "A political unit with a government, defined borders and independence. In politics it is often called a state.", "Who governs the land.",
    ("Which detail shows a place is a country, not only a nation?", "It has its own government and borders",
     [("Its people share one language", "A shared language marks a nation, not a country."), ("Its people tell one common history", "Shared history is part of a nation's identity."), ("Most of its people keep the same holidays and customs", "Shared culture marks a nation; a country is about who governs.")],
     "Government, borders and independence make a country.")),
   ("Sovereignty", "Political independence: the state governs itself instead of answering to an outside power (Britannica).", "Rules itself.",
    ("A territory has its own laws and borders but is ruled by an empire far away. Which part of being a country does it lack?", "Sovereignty",
     [("A shared culture", "Culture belongs to the nation, not the country."), ("Defined borders", "It already has borders."), ("A common language and history", "Those are parts of a nation's identity.")],
     "Being ruled from outside means it is not independent.")),
   ("Nation-state", "A country made up of, or led by, a single people that shares one identity (Britannica and VOA).", "One people, one country.",
    ("Which is the best example of a nation-state?", "One people governing its own country",
     [("Many peoples sharing one government equally", "That is a country with many nations."), ("One people spread across several countries", "That is a nation without its own country."), ("A government whose citizens share no common identity", "With no shared identity there is no single nation.")],
     "One nation plus its own state.")),
   ("Identity vs. government", "The short way to tell the words apart: one is about who people are, the other about who rules a piece of land. A nation can exist without a country, and a country can hold many nations.", "Who vs. who rules.",
    ("A student says 'nation' and 'country' always mean the same thing. What is the best reply?", "Not always: one is identity, one is government",
     [("Yes, since every nation has exactly one country", "A nation can exist without a country, and a country can hold many nations."), ("No, because a country has no people in it", "A country has people; it is defined by its government and borders."), ("Yes, both mean a group living near each other", "Living close together is not a shared identity.")],
     "Same in everyday speech sometimes, but not in meaning.")),
   ("Two meanings of 'nation'", "VOA: sometimes the word just means a country; its other meaning is the people of an area joined by a common culture or identity. The second meaning is the one that matters here.", "Country, or people.",
    ("In the sentence 'The president spoke to the whole nation on TV,' which meaning is used?", "Nation meaning the country",
     [("Nation meaning a people without a country", "Here it just means everyone in the country."), ("Nation meaning one extended family", "A family is far smaller than a nation."), ("Nation meaning followers of one religion", "Neither VOA meaning is about religion alone.")],
     "Everyday speech uses it as a synonym for country.")),
   ("Oxford's word 'considered'", "Oxford calls it a country 'considered as' a group with the same language, culture and history. Your paper's point: the land is the country, and the people who share an identity are the nation.", "Land vs. people.",
    ("Why does your paper say the word 'considered' matters in Oxford's definition?", "It separates the land from the people",
     [("It shows the dictionary is unsure", "It is about how you look at a country, not doubt."), ("It means a nation must own land", "The point is the reverse: the people, not the land, are the nation."), ("It means every country holds exactly one nation", "A country can hold many nations.")],
     "Same place, seen as land (country) or as people (nation).")),
  ]),
  ("A nation before a country", "Your paper's 'why this matters': the Torah shows the Jewish people became a nation long before they had a country, in four stages.", [
   ("Nation before a country", "The Torah shows the Jewish people had a shared identity, laws and mission long before they had their own land.", "Identity first, land last.",
    ("Which moment shows Israel was a nation but not yet a country?", "Sinai, in the desert with no land",
     [("Entering the land under Yehoshua", "With land and later kings, they then had a country."), ("Yaakov's household of 70 arriving in Egypt", "That is still a family, not yet a nation."), ("G-d's promise to Avraham in Genesis 12", "Then the nation and the land were only promises.")],
     "At Sinai: laws, mission and the name 'holy nation', but no territory.")),
   ("Stage 1: the promise to Avraham", "G-d's covenant promises Avraham he will become a great nation and his descendants will receive the land; at that point both are only promises.", "Only promises.",
    ("At the covenant with Avraham, what does the Jewish people have?", "Only promises of nationhood and land",
     [("A land but no nation yet", "The land too is only promised."), ("Shared laws from Sinai and a portable sanctuary", "Sinai and the Mishkan come generations later."), ("A nation but no land", "There is only Avraham's family; the nation is promised.")],
     "Stage 1 is all promise.")),
   ("Stage 2: Egypt and the Exodus", "In Egypt the family grows into a people. Pharaoh calls them 'the people of the Children of Israel,' and G-d takes them out together, giving them freedom and a shared history.", "A people, freed together.",
    ("Pharaoh calls them 'the people of the Children of Israel.' What does this show?", "Even outsiders saw them as one distinct people",
     [("They already had their own country", "They were slaves in Egypt with no land."), ("They were still only Yaakov's household", "'People' means far more than one household."), ("They had already accepted the Torah's laws at Sinai", "Sinai comes after the Exodus.")],
     "Stage 2: a people, not yet a nation with laws or land.")),
   ("Stage 3: Sinai", "At Har Sinai they receive the Torah and are called 'a kingdom of priests and a holy nation': shared laws, beliefs and a mission, but still in the desert with no land.", "Laws, no land.",
    ("After Sinai, what did the Israelites still lack to be a country?", "Their own territory",
     [("Shared laws", "Sinai gave them laws."), ("A shared mission as a holy nation", "'Kingdom of priests' is that mission."), ("A leader", "Moshe led them.")],
     "A country needs land and government over it.")),
   ("Stage 4: entering the land", "After forty years in the desert, under Yehoshua, they enter Eretz Yisrael. With their own territory and, later, their own kings, the nation finally has a country.", "Land and kings.",
    ("Which pair finally gave the nation a country?", "Land and, later, its own kings",
     [("The Torah and the Mishkan", "Those came in the desert, with no land."), ("Freedom and crossing the sea", "Freedom came first, still with no land."), ("Avraham's promises and brit milah", "Those are promises and a sign, not a state.")],
     "Territory plus self-rule.")),
  ]),
 ]),
 ("Israel's 2026 Election", "Israel voted on Tuesday, October 27, 2026, and your class followed it on JTA's tracker. The rules (120 seats, 61 for a majority, the threshold, coalitions) are in Test 1. This deck is what actually happened, and why a 61-seat coalition can add up on paper and still fail.", [
  ("Following the results", "Polls, exit polls and counted votes are different kinds of information. The assignment warned: don't treat polling estimates as results.", [
   ("JTA", "The Jewish Telegraphic Agency: a news organization founded in 1917 that covers Jewish affairs, rated least biased with high factual reporting.", "Since 1917.",
    ("Why did the assignment use JTA as its source?", "It's rated least biased and highly factual",
     [("It is run by an Israeli political party", "It is professional journalism, not advocacy."), ("It is the official office that counts Israel's votes", "It reports the count; it is not the election office."), ("It covers only right-wing parties", "It covers a range of Jewish political views.")],
     "Media Bias/Fact Check: least biased, high factual reporting, high credibility.")),
   ("Polls vs. results", "A poll or exit poll is an estimate of how people will vote or voted; only counted votes are results.", "Estimate vs. count.",
    ("At 3 p.m. on election day, JTA showed Likud at 27 seats from a poll of polls. What is the best conclusion?", "Likud led the polls; no votes were counted yet",
     [("Likud had officially won 27 Knesset seats by then", "That was a projection; no votes were counted yet."), ("Likud would form the next government", "27 is far short of 61."), ("The polls had turned out to be wrong", "There was no count yet to compare them to.")],
     "A projection from polls, updated before any votes were counted.")),
   ("Exit polls", "Surveys of voters leaving the polling stations, released when voting ends (10 p.m. Israel time). In 2026 they disagreed a lot: Netanyahu's bloc got anywhere from 51 to 62 seats, 54 on average.", "Asked on the way out.",
    ("The exit polls gave Netanyahu's bloc anywhere from 51 to 62 seats. What does that spread show?", "They couldn't settle who reaches 61",
     [("Netanyahu's bloc had clearly won a majority", "Only one poll reached 62; the average was 54."), ("The vote count was already finished", "Exit polls come out before the count."), ("Every exit poll agreed within a seat or two", "A spread of 11 seats is real disagreement.")],
     "A range that straddles 61 settles nothing.")),
   ("No bloc reaches 61", "With 79% of polling stations counted, the right bloc had 53 seats (its range was 52 to 55), Arab parties 18 and the left bloc 49, so no camp had a majority.", "Short of 61.",
    ("With 79% counted: right bloc 53, Arab parties 18, left bloc 49. What follows?", "Coalition talks decide who governs",
     [("Likud governs because it is the largest party", "The largest party is not automatically the government."), ("The left bloc governs as the runner-up", "49 is even further from 61."), ("A new election is held at once", "First, leaders try to build a coalition.")],
     "No camp has 61, so it comes down to negotiations.")),
   ("Largest party in 2026", "Likud led the count with 27 seats.", "27.",
    ("Likud had 27 seats, the most of any party. How many more seats does it need from partners for a majority?", "34",
     [("33", "61 − 27 = 34."), ("27", "That is what it has, not what it needs."), ("61", "That is the target, not the gap.")],
     "61 − 27 = 34.")),
   ("Runner-up in 2026", "Gadi Eisenkot's Yashar was second in the count with 21 seats.", "21.",
    ("Why can the runner-up party still try to form a government?", "Whoever builds 61 seats governs",
     [("The runner-up always becomes prime minister", "No such rule: it depends on building 61."), ("Second place gets bonus seats", "Seats come only from votes."), ("The largest party is barred from governing", "Likud can govern if it reaches 61.")],
     "The test is a 61-seat coalition.")),
   ("Double-envelope votes", "Ballots from soldiers, diplomats and others voting away from home, counted after the regular count; they can still move a seat.", "Counted last.",
    ("Why could the seat totals still shift after the regular count?", "Double-envelope votes were still uncounted",
     [("Exit polls get added to the count", "Exit polls are estimates; they are never counted."), ("The Knesset votes again on the final results", "Voters decide the seats, not the Knesset."), ("Parties can trade seats after the count", "Seats come only from votes.")],
     "Absentee ballots come in last.")),
  ]),
  ("Building a government", "Any 61 seats will do on paper. In practice, leaders rule each other out, and those red lines decide what can actually be built.", [
   ("Math vs. politics", "A coalition can reach 61 seats on paper and still be impossible, because its partners have ruled each other out or disagree on key policies.", "Adds up, won't hold.",
    ("Your coalition: Likud 27, Yashar 21, Shas 7, UTJ 6, Otzma Yehudit 6, Religious Zionism 6 = 73. What makes it unlikely?", "Yashar won't sit with Netanyahu",
     [("73 is short of a majority", "73 is more than 61."), ("Shas and UTJ are too small to count", "Every seat counts toward 61."), ("Likud isn't part of Netanyahu's bloc", "Likud leads that bloc.")],
     "Eisenkot ruled out sitting with Netanyahu.")),
   ("The key partner", "In your coalition, Yashar's 21 seats carry it: without them the Netanyahu bloc has only 52.", "Remove 21, fall to 52.",
    ("Why is Yashar the key piece of your 73-seat coalition?", "Without its 21 seats, the rest has only 52",
     [("It is the largest party", "Likud, with 27, is the largest."), ("It is a Haredi party", "Yashar is a centrist party."), ("It is already in Netanyahu's governing bloc", "It is an opposition party.")],
     "73 − 21 = 52, short of 61.")),
   ("Bennett's red line", "Naftali Bennett (Beyachad) said he will not sit in a government with Netanyahu under any circumstances, and that Itamar Ben-Gvir has no place in his government.", "Never with Netanyahu.",
    ("Bennett rules out Netanyahu and Ben-Gvir. What does that do to the Netanyahu bloc's options?", "Beyachad can't be its partner",
     [("It gives the bloc an easy majority", "Ruling out partners shrinks options."), ("Ben-Gvir must now lead the bloc", "Likud still leads it."), ("Likud must join Beyachad's government", "Bennett ruled Likud's leader out.")],
     "Fewer possible partners for Likud.")),
   ("Eisenkot's four conditions", "Any Arab or Haredi partner must accept Israel as a Jewish and democratic state, the Declaration of Independence, universal service, and Hamas as a terror group that must be destroyed.", "Four tests.",
    ("Why did Eisenkot say Ra'am won't be part of his next government?", "He doesn't see it meeting his four conditions",
     [("Ra'am already sits in Netanyahu's governing bloc", "Ra'am hasn't joined either camp."), ("Ra'am failed to cross the threshold", "That is not the reason JTA reports."), ("Ra'am refused to run in 2026", "Ra'am ran.")],
     "He doubts any Arab or Haredi party meets all four.")),
   ("Promises that bend", "JTA notes that leaders' promises about partners often change after the vote, but breaking a main promise can cost a party the voters who chose it.", "After the vote.",
    ("If Eisenkot joined Netanyahu after the vote, what risk does your answer point to?", "Losing the voters who chose him",
     [("Losing his Knesset seats at once", "Seats stay until the next election."), ("Being banned from the Knesset", "Nothing in the sources says so."), ("None, since voters expect it", "Voters chose Yashar as the alternative to Netanyahu.")],
     "Breaking the main promise risks his base.")),
  ]),
 ]),
 ("The Parties", "From the Unpacked guide your class used: who runs each party, where it stands, and what it campaigns on. The biggest issues in 2026: Haredi military service, the courts, the war's aftermath, and a Palestinian state.", [
  ("Netanyahu's coalition", "The five parties governing before the election.", [
   ("Likud", "Israel's biggest party: right-wing, led by Prime Minister Benjamin Netanyahu, strong on nationalism and security, for a free market, and governing since 2022.", "Netanyahu's party.",
    ("Which goal fits Likud's platform, according to JTA?", "Less power for the Supreme Court",
     [("A Palestinian state next to Israel", "That is the Democrats."), ("Civil marriage without a rabbi", "That is also the Democrats."), ("Military or civil service for every citizen", "That is Yashar's national service.")],
     "Likud wants elected leaders to have more control and to limit the Court.")),
   ("Otzma Yehudit", "'Jewish Power': a far-right party led by Itamar Ben Gvir, national security minister, who opposes a Palestinian state.", "Ben Gvir.",
    ("Bennett said one Netanyahu-bloc leader has 'no place' in his government. Which party does that leader head?", "Otzma Yehudit",
     [("Shas", "Shas is led by Aryeh Deri."), ("Yisrael Beiteinu", "Liberman's party is in the opposition."), ("United Torah Judaism", "UTJ is not the party Bennett named.")],
     "Ben-Gvir leads Otzma Yehudit.")),
   ("Shas", "A religious party for Orthodox Sephardi and Mizrahi Jews, led by Aryeh Deri: funds religious schools and welfare, and keeps Haredim exempt from military service.", "Deri.",
    ("A voter whose family came from Morocco wants funding for religious schools. Which party is aimed at this voter?", "Shas",
     [("United Torah Judaism", "UTJ represents Ashkenazi Haredim (Eastern Europe)."), ("Yisrael Beiteinu", "It opposes funding for the ultra-Orthodox."), ("Ra'am", "Ra'am represents Arab Israelis.")],
     "Sephardi and Mizrahi Jews have roots in the Middle East and North Africa.")),
   ("Religious Zionism", "A far-right party led by Bezalel Smotrich, the finance minister: for controlling and expanding settlements in Judea and Samaria (the West Bank).", "Smotrich.",
    ("A party wants Israel to keep control of and expand settlements in the West Bank. Which fits best?", "Religious Zionism",
     [("Hadash-Ta'al-Balad", "Arab parties; settlements are not their goal."), ("Ra'am", "An Arab party; not its goal."), ("Beyachad", "A centrist alliance; not its core issue.")],
     "Smotrich's settlement policy.")),
   ("Running on one list", "Smaller parties join another party's list so that both clear the 3.25% bar, as Moshe Feiglin of Zehut did on Smotrich's list in 2026.", "Safety in numbers.",
    ("Why would two small parties run on one list?", "So both clear the threshold",
     [("So their votes can skip the count", "Every list's votes are counted."), ("So the president must choose them", "The president picks whoever can build 61."), ("Because only ten lists may run", "There is no such limit in the sources.")],
     "Combined votes get over 3.25%.")),
   ("United Torah Judaism", "An alliance of Agudat Yisrael (Hasidic) and Degel HaTorah (Lithuanian-style) for Ashkenazi ultra-Orthodox Jews: government funding, and Torah study instead of army service.", "Two factions, one list.",
    ("Which two factions make up UTJ?", "Agudat Yisrael and Degel HaTorah",
     [("Agudat Yisrael and Shas's Sephardi faction", "Shas is a separate party for Sephardi and Mizrahi Jews."), ("Hadash and Ta'al", "Those are Arab parties."), ("Labor and Meretz", "Those merged into the Democrats.")],
     "Hasidic plus Lithuanian-style.")),
  ]),
  ("The opposition and Arab parties", "Long-standing opposition parties and the two Arab lists.", [
   ("Yisrael Beiteinu", "'Israel Is Our Home': center-right, led by Avigdor Liberman, for Russian-speaking and secular Israelis; against Haredi funding and draft exemptions, and against Netanyahu.", "Liberman.",
    ("A secular, Russian-speaking, right-leaning voter is angry about draft exemptions. Which party fits?", "Yisrael Beiteinu",
     [("Shas", "Shas wants the exemptions kept."), ("Otzma Yehudit", "Its focus is security; it sits with Netanyahu."), ("Hadash-Ta'al-Balad", "An Arab joint list, not center-right.")],
     "Center-right, secular, anti-exemption.")),
   ("Blue and White", "Benny Gantz's party: he joined Netanyahu's emergency government after October 7, then lost support after resigning from the war cabinet in 2024; it may not cross the threshold.", "Gantz.",
    ("Why might Blue and White win no seats at all?", "It may get under 3.25%",
     [("It decided not to run in 2026", "It is running."), ("It merged into Likud", "It did not merge."), ("Gantz is barred from the Knesset", "Nothing in the sources says so.")],
     "Polling so low it might miss the threshold.")),
   ("Hadash-Ta'al-Balad", "A joint list of three Arab Israeli parties: socialist Hadash, with Arab and Jewish members; Ta'al, for equal rights and two states; and nationalist Balad.", "Three in one.",
    ("Which party has both Arab and Jewish members?", "Hadash, in the joint list",
     [("Balad, in the joint list", "Balad is the hardline nationalist party."), ("Ta'al, in the joint list", "Ta'al focuses on Arab citizens' rights."), ("Ra'am, the United Arab List", "Ra'am is tied to the Islamic Movement.")],
     "Hadash is socialist, Arab and Jewish.")),
   ("Ra'am", "The United Arab List, tied to the Islamic Movement and led by Mansour Abbas, who has acknowledged Israel as a Jewish state and works with Jewish leaders for practical gains.", "Abbas.",
    ("What made Ra'am's 2021 move historic?", "An Arab party joined a governing coalition",
     [("It won the most seats in the Knesset", "It is a small party."), ("It formed the joint list with Hadash", "It runs separately from Hadash-Ta'al-Balad."), ("It joined Netanyahu's bloc for good in 2021", "It hasn't joined either camp.")],
     "The first Arab party in a coalition in decades.")),
  ]),
  ("New parties", "Parties launched in 2025–2026, some likely and some unlikely to win seats.", [
   ("Beyachad", "'Together': a 2026 centrist alliance of Naftali Bennett's new party and Yair Lapid's Yesh Atid, led by Bennett; it will work with anyone except Netanyahu and the Haredi parties.", "Bennett + Lapid.",
    ("Which partner could Beyachad accept?", "Yashar",
     [("Likud", "Netanyahu's party is ruled out."), ("Shas", "A Haredi party, ruled out."), ("United Torah Judaism", "A Haredi party, ruled out.")],
     "Yashar is neither Netanyahu's nor Haredi.")),
   ("Yashar", "'Upright': a 2025 party of former top general Gadi Eisenkot, who quit the government in 2024 over Netanyahu's handling of the Gaza war; for national service for all.", "Eisenkot.",
    ("Which pair of goals belongs to Yashar?", "Service for all; help for reservists",
     [("Draft exemptions; religious school funding", "Those are Shas and UTJ goals."), ("Settlement growth; weaker Supreme Court", "Those are right-wing goals."), ("Civil marriage; two-state solution", "Those are the Democrats' goals.")],
     "National service for everyone, and support for reservists and lower living costs.")),
   ("The Democrats", "A merger of Labor and Meretz led by former general Yair Golan: the Zionist left, for social welfare, democratic rights, separating religion and government, and two states.", "Golan.",
    ("A couple wants to marry in Israel without a rabbi. Which party campaigns for this?", "The Democrats",
     [("Shas", "A religious party; keeps religious authority."), ("Likud", "Not its platform."), ("United Torah Judaism", "A Haredi party; keeps religious authority.")],
     "Civil marriage is a Democrats goal.")),
   ("The Reservists", "Yoaz Hendel's 2025 party, grown from reservists angry that Haredi and Arab citizens don't share military service; it won't join a government with parties whose members don't serve.", "Hendel.",
    ("Why hasn't Hendel taken a hard stand against Netanyahu personally?", "To keep his options open",
     [("Because he is a Likud member", "He came from Blue and White."), ("Because he supports Haredi exemptions", "His party opposes them."), ("Because his party left the race", "It is running.")],
     "Staying 'between the blocs'.")),
   ("Haredi Public", "A new ultra-Orthodox party saying Shas and UTJ aren't solving the community's problems: arrests of yeshiva students, poverty, and teens dropping out of school.", "Inside pressure.",
    ("What does Haredi Public demand from Shas and UTJ?", "A seat for one of its members on their lists",
     [("That they both leave the Knesset", "It wants in, not out."), ("That Haredi men serve in the army like everyone", "It wants the arrests of yeshiva students stopped."), ("A merger with Yisrael Beiteinu", "Liberman opposes Haredi funding.")],
     "It pushes from inside the Haredi parties.")),
   ("Amcha Yisrael", "'Your people Israel': a right-wing party of retired general Ofer Winter and activist Yoseph Haddad, for Haredi enlistment, a judicial overhaul and tougher security, with no Palestinian state.", "Winter and Haddad.",
    ("Why do analysts warn Amcha Yisrael could help the center-left?", "It may split the right",
     [("It plans to join the Democrats", "It is a right-wing party."), ("It supports a Palestinian state", "It rules one out."), ("It will not run in 2026", "It is running.")],
     "Right-wing votes divided between more lists.")),
   ("Ballot letters", "Each list's Hebrew letter code printed on the voting slip. Long-established parties keep the same letters every election; new parties get new codes.", "Letters on the slip.",
    ("Why do long-established parties keep the same ballot letters?", "Voters recognize them at the polls",
     [("The law forbids new letters", "New parties get new codes."), ("The letters show each party's seats", "They are just identifiers."), ("Letters are given only after winning", "Codes are on the slip on Election Day.")],
     "Recognition on Election Day.")),
  ]),
 ]),
 ("Chanukah and Jewish Identity", "Your at-home reading on Chanukah links the Maccabees to a family in Nazi Germany and asks officials what the holiday teaches today. The big idea connects back to this unit: holidays keep a nation together even without one country.", [
  ("Then and now", "Two moments centuries apart, one shared choice.", [
   ("The Maccabees", "Over 2,000 years ago they rebelled against the Greeks so Jews could freely practice Judaism.", "Rebels for freedom of practice.",
    ("What does the reading say the Maccabees and the Posner family have in common?", "Standing up for Judaism against a powerful force",
     [("Both won a military war against a foreign empire", "The Posners lit a menorah; they fought no war."), ("Both hid their Judaism to stay safe", "Both did the opposite of hiding."), ("Both lived in Nazi Germany", "The Maccabees lived over 2,000 years earlier.")],
     "Both stood up to a force that wanted Judaism gone or abandoned.")),
   ("The Posner menorah", "In the years shortly before the Holocaust, a family in Germany displayed its menorah in a window facing a building with a large Nazi flag.", "Menorah facing the flag.",
    ("Why does the reading treat a menorah in a window as brave?", "It was openly Jewish facing Nazis",
     [("It was against the law to own one", "The sources don't say so."), ("It started a military uprising", "It was a display, not a revolt."), ("It was the first menorah ever lit", "Menorahs go back to the Maccabees.")],
     "Being openly Jewish in front of open hatred.")),
  ]),
  ("What the officials draw from it", "Four elected officials discuss the same holiday and draw different lessons; your answer compares two.", [
   ("Eichenstein's message", "Bravery: Assemblyman Simcha Eichenstein reflects on the Posners, honestly admits he isn't sure he would have been as brave, then explains how he fights hatred in his own way.", "Honest courage.",
    ("Eichenstein admits he isn't sure he'd have been as brave as the Posners. What lesson does he draw?", "Bravery, and fighting hatred in his own way",
     [("Light one more candle each night", "That is Berger's lesson."), ("Hide Jewish symbols in public until it is safe again", "The reading's title says the opposite."), ("Holidays are only about the past", "He ties the holiday to hatred today.")],
     "Courage, shown honestly.")),
   ("Berger's message", "Tradition: Assemblyman Sam Berger cites the Talmud's instruction to light one more candle each night, so Judaism means handing down the mesorah and adding a little more light every day.", "One more each night.",
    ("Berger links adding a candle each night to what duty?", "Passing on the mesorah",
     [("Fighting the Greeks again", "His lesson is about tradition, not war."), ("Keeping Judaism private and quiet", "Adding light is the opposite of hiding."), ("Copying the Posners' window exactly", "His focus is the mitzvah and the mesorah, not that story.")],
     "Tradition plus more light every day.")),
   ("Mesorah", "The tradition handed down from one generation to the next.", "Handed down.",
    ("A grandmother teaches her grandson the family's Chanukah blessings. What is she passing on?", "The mesorah",
     [("The Mishkan", "That was the desert sanctuary."), ("The covenant of the pieces", "That is Genesis 15."), ("Naaseh v'Nishmah", "That was the people's answer at Sinai.")],
     "Tradition passed down.")),
  ]),
  ("Being openly Jewish today", "Your answers on why 'don't hide' matters now, and how holidays keep a nation together.", [
   ("'Don't hide' message", "The article's title urges Jews not to hide who they are, which matters more as antisemitism rises in the United States and around the world.", "Stay visible.",
    ("Why is that message especially relevant today, according to your answer?", "Rising antisemitism",
     [("Antisemitism has disappeared in most countries", "The officials say it is increasing."), ("Chanukah is a new holiday", "It marks events over 2,000 years old."), ("Hiding is now required by law", "No source says so.")],
     "When Jews feel threatened, they often try to blend in; the article argues against it.")),
   ("The cost of being visible", "Wearing a kippah or a Star of David can make someone a target, and some worry about their social life at school, their jobs, or arguments about Israel.", "Real risks.",
    ("A student is deciding whether to wear a Star of David to school. Which challenge does your answer name?", "It could make the student a target",
     [("Schools in the US ban religious symbols", "No source says so."), ("It changes the student's nationality", "A symbol doesn't change nationality."), ("Only adults may wear one", "No such rule.")],
     "Visible Jews can be targeted; that's why choosing to be visible matters.")),
   ("Holidays and nationhood", "Rituals like lighting the menorah on the same nights turn history into lived experience and link Jews around the world, keeping a shared identity alive across many countries.", "Same nights, everywhere.",
    ("How does Chanukah connect to the nation vs. country idea?", "It keeps a nation united without one country",
     [("It proves a nation must have land", "Jews celebrate it in many countries."), ("It shows a country can't hold many nations", "That isn't what the holiday shows."), ("It replaced the covenant as what makes Jews a people", "It builds on Jewish history; it replaced nothing.")],
     "Shared practice holds a nation together across borders.")),
  ]),
 ]),
 ("From Class: The Middle East Today", "Your class notes also covered warning signs that a country has become unsafe, why Iran blames America and Israel, and what impeachment means.", [
  ("Current events from class", "Small points from class discussions; each could still be a multiple-choice question.", [
   ("Embassy warning signs", "When a country turns dangerous, US embassies watch for danger, evacuate Americans and tell people not to travel there.", "Get out, stay out.",
    ("The US evacuates Americans from a country and warns people not to travel there. What does this signal?", "The country has become unsafe",
     [("The US is about to take it over", "Evacuating isn't taking over."), ("Elections are coming there", "That isn't what the warning means."), ("The country joined a US alliance", "Allies don't get evacuation warnings.")],
     "These actions are real warning signs that a place is no longer safe.")),
   ("Iran vs. westernization", "Your notes: Iran holds fundamentalist Islamic views, like Afghanistan, while most of the Middle East is moving toward westernization and moderation.", "Against the trend.",
    ("Per your class notes, why does Iran blame America and Israel?", "They stand for democracy",
     [("They are both Muslim countries", "Neither is."), ("They both border Iran", "Neither does."), ("They support fundamentalism", "Your notes say the opposite.")],
     "America is the standard of democracy; Israel is the only democracy in the Middle East.")),
   ("Impeachment", "A formal accusation of wrongdoing; removing a leader from office needs much more evidence and is a big deal.", "Accused, not removed.",
    ("A leader is impeached but stays in office. How is that possible?", "Accused, but not removed",
     [("Impeachment always removes a leader", "Impeachment is only the accusation."), ("He resigned and was re-elected", "That isn't what happened."), ("The vote was a tie in the Knesset", "No such rule in your notes.")],
     "Impeachment is not the same as removal.")),
  ]),
 ]),
]

GUIDE = {
 "flows": [
  {"id": "N1", "deck": 1, "title": "Nation first, country last", "steps": ["Promise: Avraham will become a great nation; land promised", "Egypt: the family becomes 'the people of the Children of Israel'", "Exodus: freed together, a shared history", "Sinai: Torah, 'a kingdom of priests and a holy nation', no land", "Yehoshua: they enter Eretz Yisrael; later kings: now a country"]},
  {"id": "N2", "deck": 2, "title": "How 2026 played out", "steps": ["Before the vote: JTA poll of polls, Likud projected 27", "10 p.m.: exit polls, Netanyahu bloc 51 to 62 (average 54)", "Overnight count (79%): right bloc 53, Arab parties 18, left bloc 49", "No bloc reaches 61, double-envelope votes still out", "Coalition talks: who can build 61 despite the red lines?"]},
  {"id": "N3", "deck": 2, "title": "Testing a coalition", "steps": ["Add the seats: at least 61?", "Check red lines: has any partner ruled another out?", "Check policy clashes (draft, courts, inquiry into October 7)", "Find the key partner: who, if they leave, drops it below 61?", "Ask what that partner gains (ministries, influence) and risks (its voters)"]},
 ],
 "tables": [
  {"title": "Nation vs. country", "deck": 1, "rows": [["", "Nation", "Country (state)"], ["About", "Who the people are", "Who governs the land"], ["Made of", "Shared history, culture, language, unity", "Government, borders, sovereignty"], ["Can exist without the other?", "Yes (Israel at Sinai)", "Yes; one country can hold many nations"], ["Both together", "Nation-state", "Nation-state"]]},
  {"title": "The parties of 2026", "deck": 3, "rows": [["Party", "Leader", "Where", "Key issue"], ["Likud", "Netanyahu", "Right, coalition", "Security; limit the Supreme Court"], ["Otzma Yehudit", "Ben Gvir", "Far right, coalition", "No Palestinian state; tough policing"], ["Shas", "Deri", "Sephardi/Mizrahi religious, coalition", "Religious schools; exemptions"], ["Religious Zionism", "Smotrich", "Far right, coalition", "Settlements"], ["UTJ", "(two factions)", "Ashkenazi Haredi, coalition", "Torah study instead of service"], ["Yisrael Beiteinu", "Liberman", "Center-right, opposition", "Secular; against exemptions"], ["Blue and White", "Gantz", "Opposition", "May miss the threshold"], ["Hadash-Ta'al-Balad", "(joint list)", "Arab parties", "Equal rights; reunite Arab lists"], ["Ra'am", "Abbas", "Arab, neither camp", "Practical gains; joined 2021 coalition"], ["Beyachad", "Bennett (with Lapid)", "Center, opposition", "Shared service; not with Netanyahu"], ["Yashar", "Eisenkot", "Center, opposition", "National service for all"], ["Democrats", "Golan", "Left, opposition", "Two states; civil marriage"], ["Reservists", "Hendel", "Between the blocs", "No government with non-serving parties"], ["Haredi Public", "(new)", "Haredi", "Stop yeshiva arrests; poverty"], ["Amcha Yisrael", "Winter, Haddad", "Right", "Haredi enlistment; no Palestinian state"]]},
  {"title": "Two Chanukah lessons", "deck": 4, "rows": [["Official", "Lesson", "From"], ["Simcha Eichenstein", "Bravery (honest about his own doubt)", "The Posner menorah"], ["Sam Berger", "Tradition: hand down the mesorah, add light daily", "One more candle each night (Talmud)"]]},
 ],
 "cheat": [
  {"title": "One-line answers", "kind": "list", "items": ["Nation = who the people are; country = who governs the land.", "Nation-state = one nation with its own country.", "Israel was a nation at Sinai, a country only after entering the land.", "2026: Likud largest (27), Yashar second (21); no bloc reached 61.", "Largest party ≠ government: whoever builds 61 governs.", "61 on paper can still fail: red lines and policy clashes.", "Chanukah: stand up for Judaism; don't hide; holidays hold a nation together across countries."]},
  {"title": "Red lines (JTA)", "kind": "list", "items": ["Bennett: never with Netanyahu; no place for Ben-Gvir.", "Beyachad: anyone except Netanyahu and the Haredi parties.", "Eisenkot: not with Netanyahu; Arab or Haredi partners must meet his four conditions (so not Ra'am).", "Democrats: centrists yes, Netanyahu no.", "Reservists: no government with parties whose members don't serve."]},
 ],
}

TOPICDECK = {"Nation and country": 1, "Election": 2, "Parties": 3, "Chanukah": 4, "Current events": 5}

SETS = [("Practice Set: after Test 1", [
 ("Nation and country", "Which statement is best supported by your paper's three sources?", "A people can be a nation with no land",
  [("A nation and a country always mean the same thing", "VOA says that's only one everyday meaning."), ("A country can never contain more than one nation", "Your paper says a country can have many nations."), ("Land is the first thing that makes a nation", "Shared identity comes first; land can come last.")],
  "Nation = shared identity; country = government over land."),
 ("Nation and country", "Which piece of evidence BEST shows that Israel was a nation before it was a country?", "At Sinai, landless, they were 'a holy nation'",
  [("Pharaoh feared the Israelites were too numerous", "That shows a large people, not a nation with laws."), ("Yehoshua led them across the Jordan", "That's when they gained land, the country stage."), ("Avraham was promised he'd become a great nation", "A promise isn't evidence the nation existed yet.")],
  "Laws, mission and the name 'nation', all before any territory."),
 ("Nation and country", "A student argues: 'The Israelites only became a nation when they entered the land.' Which is the strongest counterevidence?", "Deuteronomy 27, still in the desert: 'This day you have become the people'",
  [("The Mishkan was carried through the wilderness", "True, but it doesn't directly name them a people or nation."), ("Joseph's bones were carried out of Egypt to be buried in the promised land", "That shows a promise kept, not nationhood."), ("Manna fell every day for forty years in the desert", "Survival in the desert doesn't show nationhood.")],
  "The Torah calls them a people before they cross the Jordan."),
 ("Nation and country", "Which group is best described as a nation-state?", "A people with a shared identity that governs its own country",
  [("Several peoples sharing one government with no common identity", "That's a country with many nations, not a nation-state."), ("A people living spread across several countries", "That's a nation with no country of its own."), ("An empire ruling distant territories", "Ruling others isn't one nation governing itself.")],
  "One nation + its own state."),
 ("Election", "At 9:50 p.m. on election day, 33% of polling stations were counted and exit polls had just come out. Which conclusion is best supported?", "It was a partial count plus a forecast",
  [("Likud had officially won the election by then", "A partial count isn't a final result."), ("No votes had been counted at all yet", "A third of stations were counted."), ("The final seat totals were already certain", "Most stations and double-envelope votes were still out.")],
  "Partial count + forecast; not final."),
 ("Election", "Both Likud (27 seats) and Yashar (21) wanted to govern. What actually decides which leader forms the government?", "Who can gather 61 seats of support",
  [("Which party won the most seats", "The largest party isn't automatically the government."), ("Which leader served in the military", "Service record doesn't decide it."), ("Which party JTA ranked highest in its polls", "Polls are estimates; seats and coalitions decide.")],
  "A government needs a 61-seat majority."),
 ("Election", "Your coalition reached 73 seats. Which is the BEST reason it might still fail?", "Its key partner ruled out sitting with Netanyahu",
  [("It's above 61 seats, so it's too large to govern", "Being above 61 is the goal, not a problem."), ("It contains more than five parties", "Nothing caps the number of partners."), ("Shas and UTJ have too few seats", "Their 13 seats help reach 61.")],
  "Yashar's red line, plus draft and court disputes."),
 ("Election", "Without Yashar's 21 seats, the Netanyahu bloc has 52. What does this show about small differences in seats?", "A few seats can decide if a government forms",
  [("Small parties never matter in Israel", "The opposite: the seats they hold can decide it."), ("The largest party can govern alone at 52", "52 is short of 61."), ("Seats can be moved between parties after counting", "Seats come only from votes.")],
  "61 is a hard line; every seat counts."),
 ("Parties", "Which pair of parties would MOST likely clash over Haredi military service?", "Yisrael Beiteinu and United Torah Judaism",
  [("Shas and United Torah Judaism", "Both want Haredi exemptions kept."), ("Likud and Otzma Yehudit, both in Netanyahu's bloc", "Both are in Netanyahu's bloc; draft isn't their split."), ("Hadash-Ta'al-Balad and Ra'am", "Both are Arab parties; the Haredi draft isn't their core issue.")],
  "Liberman opposes exemptions; UTJ defends Torah study instead of service."),
 ("Parties", "Which party's history BEST shows that joining a rival's government can be risky?", "Blue and White",
  [("Likud", "Likud has led the government since 2022."), ("Ra'am", "Its 2021 move made history; the sources don't say it collapsed."), ("United Torah Judaism", "It has stayed a loyal coalition partner.")],
  "Gantz joined, then resigned, and his support collapsed."),
 ("Parties", "Amcha Yisrael is right-wing and rules out a Palestinian state. Why might its success still help the center-left?", "It could split the right-wing vote",
  [("It promised to join the Democrats after the vote", "No source says so; it's right-wing."), ("It supports civil marriage", "That's a Democrats goal."), ("It will refuse to take its seats", "Nothing in the sources says so.")],
  "Analysts warn right-wing votes may be divided."),
 ("Chanukah", "The reading connects the Maccabees and the Posner family. Which is the strongest link?", "Both resisted pressure to give up or hide Judaism",
  [("Both fought armed battles against an occupying army", "Only the Maccabees fought; the Posners lit a menorah."), ("Both lived under Greek rule", "The Posners lived in Germany before the Holocaust."), ("Both built new synagogues", "Neither story is about building.")],
  "Same choice, 2,000 years apart."),
 ("Chanukah", "How does lighting Chanukah candles on the same nights worldwide support the idea of a nation without one country?", "Shared practice ties Jews across borders",
  [("It shows every Jew lives in the same country", "Jews live in many countries."), ("It proves a nation needs its own government", "The point is the reverse."), ("It shows holidays replaced the covenant", "Holidays build on history; they don't replace the covenant.")],
  "Same ritual, same nights, many countries: one nation."),
 ("Chanukah", "Which official's message is MOST about passing tradition to the next generation?", "Sam Berger",
  [("Simcha Eichenstein", "His message is bravery and fighting hatred."), ("The Posner family", "They're the story, not one of the officials."), ("Judah the Maccabee", "Not one of the officials in the reading.")],
  "Berger: add light each night and hand down the mesorah."),
])]

SAQ = [
 ("JS8", "Nation and country", "Answer each part in 2 to 4 sentences.", [
  ("A", "Explain the difference between a nation and a country.", "A nation is a group of people who share an identity: a common history, culture and language. A country is a political unit with its own government, borders and independence. So a nation is about who the people are, and a country is about who governs a piece of land.",
   "You say a nation is shared identity (history, culture, language) and a country is government over land (borders, sovereignty).", [["identity", "history", "culture", "language"], ["government", "govern", "borders", "sovereign", "independence"]], ["Nation: shared identity", "Country: government or borders"]),
  ("B", "Using one event from the Torah, explain why the Jewish people could be called a nation before they had a country.", "At Sinai, the Israelites received the Torah and were called 'a kingdom of priests and a holy nation,' while they were still in the desert with no land. They had shared laws, a mission and a leader, so they were already a nation. They only became a country after entering the land under Yehoshua.",
   "You use Sinai (or Deuteronomy 27, or the Exodus) and show they had laws or identity but no land yet.", [["sinai", "deuteronomy", "exodus"], ["no land", "without land", "desert", "wilderness", "before entering"]], ["Names a pre-land event", "Shows they had no land yet"]),
 ]),
 ("JS9", "Election", "Answer each part in 2 to 4 sentences.", [
  ("A", "Explain why the party with the most seats in the 2026 election did not automatically form the government.", "Likud won the most seats, 27, but a government needs the support of 61 of the 120 Knesset members. No party has ever won 61 alone, so Likud needed coalition partners. The leader who can build a 61-seat coalition governs, not simply the largest party.",
   "You explain that a government needs 61 seats and the largest party had far fewer, so it needed a coalition.", [["61", "majority"], ["coalition", "partners"]], ["Names the 61-seat majority", "Explains the need for a coalition"]),
  ("B", "Explain why a coalition that adds up to 61 or more seats might still be impossible to form. Use one specific example from 2026.", "A coalition can work on paper but fail in practice because leaders rule each other out. For example, a coalition of Likud and Yashar reaches 73 seats, but Eisenkot said Yashar won't sit with Netanyahu. Without Yashar's 21 seats the rest has only 52, so the coalition fails.",
   "You name a red line (Eisenkot and Netanyahu, Bennett and Netanyahu, or Eisenkot and Ra'am) and explain why it blocks the coalition.", [["rule", "red line", "won't sit", "will not sit", "refuse"], ["eisenkot", "bennett", "yashar", "beyachad"]], ["Explains ruled-out partners", "Gives a 2026 example"]),
  ("C", "Evaluate the claim: 'Polls on election day showed who won the election.' Use evidence from the tracker.", "The claim is not supported. At 3 p.m., JTA's numbers were a poll of polls with no votes counted, and the evening exit polls disagreed, giving Netanyahu's bloc anywhere from 51 to 62 seats. Only the counted votes are results, and even then double-envelope votes could still move a seat.",
   "You reject the claim and contrast polls or exit polls (estimates that disagreed) with counted votes.", [["estimate", "projection", "disagree", "51 to 62", "no votes"], ["count", "counted"]], ["Shows polls are estimates", "Contrasts them with counted votes"]),
 ]),
 ("JS10", "Parties", "Answer each part in 2 to 4 sentences.", [
  ("A", "Identify two parties that disagree about military service for Haredi (ultra-Orthodox) men and explain their positions.", "Yisrael Beiteinu, led by Liberman, opposes letting the ultra-Orthodox avoid military service and opposes funding for them. United Torah Judaism wants Haredi men to be able to study Torah in religious schools instead of serving. So one party wants everyone to serve, and the other wants an exemption for Torah study.",
   "You name a party for universal service (Yisrael Beiteinu, Yashar, Beyachad, the Reservists, Amcha Yisrael, the Democrats) and one for exemptions (Shas or UTJ), with each position.", [["yisrael beiteinu", "yashar", "beyachad", "reservists", "amcha", "democrats"], ["shas", "united torah", "utj"]], ["Names a pro-service party", "Names a pro-exemption party"]),
  ("B", "Explain how Israel's many parties reflect the diversity of its voters.", "Israel has parties for very different groups: Shas for Sephardi and Mizrahi religious Jews, UTJ for Ashkenazi Haredim, Yisrael Beiteinu for Russian-speaking and secular voters, and Ra'am and Hadash-Ta'al-Balad for Arab citizens. Because seats are shared out by vote, each group's views on religion, security and the economy can get their own party in the Knesset.",
   "You name at least two parties tied to different groups (religious, ethnic, language, Arab) and link this to the proportional system.", [["shas", "utj", "united torah", "yisrael beiteinu", "ra'am", "hadash"], ["vote", "proportional", "threshold", "seats"]], ["Names parties for different groups", "Links it to how seats are given"]),
 ]),
 ("JS11", "Chanukah", "Answer each part in 2 to 4 sentences.", [
  ("A", "Explain what the Maccabees and the Posner family have in common, even though they lived centuries apart.", "The Maccabees rebelled against the Greek rulers over 2,000 years ago so Jews could freely practice Judaism. Shortly before the Holocaust, the Posner family placed their menorah in a window facing a Nazi flag. Both stood up for their Judaism against a powerful force that wanted Jews to disappear or give up their religion.",
   "You describe both stories and name the common thread: standing up for Judaism against a powerful force.", [["greek", "greeks"], ["nazi", "posner"], ["stand", "stood", "refuse", "brave", "resist"]], ["Maccabees vs. the Greeks", "The Posner menorah", "The shared choice"]),
  ("B", "Explain how celebrating Jewish holidays helps preserve a sense of nationhood, even though Jews live in many different countries.", "Holidays turn history into a lived experience: families say the same blessings and light the menorah as Jews have for centuries. Since Jews around the world light on the same nights, the holiday connects them to their past and to each other. That keeps a shared identity, the core of a nation, alive without one country.",
   "You show a holiday links Jews to the past and to each other worldwide, and connect that to nationhood without one country.", [["history", "past", "centuries", "generation"], ["world", "countries", "each other", "same nights"]], ["Links to shared history", "Links Jews across countries"]),
 ]),
 ("JS12", "Nation and country", "Answer each part in 2 to 4 sentences.", [
  ("A", "Your paper says a country can have many nations. Using the 2026 election, give evidence that Israel is a country with more than one national or ethnic group.", "Israel's election included Arab parties such as Ra'am and Hadash-Ta'al-Balad, which represent Arab Israeli citizens, alongside many Jewish parties. Arab parties held about 18 seats in the count. So Israel is one country whose citizens include more than one nation.",
   "You use the Arab parties (Ra'am or Hadash-Ta'al-Balad) as evidence that Israel's citizens include more than one people.", [["ra'am", "hadash", "arab"], ["citizen", "voters", "seats"]], ["Names the Arab parties", "Ties them to citizens or seats"]),
 ]),
]

WATCH = """# Watch out

Notes where your sources disagree, are easy to misread, or need checking. Each starts with the deck it belongs to.

- (deck 1) "Nation" has two everyday meanings (VOA). On the test it almost always means a people with a shared identity, not just a country.
- (deck 1) Your Lesson 2.3 notes (Test 1) defined a nation as a people with land, laws and government. Your Nation & Country paper says a nation is shared identity and can exist without land. If a question asks when Israel became a nation, read which definition it uses.
- (deck 2) The 2026 numbers are from your own tracker check-ins, the last at 79% of polling stations counted. Final results and the government that formed are not in your files (VERIFY with class notes).
- (deck 2) Don't confuse the poll of polls (before voting), exit polls (10 p.m.) and the count (overnight). Only the count is a result.
- (deck 3) Two Gantz stories: the party guide says his support collapsed after he resigned from the war cabinet in 2024; your election answer links his losses to joining Likud-led governments. The cards use the guide's version.
- (deck 3) Bennett leads Beyachad; Lapid's Yesh Atid is part of it. Eisenkot leads Yashar. Golan leads the Democrats.
- (deck 4) The Chanukah article itself is not in your Drive; these cards come from your written answers about it, which name only two of the four officials (VERIFY the other two from the article).
"""


# Decks 6-11: Sinai to the Shoftim (sinai.py), part of this same section.
import re as _re
import review as _review
import sinai as _S
_OFF = len(DECKS)
DECKS += _S.DECKS
GUIDE["flows"] += [dict(f, deck=f["deck"] + _OFF) for f in _S.GUIDE["flows"]]
GUIDE["tables"] += [dict(t, deck=t["deck"] + _OFF) for t in _S.GUIDE["tables"]]
TOPICDECK.update({k: v + _OFF for k, v in _S.TOPICDECK.items()})
SETS += _S.SETS
SAQ += _S.SAQ
WATCH = WATCH.rstrip("\n") + "\n" + _re.sub(r"\(deck (\d+)\)", lambda m: f"(deck {int(m.group(1)) + _OFF})",
                                           _S.WATCH.split("\n\n", 2)[2])
_cheat = [dict(c) for c in _review.CHEAT[DIR]]
for c in _S.GUIDE["cheat"]:
    same = next((x for x in _cheat if x["title"] == c["title"] and x["kind"] == c["kind"]), None)
    if same and c["kind"] == "list": same["items"] = same["items"] + c["items"]
    else: _cheat.append(c)
_review.CHEAT[DIR] = _cheat
