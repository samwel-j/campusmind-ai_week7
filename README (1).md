1. Samwel Juma – Sct-253-034/2022 - Team lead and developer (solo team)

# CampusMind (campusmind-team-yourteamname) - Week 7

I am the only member of this team, so all the work in this repository is mine.

## Who did what
- Samwel Juma: everything: repository setup, merged search/ and knowledge/, frames.py, errands.py, rules.py and this README.

## What I kept in the merge
- search/: my own Weeks 1 to 4 search code. Since I am the only member, there was no other version to compare, so I kept my own working code and checked that its main file still runs from the repository without errors.
- knowledge/: my own Week 5 knowledge base. I checked it for duplicate and contradicting facts. The Main Gate to Science Lab distance was listed as both 1 km and 2 km, so I removed the 1 km fact and kept the 2 km one, because the 2 km facts for the other far locations fit with it.

## Decision log
1. Samwel: used get_slot to read opens and closes in errands.py, because typing the hours by hand could drift out of date with the frames.
2. Samwel: made Entrance open from 0 to 24, because the Main Gate is open all day (this also came from the brief).
3. Samwel: made AdminBlock close at 16, overriding the default of 17, as my own example of a child replacing a parent value.
4. Samwel: added a requires slot to Library, ScienceLab and MainGate, taken from my knowledge base, because it tells a student what to bring.
5. Samwel: stored the first four rules in rules.py as a list of dictionaries with if and then, because the rule engine in Week 8 can loop over them.

## Errands notes
Propagate changes nothing here because every value in every domain already has at least one different value in each other domain to go with it. Each errand has at least two possible hours, so no hour is forced out. Solve then picks an hour for one errand, copies the domains first so a wrong guess can be undone without damaging the others, propagates, and repeats.

Exam puzzle, domains after each pass:
- Start: Math [1], Physics [1, 2], Chem [1, 2, 3]
- Pass 1: Math [1], Physics [2], Chem [3]
- Pass 2: no change, so it stops. Answer: Math 1, Physics 2, Chem 3.

## Frame, constraint or rule?
A frame, a constraint and a rule each store knowledge differently. A frame stores facts about a thing and lets it inherit defaults from its parent. A constraint stores a condition that values must satisfy together. A rule stores "if these are true, then this follows". Opening hours suit frames best: the Library has no hours of its own, so it inherits 8 to 17 from Location, and a place like the Cafeteria can override them. With a frame I write each hour once and every child shares it, while a rule would need a separate line for each place.
