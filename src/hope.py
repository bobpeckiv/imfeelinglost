# -*- coding: utf-8 -*-
"""The hopeful parts of the site: good things, good news with sources, hopeful quotes,
and the closing note on each idea page. Edit the words here and rebuild."""

# Small true things. The hero button, the home page tiles, the meadow and /hope/ all use these.
GOOD_THINGS = [
  "Somewhere a parent is running beside a bike, about to let go.",
  "Somebody still has the voicemail you left them.",
  "Bread is rising in a kitchen near you.",
  "A song you will love for the rest of your life may not be written yet.",
  "A stranger is holding a door a little too long, and somebody is doing the grateful little jog.",
  "Dogs lose their minds with joy when someone comes back from taking out the trash.",
  "Someone is learning to read today. A whole sentence is about to open up.",
  "There are people you haven’t met yet who are going to be so glad you stayed.",
  "The light hitting your wall took about eight minutes to get here from the sun.",
  "Somebody is driving home for the first time in years.",
  "Grandmothers are cutting fruit for people who said they weren’t hungry.",
  "Kids still wave at trains. Engineers still wave back.",
  "You have already gotten through days you were sure you couldn’t.",
  "A nurse on the night shift is being gentle with someone who will never know their name.",
  "Seeds sit in the dark for a long time, and it still counts as growing.",
  "Two old friends just picked up right where they left off.",
  "Someone planted the tree you like standing under. They probably never sat in its shade.",
  "Tonight somebody will say “text me when you get home,” and mean it.",
  "Birds start singing before the sun is up. Every single morning.",
  "Somebody is one day sober today.",
  "A kid somewhere just laughed so hard that no sound came out.",
  "You can start again at 3:40 on a Tuesday. It doesn’t have to be Monday.",
  "Someone is thinking of you and wondering if it would be weird to text.",
  "Soup exists.",
]

# (big figure, what happened, source label, source url)
GOOD_NEWS = [
  ("9 in 10", "When fights break out in public, someone nearly always steps in to help. Researchers watched security footage of 219 real conflicts in three countries. In nine out of ten, at least one bystander did something, and usually several did.",
   "Philpot and colleagues, American Psychologist (2020)", "https://ore.exeter.ac.uk/repository/handle/10871/37604"),
  ("17,000 wallets", "Researchers handed in “lost” wallets across 40 countries to see who would try to return them. In nearly every country, people were more likely to return the ones with more money inside. Almost nobody predicted that, including economists.",
   "Cohn and colleagues, Science (2019)", "https://pubmed.ncbi.nlm.nih.gov/31221770"),
  ("3.5 million to 10", "Guinea worm disease hurt about 3.5 million people in 1986. In 2025 there were ten reported human cases on Earth. It took decades of neighbors teaching neighbors to filter water.",
   "CIDRAP, University of Minnesota (2026)", "https://www.cidrap.umn.edu/dracunculiasis/guinea-worm-nears-worldwide-elimination-only-10-cases-2025"),
  ("450 to 25,000", "Whaling left about 450 humpbacks in the western South Atlantic. People stopped, and the whales came back. There are now around 25,000.",
   "University of Washington (2019)", "https://www.washington.edu/news/2019/10/21/humpback-whale-population-on-the-rise-after-near-miss-with-extinction/"),
  ("1 in 11 to 1 in 27", "In 1990, one child in 11 died before turning five. By 2024 it was one in 27. That is still far too many, and it is also millions of birthday parties that got to happen.",
   "UNICEF Data", "https://data.unicef.org/topic/child-survival/under-five-mortality/"),
  ("Healing overhead", "The ozone layer has been recovering since around 2000, because countries agreed to stop using the chemicals that were wrecking it. Full recovery is expected within several decades.",
   "World Meteorological Organization", "https://wmo.int/media/press-release/wmo-bulletin-shows-successes-and-challenges-ozone-layer-recovery"),
  ("They liked you", "After talking with someone new, people tend to underestimate how much the other person liked them and enjoyed their company. Researchers call it the liking gap.",
   "Boothby and colleagues, Psychological Science (2018)", "https://www.eurekalert.org/news-releases/906899"),
  ("Send the text", "People consistently underestimate how much others appreciate hearing from them. The more unexpected the hello, the more it tends to mean.",
   "Liu, Rim, Min and Min, Journal of Personality and Social Psychology", "https://pubmed.ncbi.nlm.nih.gov/35816566/"),
]

