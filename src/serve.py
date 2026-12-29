# -*- coding: utf-8 -*-
"""Words and links for /serve/. Adapted from originalsinisalie.com/serve.
Edit the words here and rebuild."""

SERVE_LEDE = "When you feel lost, it can help to be useful to somebody. You don’t have to be doing well first, and you don’t have to fix the world. Just bring what you’ve got today."

# (how much you have, color, things you could do)
SERVE_SIZES = [
  ("Ten minutes", "rose", [
    "Text someone who’s having a hard week. “No need to answer, just thinking of you” is plenty.",
    "Bring in a neighbor’s trash cans.",
    "Tell someone exactly what they did that helped you.",
  ]),
  ("An hour", "teal", [
    "Give blood. It goes to someone you’ll never meet.",
    "Cook double and take half next door.",
    "Call the closest food pantry, shelter, or nursing home and ask what they need this week.",
  ]),
  ("A morning", "gold", [
    "Sort food at a food bank.",
    "Serve breakfast at a community kitchen.",
    "Pick up a hammer with Habitat. You don’t need experience.",
  ]),
]

SERVE_FIND = [
  ("Feeding America", "https://www.feedingamerica.org/find-your-local-foodbank", "Enter a ZIP code and find the nearest food bank in its network."),
  ("Meals on Wheels America", "https://www.mealsonwheelsamerica.org/volunteer/", "Find a local program that needs drivers and visitors."),
  ("Habitat for Humanity", "https://habitat.org/volunteer/near-you/find-your-local-habitat", "Find the local Habitat or ReStore in the United States or Canada."),
  ("Idealist", "https://www.idealist.org/en/volunteer", "Volunteer listings of every kind, near home or online. Good if leaving the house is a lot right now."),
]

SERVE_AUSTIN = [
  ("Open Door Ministry", "https://uumc.org/open-door", "Brunch for unhoused neighbors every Saturday morning at University United Methodist Church. Volunteers come from about 7 to 10, no training needed."),
  ("Central Texas Food Bank", "https://www.centraltexasfoodbank.org/get-involved/volunteer", "Sort food in the warehouse, cook in the kitchen, or help at a mobile pantry. Ages 8 and up in the warehouse, with an adult."),
  ("Community First! Village", "https://mlf.org/volunteer/", "A 51-acre neighborhood where more than 400 people who used to live on the streets now have a home. Take a tour first."),
  ("Mobile Loaves & Fishes trucks", "https://mlf.org/truck-ministry/", "Food trucks that go out every night of the year. Make sandwiches, ride along, or bake cookies."),
  ("Caritas of Austin", "https://caritasofaustin.org/get-involved/volunteer/", "Cook and serve weekday lunch in the community kitchen. Ages 13 and up."),
  ("Meals on Wheels Central Texas", "https://www.mowctx.org/become-volunteer", "Bring a meal and a little company to an older neighbor. Routes take an hour or less."),
  ("Inside Books Project", "https://insidebooksproject.org/volunteer", "Read letters from people in Texas prisons, pick out books for them, and write back."),
  ("Austin Habitat for Humanity", "https://austinhabitat.org/get-involved/volunteer/", "Help build a home, or work a shift at the ReStore. Ages 16 and up."),
  ("We Are Blood", "https://weareblood.org/ways-to-help/", "Central Texas’s community blood bank since 1951."),
]

SERVE_TIPS = [
  ("Start small and repeat.", "One shift a month that you keep beats a big weekend you never do again."),
  ("Ask what they need.", "The people running the place know. Sometimes it’s socks, or someone to mop."),
  ("Learn a name.", "Then remember it next time."),
  ("Ask about preaching.", "Some of these groups are churches or began in one. If that’s tender for you, it’s fair to ask whether a shift includes prayer or a sermon."),
  ("Bring a friend, or the kids.", "It’s easier to walk in the door with somebody."),
]

SERVE_SOURCES = [
  '<a href="https://news.osu.edu/feeling-depressed-performing-acts-of-kindness-may-help/">Ohio State News</a> on David Cregg and Jennifer Cheavens, The Journal of Positive Psychology (2023).',
  '<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10159229/">Nichol, Wilson, Rodrigues and Haighton</a>, a review of 28 reviews on volunteering, Voluntas (2023).',
  'Matthew 25:35, World English Bible. Bhagavad Gita 3.19, <a href="https://www.gutenberg.org/ebooks/2388">Edwin Arnold’s translation</a>. Both public domain.',
  'Volunteer details come from each group’s own website, checked December 2026. Shifts and age rules change, so look there before heading over.',
]


def table_scene():
    """A long table at sunrise. Everyone is eating, and the middle seat is open."""
    people = [  # x, skin, hair, shirt, hair style
        (70, "#8A5A3C", "#2B1B2E", "#FFC93F", 1), (190, "#F2C9A5", "#B5532F", "#2F8F8A", 2),
        (310, "#5E3A28", "#1E1424", "#E8527F", 3), (430, "#D9A27A", "#3B2338", "#5B6FD8", 1),
        (690, "#F5D3B8", "#E9E3EC", "#3E9B6C", 2), (810, "#A66E48", "#24172B", "#F2803A", 3),
        (930, "#E8B890", "#6B3A24", "#8A5BD0", 1), (1050, "#6E4430", "#CFC8D6", "#D9446A", 2)]
    s = ['<svg class="table-scene" viewBox="0 0 1120 400" preserveAspectRatio="xMidYMax slice" role="img" '
         'aria-label="Eight people sharing breakfast at a long table at sunrise. The seat in the middle is open, with a warm bowl waiting.">'
         '<defs><linearGradient id="ts" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7DBBF5"/><stop offset=".45" stop-color="#FFC9C4"/>'
         '<stop offset=".8" stop-color="#FFE39A"/></linearGradient></defs><rect width="1120" height="400" fill="url(#ts)"/>']
    s += ['<circle cx="560" cy="170" r="%d" fill="#FFF6CF" fill-opacity="%s"/>' % (r, o) for r, o in ((150, ".22"), (108, ".34"), (70, "1"))]
    s.append('<path d="M0 220C200 150 380 190 560 205S900 140 1120 200V400H0Z" fill="#F59AA0"/>'
             '<path d="M0 262C180 215 380 235 560 250S920 205 1120 250V400H0Z" fill="#A9559B"/>')
    for x, skin, hair, shirt, h in people:
        s.append('<path d="M%d 330v-52a46 46 0 0 1 92 0v52Z" fill="%s"/>' % (x - 46, shirt))
        s.append('<rect x="%d" y="214" width="20" height="26" rx="9" fill="%s"/>' % (x - 10, skin))
        if h == 2:
            s.append('<path d="M%d 232v-40a34 34 0 0 1 68 0v40Z" fill="%s"/>' % (x - 34, hair))
        s.append('<circle cx="%d" cy="194" r="27" fill="%s"/>' % (x, skin))
        if h == 3:
            s.append('<circle cx="%d" cy="156" r="14" fill="%s"/>' % (x, hair))
        s.append('<path d="M%d 192a28 28 0 0 1 56 0c-14-2-24-8-30-16-6 8-14 14-26 16Z" fill="%s"/>' % (x - 28, hair))
        s.append('<path d="M%d 203q8 8 16 0" fill="none" stroke="#2A1B52" stroke-width="2.6" stroke-linecap="round"/>' % (x - 8))
        s.append('<circle cx="%d" cy="195" r="2.6" fill="#2A1B52"/><circle cx="%d" cy="195" r="2.6" fill="#2A1B52"/>' % (x - 9, x + 9))
    # the open chair
    s.append('<path d="M518 330V236q0-14 14-14h56q14 0 14 14v94" fill="none" stroke="#FFC93F" stroke-width="10"/>'
             '<path d="M518 258h84M518 288h84" stroke="#FFC93F" stroke-width="8"/>')
    s.append('<rect y="322" width="1120" height="78" fill="#FFF9E8"/><rect y="322" width="1120" height="9" fill="#F2DDB4"/>')
    s += ['<rect x="%d" y="331" width="26" height="69" fill="#F7857A" fill-opacity=".32"/>' % x for x in range(20, 1120, 60)]
    colors = ["#2459BF", "#C03A2B", "#157052", "#6A3FC4"]
    for n, x in enumerate([p[0] for p in people] + [560]):
        s.append('<path d="M%d 302h52q-2 24-26 24t-26-24Z" fill="%s"/><ellipse cx="%d" cy="302" rx="26" ry="5" fill="#FFB26B"/>' % (x - 26, colors[n % 4], x))
        s += ['<path class="steam" style="animation-delay:-%.1fs" d="M%d 292q-6-8 0-15t0-15" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".85"/>' % (n * .7 + k, x + d) for k, d in ((0, -7), (1.3, 7))]
    s += ['<path d="M%d 324q0-22 32-22t32 22Z" fill="#C9752F"/><path d="M%d 306l5 10m13-13l5 11m11-8l4 9" stroke="#FFE0A6" stroke-width="3" stroke-linecap="round"/>' % (x - 32, x - 18) for x in (250, 870)]
    return "".join(s) + "</svg>"