# Checked against the cited public-domain texts (Project Gutenberg). Only opening capitals
# and closing punctuation are adjusted where a passage starts or stops mid-sentence.
HOPE_QUOTES = [
  ("There is more day to dawn. The sun is but a morning star.", "Henry David Thoreau", "Walden, Conclusion"),
  ("I am larger, better than I thought, / I did not know I held so much goodness.", "Walt Whitman", "Leaves of Grass, Song of the Open Road"),
  ("Hope is the thing with feathers / That perches in the soul, / And sings the tune without the words, / And never stops at all.", "Emily Dickinson", "Poems, “Hope”"),
  ("Isn’t it nice to think that tomorrow is a new day with no mistakes in it yet?", "L. M. Montgomery", "Anne of Green Gables"),
  ("Weeping may endure for a night, but joy cometh in the morning.", "Psalm 30:5", "King James Version"),
  ("Every child comes with the message that God is not yet discouraged of man.", "Rabindranath Tagore", "Stray Birds, 77"),
  ("To me every hour of the light and dark is a miracle, / Every cubic inch of space is a miracle.", "Walt Whitman", "Leaves of Grass, Miracles"),
  ("The growing good of the world is partly dependent on unhistoric acts.", "George Eliot", "Middlemarch, Finale"),
  ("There lives the dearest freshness deep down things.", "Gerard Manley Hopkins", "God’s Grandeur"),
  ("If Winter comes, can Spring be far behind?", "Percy Bysshe Shelley", "Ode to the West Wind"),
  ("Where you tend a rose, my lad, / A thistle cannot grow.", "Frances Hodgson Burnett", "The Secret Garden"),
  ("His compassions fail not. They are new every morning.", "Lamentations 3:22–23", "King James Version"),
]

# Openings of passages in QUOTES that also rotate on the home page.
HOME_KEEPERS = ("The journey of a thousand li", "Let nothing disturb thee", "Be still, and know", "All shall be well",
                "If you give birth to", "It is not for thee")

# idea slug -> the last word on that page
HOPE_NOTES = {
"feeling-lost": "You came looking, and that counts for a lot. The part of you that feels lost is the same part that knows there’s somewhere worth going.",
"discipline": "You don’t need to become a harder person. Move one thing within reach and one thing out of it, and tomorrow is already a little easier than today.",
"habits": "The same quiet machinery that built the old habit will build the new one. It doesn’t hold a grudge. It just starts learning from whatever you do next.",
"urges": "Every urge you’ve ever had has ended. This one will too, and you’ll still be here on the other side of it, a bit more sure of yourself.",
"if-then": "You can be kind to tomorrow’s you in one sentence, tonight. That’s all a plan is: a note from someone who’s rooting for you.",
"values": "You can live by what you love before anything is fixed. One friendly text, one honest answer, and you’re already facing the right way.",
"stoic-control": "Most of what you’re carrying was never yours to hold up. Set it down for a minute. What’s left is smaller, and it’s yours, and you can do it.",
"self-compassion": "Think of how you’d talk to a friend who told you what you’ve been telling yourself. You already know how to be kind. You’re allowed to be on the receiving end.",
"procrastination": "The thing you’ve been avoiding is usually smaller than the dread of it. Open the document. Put on one shoe. You might be surprised who shows up.",
"attention": "The world is still out there past the screen, and it’s been waiting patiently. There’s a sky tonight. It’s free, and it’s different every night.",
"body-foundation": "Your heart has been beating for you this whole time, through all of it, without once being asked. Get it some sleep and a short walk. It’s on your side.",
"connection": "There’s a good chance somebody has been meaning to text you too. Go first. People are gladder to hear from us than we expect.",
"journaling": "Someday you’ll read back over a hard page and realize you’re the person who made it through. Leave that person a few lines.",
"doomscrolling": "The feed shows you the worst thing that happened anywhere. It leaves out nearly everyone who made dinner, kept a promise, or sat up with a sick kid. They’re still the majority.",
"low-mood-momentum": "Low mood tells you it has always been this way and always will be. It’s wrong about that. One small thing today is enough, and if today’s small thing is asking for help, that’s a big one.",
"porn-and-compulsive-use": "You’re not the worst thing you’ve done on a lonely night. Plenty of people have walked out of this, and they mostly did it with slips, with help, and one evening at a time.",
"retention-and-discipline": "Whatever you decide here, let it come from love for your life and not from being at war with yourself. That kind of strength lasts.",
"ikigai": "You already have some. The first coffee, the dog, the person who laughs at your jokes. A life can be built out of reasons that size.",
}
