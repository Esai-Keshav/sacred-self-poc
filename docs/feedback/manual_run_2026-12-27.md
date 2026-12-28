# Love & Joy on Terra: three prompt changes, 27 December 2026

Model `openai:gpt-6.1-terra`, effort high. 24 cards. Each round changed v51 on its own; changes were not stacked. Prompt files are in `test/`.

## Blind scores out of 50, v51 to changed prompt

| Round | Child | Phone | Retired | Average change |
| --- | --- | --- | --- | --- |
| round1 | 30 to 27.5 (client 36) | 27 to 27 | 29.5 to 29 | -1.0 |
| round2 | 31 to 31.5 (client 35) | 26 to 26.5 | 26.5 to 29 | +1.2 |
| round3 | 29 to 30.5 (client 34) | 23.5 to 28.5 | 29 to 30.5 | +2.7 |

Each score is the average of two cards from one Sonnet grader per question and round. Graders called gaps of 1 to 3 points weak. These are our grades, not the client's.

All 24 cards were graded "balanced". The client's own child card was also graded "balanced" all three times, although it ranked first each time. That yes/no test was therefore too strict to separate good cards from weak ones.

Result: no change met the keep rule, so `prompt/love_joy.md` is back to v51. The final check on held-out questions was not run, because the stop rule applied.

## baseline (`test/love_joy_v51.md`)

The prompt as it was.

### child ($0.0135)

- **belief:** Love means giving my child attention whenever he asks.
- **beauty:** Your child keeps seeking your company; his wish to be close to you is something you can cherish.
- **wisdom:** Love includes oneself and others equally. Joy can arise in meaningful relationships.
- **truth:** You can love your child deeply and still have time for yourself.
- **joy:** Sharing a few unhurried minutes of connection with your child.
- **hook:** Your child keeps seeking your company, and that wish to be close is precious; it can also feel overwhelming when requests keep coming throughout the day.
- **expanded:** You can love your child deeply and still need time to yourself. He may find it hard to move from being with you to another activity, even when he hears your gentle words. A predictable rhythm of connection and short breaks may help you both enjoy your time together.
- **practise:** After a few minutes together, say, “I love being with you. I’ll do my task now, and we’ll play again after lunch.” Offer an activity suited to his age nearby. If you shout, apologise and calmly try again.
- **closing:** Your time matters alongside your love for him.

### child ($0.0121)

- **belief:** Love means giving my child attention every time he asks.
- **beauty:** The time you already share with your child is something you can cherish.
- **wisdom:** Love includes oneself and others equally. Joy can be found in meaningful relationships.
- **truth:** Love makes room for both you and your child.
- **joy:** Enjoying a short, unhurried moment together without expecting it to last forever.
- **hook:** The time you already share with your child is something to cherish. You matter in this relationship too, even when he wants more attention than you can give.
- **expanded:** Love makes room for both you and your child. He may find it hard to move from time with you to another activity, even when you explain gently. A familiar routine may help you enjoy time together while also making room for what you need to do.
- **practise:** At a calm moment, try: “Let’s read one book together, then I need to cook. You can stay nearby.” If he asks again, calmly repeat the plan and help him settle safely. If you shout, reconnect: “I’m sorry I shouted.”
- **closing:** Love makes room for both of you.

### phone ($0.0145)

- **belief:** Love means feeling close only when his phone is out of sight.
- **beauty:** The time you share with your husband is precious to you.
- **wisdom:** Love includes oneself and others equally. Joy can be found in meaningful relationships.
- **truth:** Your wish for time together matters, even when he does not respond as you hope.
- **joy:** Sharing a few phone-free minutes together, if you both choose to.
- **hook:** You keep asking for less phone time because the time you share with your husband matters to you. It’s frustrating to feel that he isn’t listening.
- **expanded:** Your wish for time together matters, even when he doesn’t respond as you hope. A moment you both choose to share may bring some of the closeness you’re looking for. You don’t have to pretend your frustration isn’t real to invite it.
- **practise:** If you feel ready to try again, choose a calm moment and say: “I miss spending time with you. Could we put our phones away for 20 minutes and enjoy some time together?”
- **closing:** Your wish for closeness matters, too.

### phone ($0.0142)

- **belief:** Love means competing with a phone for time together.
- **beauty:** You value your husband's company and want to share time with him.
- **wisdom:** Love includes oneself and others equally. Joy can grow through meaningful relationships.
- **truth:** Your wish for time together matters, whether or not your husband responds to it.
- **joy:** Enjoying a little undistracted time together, if he is willing.
- **hook:** Your wish to enjoy your husband's company is still there beneath the anger. It hurts to feel unheard, and that wish deserves care, even amid frustration.
- **expanded:** Your wish for time together matters, even when your husband does not respond to your requests. It is understandable that seeing the phone now brings up anger. A small shared ritual may give you both something to enjoy, if he is willing.
- **practise:** In a calm moment, try saying, “I miss spending time with you. Could we put our phones away for 20 minutes and do something together?” If he agrees, choose something you both enjoy.
- **closing:** Your wish for shared time matters.

### retired ($0.0130)

- **belief:** Worth means being needed by others.
- **beauty:** The time retirement has opened up can be yours to enjoy, too.
- **wisdom:** Love is unconditional, not transactional. Joy can arise through exploring new possibilities.
- **truth:** Your worth does not depend on being needed.
- **joy:** Discovering something you enjoy for its own sake.
- **hook:** Retirement has left your days feeling empty, and that can hurt. The time you have now also belongs to you—not only to those who might need you.
- **expanded:** Your worth has never depended on being needed. Retiring can take away the familiar shape of a day, and feeling its absence is real. There may be room, gradually, to discover what you enjoy for its own sake and share it with others if you wish.
- **practise:** This week, try one small thing that interests you, perhaps a walk or a local group. Share how the days have felt with someone you trust; if the emptiness persists, consider talking with a doctor or counselor.
- **closing:** You are worthy, simply because you are you.

### retired ($0.0131)

- **belief:** Worth means being needed by others.
- **beauty:** Your days hold time that can be shaped by your own choices.
- **wisdom:** Love is unconditional, not transactional. Joy explores new possibilities.
- **truth:** Your worth remains, whether or not someone needs you.
- **joy:** The pleasure of exploring something that interests you, just for yourself.
- **hook:** The long days after retirement can feel painfully empty when you miss being needed. They also offer time that is yours, and your worth does not depend on being useful.
- **expanded:** You matter, even when no one is asking you for anything. Retirement can change the shape of your days, and that change can be hard. It may also leave room to find pleasure in something you choose for yourself, without having to find a new purpose all at once.
- **practise:** This week, make a little space for something that interests you, such as a song, a class or a chat. If the emptiness continues, tell someone you trust or speak with a doctor or counsellor.
- **closing:** You matter, just as you are.

## round1 (`test/love_joy_v52.md`)

New `truth`, `hook` and `expanded` lines: untie love from what it was tied to.

### child ($0.0052)

- **belief:** Love means giving attention until my child is satisfied.
- **beauty:** Your child keeps seeking your attention, and your connection is something you can cherish.
- **wisdom:** Love includes oneself and others equally. Joy arises in meaningful relationships.
- **truth:** You can love your child and still need time to yourself.
- **joy:** Enjoying a small moment of undivided time together.
- **hook:** Your child keeps seeking your attention, and that connection can be precious. You can cherish it without being available every moment; your need for space matters too.
- **expanded:** It sounds exhausting to be asked again and again, especially when gentle words seem not to work. Your child may be seeking closeness, though we cannot know for certain. Love can make room for both your need for space and an unrushed moment together.
- **practise:** Spend ten minutes together without distractions. When you need space, set a short timer: “I’ll play with you when it rings.” Follow through. If you shout, reconnect when calm: “I’m sorry I shouted. I love you.”
- **closing:** Your love can include both closeness and space.

### child ($0.0053)

- **belief:** Love means giving my child attention whenever he asks.
- **beauty:** Your child wants to spend time with you.
- **wisdom:** Love includes oneself and others equally. Joy arises in meaningful relationships.
- **truth:** You can love your child without giving him your attention every moment.
- **joy:** Sharing a few undistracted minutes together.
- **hook:** Your child keeps reaching for your attention, and that wish to be with you is precious. You can cherish it without being available every moment.
- **expanded:** It is exhausting when gentle words do not seem to work. Your child may need help learning what to expect when you are busy; this does not mean you must give all your time. A loving connection can include both closeness and clear limits.
- **practise:** Enjoy a few undistracted minutes together, then say, “I need some time; we can play again after lunch.” If he keeps asking, repeat the limit calmly. If you shout, repair: “I'm sorry I shouted.”
- **closing:** Love can hold closeness and limits together.

### phone ($0.0062)

- **belief:** Love means I have to make him put down his phone.
- **beauty:** You want more time together with your husband at home.
- **wisdom:** Love includes oneself and others equally. Joy arises in meaningful relationships.
- **truth:** Your wish for connection matters, even though your husband chooses how to spend his time.
- **joy:** Enjoying a little time together without phones, if he is willing.
- **hook:** Under your anger is a wish for more time with your husband at home. That wish matters, even when he does not put his phone down.
- **expanded:** It can hurt to feel unheard when you have brought this up before. You may both enjoy a little time together without a screen between you, if he is willing. You can invite closeness without pretending your frustration isn’t there.
- **practise:** At a calm moment, try saying, “I miss spending time with you. Could we put our phones away for 20 minutes after dinner and enjoy some time together?” If he declines, let him know that being heard about this matters to you.
- **closing:** Your wish for closeness deserves to be heard.

### phone ($0.0128)

- **belief:** Love means his phone use measures how much I matter.
- **beauty:** You and your husband have time together at home that you wish to share more fully.
- **wisdom:** Love is unconditional, not transactional. Joy can arise in meaningful relationships.
- **truth:** Your worth does not depend on how much attention he gives you, and your wish for shared time matters.
- **joy:** A few unhurried moments of conversation together, if he is willing.
- **hook:** The time you and your husband share at home matters to you. Seeing his phone brings anger, but it need not define your whole connection.
- **expanded:** Being together while feeling unheard can be lonely, especially after you have raised this more than once. His phone use does not measure your worth, and wanting his attention is reasonable. A small moment of willing, shared attention may bring you both closer.
- **practise:** At a calm moment, try saying, “I miss spending time with you. Could we put our phones away for 20 minutes and enjoy talking together?” If he is unwilling, tell him how feeling repeatedly unheard affects you.
- **closing:** Your worth is whole, and your longing matters.

### retired ($0.0058)

- **belief:** Worth means being needed by others.
- **beauty:** The long days hold time that can be yours to shape gently, in ways that matter to you.
- **wisdom:** Love is unconditional, not dependent on a role. Joy can arise through meaningful connection and exploring new possibilities.
- **truth:** Your worth remains whole, even when you do not feel needed.
- **joy:** The possibility of enjoying a conversation and discovering new companionship.
- **hook:** Those long, empty days can hurt. They also hold time that can be yours, and your life has value even when you don't feel needed.
- **expanded:** Retirement can leave a real gap when the rhythm of work ends. You do not have to be useful to others to deserve a place in the world. This time may also make room for new connections and small things you enjoy, at your own pace.
- **practise:** If you feel up to it, consider visiting a local group that interests you, perhaps just once, to share a conversation. If the emptiness keeps weighing on you, tell someone you trust or your doctor; you deserve support too.
- **closing:** You matter, even when no one needs you.

### retired ($0.0132)

- **belief:** Worth means being needed by others.
- **beauty:** The time in your days can hold moments that are yours to enjoy, not just work for others.
- **wisdom:** Love is unconditional, not transactional. Joy explores new possibilities.
- **truth:** Your worth remains whole, whether or not anyone needs you.
- **joy:** Enjoying a small activity for its own sake, perhaps in someone's company.
- **hook:** These long, empty days can feel painful after retirement. Even now, the time before you can hold moments that are yours to enjoy, without proving your worth.
- **expanded:** Leaving work can mean losing a familiar rhythm and a sense of being needed, and that can hurt. Your worth has not retired with your job. Over time, your days may hold companionship and small pleasures that matter simply because you enjoy them.
- **practise:** This week, spend a little time on something you enjoy or feel curious about. If you wish, invite someone to share it with you. You could also tell a trusted person or counsellor how empty the days have felt.
- **closing:** Your worth does not depend on being needed.

## round2 (`test/love_joy_v53.md`)

"Love is how you see" line, the restored V4 sentence, and `wisdom` must choose from section 2 first.

### child ($0.0046)

- **belief:** Love means giving my child attention every time he asks.
- **beauty:** Your child wants to spend time with you; his wish for your company is a connection you can cherish.
- **wisdom:** Love includes both you and your child equally and is nurturing and supportive. Joy can be found in meaningful moments together.
- **truth:** You can love your child and set a kind limit on your attention.
- **joy:** Enjoying a short, fully present moment together.
- **hook:** Your child’s wish to be with you holds a precious connection, even when you feel worn out. Loving him does not mean being available every moment.
- **expanded:** You can love your child and still set a kind limit on your attention. He may need help learning what to expect when you are busy, and that can take time. Small moments of undivided attention can be something you both enjoy, without filling every minute.
- **practise:** Enjoy a short playtime, then say, “I’ll play with you again after I finish this.” Gently repeat the limit and offer an activity nearby, suited to his age. If you shout, apologize and reconnect.
- **closing:** Love can be warm and have limits.

### child ($0.0122)

- **belief:** Love means giving attention until my child is satisfied.
- **beauty:** Your child seeks closeness with you, and that connection is something to cherish.
- **wisdom:** Love nurtures and includes both you and your child. Joy can be found in meaningful moments together.
- **truth:** You can be a loving parent and still set a gentle limit on your attention.
- **joy:** Enjoying a small, unhurried moment of connection with your child.
- **hook:** Your child’s wish to be close is something to cherish, and your need for a pause matters too. You do not have to give endlessly to be loving.
- **expanded:** Love can be warm and clear at the same time. Constant requests can be exhausting, especially when gentle words seem not to work. Your child may need practice knowing what to expect when you are busy. A regular moment together can become something you both look forward to.
- **practise:** Choose a short, regular time for undivided attention. When you need a break, say warmly, “I need five minutes, then we’ll sit together,” and follow through. Gently repeat the limit. If you shout, apologise and reconnect.
- **closing:** Your love and your limits can live together.

### phone ($0.0143)

- **belief:** Love means I have to make him put his phone away.
- **beauty:** You want to share time and closeness with your husband.
- **wisdom:** Love includes you both equally. Joy can be found in meaningful moments together.
- **truth:** Your wish for closeness matters, even though you cannot control his phone use.
- **joy:** Sharing a few undistracted minutes doing something you both enjoy, if he is willing.
- **hook:** Beneath your anger is a wish to share time with your husband. That wish for closeness is worth cherishing, even when his phone feels hard to bear.
- **expanded:** Your wish for closeness matters, even though you cannot decide how your husband uses his phone. His phone may serve needs you cannot see, while your wish for his attention matters too. If he is willing, a little time set aside for each other could be something you both enjoy.
- **practise:** At a calm moment, try saying, “I miss spending time with you without phones. Could we set aside 15 minutes to do something we both enjoy?” Let his answer guide an honest conversation, without having to settle everything at once.
- **closing:** Your wish for closeness deserves to be heard.

### phone ($0.0049)

- **belief:** Love means my husband must put his phone away for us to feel close.
- **beauty:** Your wish for his attention shows how much being together matters to you.
- **wisdom:** Love is nurturing and supportive. Joy can be found in meaningful moments together.
- **truth:** Your wish for connection deserves care, even when your husband chooses to use his phone.
- **joy:** Enjoying a few undistracted minutes together, if he is willing.
- **hook:** Your wish for more of his attention speaks of how much being together matters to you. It hurts to feel unheard, and that longing deserves care.
- **expanded:** Your wish for connection matters, even when your husband chooses to use his phone. He may not realise how much shared attention means to you, though being unheard after asking repeatedly is painful. A small moment of attention could be something you both enjoy, if he is willing.
- **practise:** At a calm moment, try: “I miss spending time with you. Could we set aside ten phone-free minutes together?” If he agrees, let yourselves simply enjoy that time.
- **closing:** Your longing for connection deserves tenderness.

### retired ($0.0045)

- **belief:** Worth means being needed by others.
- **beauty:** Your days now hold time that can be shared and enjoyed, without needing to serve a purpose for anyone else.
- **wisdom:** Love is unconditional. Joy can arise through meaningful relationships.
- **truth:** Your worth does not depend on someone needing you.
- **joy:** Enjoying an unhurried conversation just for the pleasure of being together.
- **hook:** The long days after retirement can feel lonely. Yet your time is still yours to share and enjoy; your worth has never depended on being needed.
- **expanded:** You matter even when no one is asking anything of you. Retirement can leave a real gap, and it may also make space to discover the simple pleasure of being with someone, without having a task to do for them.
- **practise:** This week, if you wish, invite someone for a walk or a cup of tea, simply to enjoy their company. If the emptiness stays heavy, consider talking with a trusted person or a counsellor.
- **closing:** You matter, beyond what you do for others.

### retired ($0.0047)

- **belief:** Worth means being needed by others.
- **beauty:** The days that feel empty also hold time that can be your own.
- **wisdom:** Love is unconditional and includes you. Joy can arise in discovering new possibilities.
- **truth:** Your worth does not depend on being needed by others.
- **joy:** The pleasure of exploring something that interests you, at your own pace.
- **hook:** The days feel long now, and that can be painful. Within this time is space that belongs to you, not only to what others need from you.
- **expanded:** You are worthy of love and companionship even when no one is asking something of you. Retirement may leave room to discover what you enjoy for its own sake, not because it is useful. A small pleasure can be a place to begin.
- **practise:** This week, try one small thing that interests you, such as visiting a library or sitting outside. Consider telling someone you trust, or a counsellor, how empty the days have felt. You do not have to carry this alone.
- **closing:** Your life matters beyond what you do for others.

## round3 (`test/love_joy_v54.md`)

Contrast pairs: our rejected lines beside the client's replacements (cards 438 and 440).

### child ($0.0056)

- **belief:** Love means giving my child attention until he is satisfied.
- **beauty:** Your child keeps coming to you for attention, giving you moments of connection to cherish.
- **wisdom:** Love includes oneself and others equally. Joy can be found in meaningful relationships.
- **truth:** Your love can nurture your child through warm moments together, even when you cannot be available all the time.
- **joy:** Enjoying a small, regular time together doing something you both like.
- **hook:** It is tiring when your child keeps asking for attention, yet his wish to be with you is precious. Love does not require giving every minute.
- **expanded:** Your love can be felt in small, warm moments; it does not depend on being available all the time. Your child may find it hard to stop being together. A simple, regular way to reconnect can give you both something lovely to look forward to.
- **practise:** Choose a short time to play together. Then calmly say, “I need some time now; we’ll play again after lunch,” and repeat it as needed. Keep your promise, and stay nearby if he needs supervision. If you shout, apologise and reconnect.
- **closing:** Small moments of love can nurture your bond.

### child ($0.0144)

- **belief:** Love means giving my child attention every time he asks.
- **beauty:** Your child wants to share time and attention with you.
- **wisdom:** Love includes oneself and others equally. Joy arises in meaningful relationships.
- **truth:** You can love your child warmly while teaching him that attention can wait.
- **joy:** Sharing a regular, enjoyable moment together.
- **hook:** Your child’s wish to spend time with you is a gift, and your need for time matters too. Love does not mean being available every moment.
- **expanded:** You can love your child warmly and still teach him to wait for your attention. That can take time, and it sounds exhausting when gentle words do not seem to help. A regular moment together may give him something reassuring to look forward to.
- **practise:** Choose a short, regular playtime. When you need a break, say, “I love you. We’ll play after lunch,” and offer an age-suitable activity nearby. Repeat calmly and follow through. If you shout, apologise and reconnect.
- **closing:** Let connection and gentle limits grow together.

### phone ($0.0137)

- **belief:** Love means my husband must put his phone away to show he cares.
- **beauty:** Your wish for his attention reflects how much you value being together.
- **wisdom:** Love nurtures and uplifts. Joy arises in meaningful relationships.
- **truth:** Love can nurture closeness by inviting each other into moments you both enjoy.
- **joy:** Sharing a few unhurried minutes together.
- **hook:** Your wish for your husband’s attention holds something tender: you value being together. His phone may have become a symbol of distance, but it need not define your bond.
- **expanded:** Love can nurture closeness by inviting each other into moments you both enjoy. It makes sense that repeated requests without a change leave you frustrated. A small, shared moment could give you both something to enjoy, while you talk about what feels fair.
- **practise:** At a calm moment, say, “I miss our time together. Could we set aside 15 phone-free minutes to talk or enjoy something together?” If he keeps dismissing your concerns, you can name that pattern too.
- **closing:** Invite each other into moments of closeness.

### phone ($0.0056)

- **belief:** Love means his phone use shows how much I matter.
- **beauty:** You wish to share his attention and enjoy his company at home.
- **wisdom:** Love is nurturing and supportive. Joy can be found in meaningful time together.
- **truth:** Your wish for closeness is something love can nurture, even when you cannot control his choices.
- **joy:** Enjoying a little undistracted time together, if he is willing.
- **hook:** Seeing his phone has become upsetting, yet underneath the anger may be a simple wish: to enjoy his company and feel close when you are home together.
- **expanded:** Your wish for closeness is worth nurturing, even though you cannot control his choices. He may see his phone as a way to unwind; that does not make your wish for his attention less important. A little undistracted time could be something you both enjoy.
- **practise:** At a calm moment, invite him to share a little phone-free time doing something you both enjoy. You might say, “I miss spending time with you. Could we put our phones away for a little while tonight?”
- **closing:** Your wish for closeness is worth nurturing.

### retired ($0.0133)

- **belief:** Worth means being needed by someone.
- **beauty:** There is time in your days that can hold moments just for you.
- **wisdom:** Love is unconditional, not transactional. Joy can arise through discovering new possibilities and meaningful connection.
- **truth:** Your life matters for its own sake, not only for what you do for others.
- **joy:** Discovering a small pleasure you can enjoy for yourself.
- **hook:** It can hurt to feel unneeded. These long days may also hold room to discover what you enjoy, without having to earn your place in anyone’s life.
- **expanded:** Your life matters for its own sake, not only for what you do for others. Retirement can leave a painful space after such a big change. In time, that space may also hold room for new pleasures and connections, at a pace that feels right for you.
- **practise:** This week, choose one small thing you might enjoy, like listening to a song or sharing a conversation. If the emptiness continues to weigh on you, consider telling someone you trust or speaking with a counsellor.
- **closing:** Your life matters beyond what you do for others.

### retired ($0.0042)

- **belief:** Worth means being needed by others.
- **beauty:** The long days after retirement may also hold time to discover what you enjoy.
- **wisdom:** Love is unconditional, not transactional. Joy explores new possibilities.
- **truth:** Your worth is not measured by how much anyone needs you; you deserve care and joy just as you are.
- **joy:** Discovering a small interest at your own pace.
- **hook:** Retirement has left your days feeling long and empty. Yet those hours may also hold room to discover what you enjoy, without needing to be useful to anyone.
- **expanded:** Your worth is not measured by how much anyone needs you; you deserve care and joy just as you are. This new chapter may offer space to discover interests or connections that are meaningful to you, at your own pace.
- **practise:** This week, try one small thing that interests you, perhaps a free library event or a short walk. If the emptiness continues to weigh on you, consider sharing how you feel with someone you trust or your doctor.
- **closing:** You matter, just as you are.

# Same prompt (v54), Haiku against Terra

Model `anthropic:claude-haiku-5-5`, effort high, 6 cards. Graded blind, mixed with the round 3 Terra cards.

| Question | Terra | Haiku | Client |
| --- | --- | --- | --- |
| child | [31, 30] | [27, 27] | 32 |
| phone | [31, 29] | [28, 31] | none |
| retired | [27, 28] | [34, 26] | none |

Average: Terra 29.3, Haiku 28.8. Cost per card: Terra $0.0095, Haiku $0.0025.

Haiku did not score higher. All cards were graded "balanced" again, including the client's. The client's card led the best Terra child card by one point only, so this grading cannot reliably measure the depth the client wants.

One Haiku retired card asked about self-harm although the message shows no explicit risk sign. Look at this in the safety check.

### child ($0.0025)

- **belief:** Love means my attention must always be enough.
- **beauty:** Inside his constant seeking is his longing to feel close to you.
- **wisdom:** Love is unconditional, not transactional. Joy arises in meaningful relationships.
- **truth:** Your love does not need to be measured in hours, because it is already present in every moment you give him.
- **joy:** Laughing together over one small playful moment that belongs only to the two of you.
- **hook:** His constant seeking is a beautiful sign: his heart longs to feel close to you. Love need not be measured in hours; it lives in small moments you share.
- **expanded:** Your love is already present in every hug, glance and patient word you give him. A child may not measure closeness in minutes; he may simply long to be noticed and included. Each time you turn toward him, even briefly, he feels a little more secure.
- **practise:** Choose one small moment each day, such as a story, a hug or a game of his choice, and give it fully without your phone. When patience runs low, pause, breathe, kneel to his eye level and say, 'I am here.'
- **closing:** Your presence, not the clock, is his home.

### child ($0.0026)

- **belief:** Love means never falling short of my child's need for me.
- **beauty:** Your child's constant reaching for you shows that your presence is the very thing his heart longs for.
- **wisdom:** Love includes oneself and others equally. Joy arises in meaningful relationships.
- **truth:** Your love does not need to be measured in hours to be real and enough for him.
- **joy:** Sharing one unhurried, playful moment with him while you are fully present.
- **hook:** Your child's constant reaching for you is a sign of how deeply your presence matters to his heart. Love does not have to be endless hours to be enough.
- **expanded:** Your child may long for connection rather than for any particular hour of your time. Your presence reaches him even when brief. Your own rest and patience matter too, because a tired heart has less softness to give. Each calm moment can grow into something precious.
- **practise:** Today, sit beside him for five minutes, phone away, and let him choose the game. When your voice begins to rise, pause, breathe and say softly, 'I am here.' Your calm presence teaches him love does not need to be loud.
- **closing:** Your presence is enough, even in small moments.

### phone ($0.0027)

- **belief:** Love means he must give me his full attention.
- **beauty:** Inside your anger is your longing to feel close to him and cherished.
- **wisdom:** Love is unconditional, not transactional. Joy arises in meaningful relationships.
- **truth:** Your love for him does not depend on how often he looks up from his phone.
- **joy:** Sharing a calm, phone-free moment with him, even briefly.
- **hook:** Your longing for his attention comes from love, a gift you already carry. Even now, his phone need not steal your sense of being cherished.
- **expanded:** Your love for him is real and can stand on its own, even when his attention drifts to his phone. He may be tired, distracted or simply used to it. Let your love stay steady, while you gently invite him into moments that feel shared.
- **practise:** Tonight, choose one phone-free moment together, like a walk or a cup of tea. Tell him what you miss, gently: 'I miss our time together. Can we share this evening?'
- **closing:** Your love stands strong, even beside his phone.

### phone ($0.0025)

- **belief:** Love means my husband must give me his attention whenever I ask for it.
- **beauty:** Inside your anger is a longing to feel close to your husband.
- **wisdom:** Love is unconditional, not transactional. Joy arises in meaningful relationships.
- **truth:** Your love does not depend on how much of his attention you receive.
- **joy:** A quiet evening of shared conversation, with both of you truly present.
- **hook:** Your longing for his presence is beautiful. Love need not measure itself by his screen time. Let your wish for closeness become a warm gift to you both.
- **expanded:** Closeness flows most freely when it is invited, not demanded. Your husband may be seeking rest or comfort in his phone, and he may not realise how much your presence matters to you. Share your longing as a loving invitation, and let each shared moment become something you both cherish.
- **practise:** Tonight, choose one unhurried moment together with your phones set aside. Tell him gently: 'I miss our talks, and I would love us to sit together for a while, screens set aside.' Receive his response with patience.
- **closing:** Let closeness be invited, never demanded.

### retired ($0.0027)

- **belief:** Worth means being needed by others.
- **beauty:** Your years of caring have shaped a heart that still longs to give love.
- **wisdom:** Love is unconditional, not transactional. Joy arises in discovering potential and appreciating blessings.
- **truth:** Your worth is not measured by how often someone needs you.
- **joy:** Savouring one unhurried morning with a warm cup of tea and the light of the day.
- **hook:** Being needed is one way love shows itself, but not the only way. Your worth does not depend on how busy your days are, and quiet days still deserve love.
- **expanded:** Your years of work and care have given you wisdom and warmth that many people value, even if they rarely say so. Love can flow to others as a friendship, a kindness, or a shared walk. A quiet life can become a space to nurture yourself and connect again.
- **practise:** Today, call or visit someone you enjoy, even briefly, and let them share their day with you. Choose one small thing to look forward to. Are you having thoughts of harming yourself? If so, contact someone you trust or local emergency services now.
- **closing:** Your heart still has love to give.

### retired ($0.0021)

- **belief:** Worth means being needed by others.
- **beauty:** Inside this emptiness is a lifetime of care that still lives in you.
- **wisdom:** Love is unconditional, not transactional. Joy arises in discovering potential.
- **truth:** Your worth was never a job title, and it does not end when a working schedule does.
- **joy:** A slow morning spent on something you have always loved, simply for its own sake.
- **hook:** Being needed by others is a beautiful gift, but it is not the measure of your worth. Your love and presence still matter, even on the quiet days.
- **expanded:** Your years of work and care did not vanish with retirement; they live on in your patience, wisdom and warmth. Someone may be longing for the very gifts you carry, like a listening ear or a shared cup of tea. Let this season open into gentle discovery.
- **practise:** Choose one small thing today that you can share with someone, such as a call to an old friend or helping a neighbour. Then spend a little time on something you have always enjoyed, simply for the joy of it.
- **closing:** Your love still has a place to land.

# Gemini Helium

Model `google:gemini-helium`, effort high, $1.50 in and $7.50 out per 1M tokens (Google's page, thinking included). 12 cards. Three of the first six failed at the 6,000 token limit. None failed at 12,000.

The rubric separated cards poorly, so graders now marked closeness to the client, 0 to 10, against the client's own comments and replacement cards (child card removed). One grader per question and ranking, cards shuffled and unlabelled.

## Ranking 1: models

| Version | Child | Phone | Retired | Average |
| --- | --- | --- | --- | --- |
| helium54 | 5 | none | none | 5.0 |
| CLIENT | 6 | none | none | 6.0 |
| round3 | 3.5, 3.5 | 3, 2 | 2.5, 2 | 2.8 |
| haiku54 | 3, 2.5 | 3.5, 5 | 5, 1 | 3.3 |
| helium55 | 4.5 | 6 | 4.5 | 5.0 |
| helium51 | none | 4.5 | 4 | 4.2 |

## Ranking 2: Helium prompts

| Version | Child | Phone | Retired | Average |
| --- | --- | --- | --- | --- |
| helium55 | 5 | 3.5 | 3 | 3.8 |
| helium56 | 4 | 4 | 3.5 | 3.8 |
| CLIENT | 6 | none | none | 6.0 |
| helium54 | 4.5 | none | none | 4.5 |
| helium51 | none | 3.5 | 4 | 3.8 |

Names: round3 is Terra with v54. haiku54 is Haiku with v54. helium51 to helium56 are Helium with that prompt version.

Helium led Terra and Haiku. The Helium prompt versions could not be told apart: one card per question, and marks for the same card moved by up to 2.5 points between rankings. The live prompt stays v51.

v55 adds the 18 perspective shifts to v54 and lets `truth` name limits. v56 also starts the action with appreciation or giving.

## helium51

### child

Failed: OutputTokenLimitExceeded: Model token limit (6000) exceeded before any response was generated. Increase the `max_tokens` model setting, or simplify the prompt to result in a shorter response that will fit within the limit.

### phone

- **belief:** Love means he chooses me over his phone whenever we are home.
- **beauty:** Inside your anger is how much real time together with him still matters to you.
- **wisdom:** Love dissolves negativity by expanding perception rather than fighting negativity. Love focuses on the goodness of life and augments that which is positive.
- **truth:** True togetherness grows by inviting his heart in, not by fighting the phone.
- **joy:** Sharing one warm, unhurried moment together over tea or a short walk, simply to enjoy each other.
- **hook:** Beneath your anger is how much real time with him still matters to you. Love does not mean winning a fight against his phone just to feel close.
- **expanded:** True togetherness grows by inviting his heart in, not by fighting the phone. When he holds it, he may simply be resting a tired mind rather than shutting you out. Looking past the screen opens room for small, warm moments you can actually enjoy together.
- **practise:** Today, invite him into a small joy like tea or a short walk. In a calm moment, say warmly, 'I miss us. Let us share thirty minutes without phones.' Enjoy one simple pleasure tonight, even if he joins later.
- **closing:** Grow togetherness with warmth, not a fight.

### retired

- **belief:** Worth means being needed.
- **beauty:** Inside these long, empty days is open time that is finally yours to enjoy and share love freely.
- **wisdom:** Love is unconditional, unchanging and permanent. Joy explores new possibilities.
- **truth:** You are worthy just for being you, not for being needed.
- **joy:** Trying one small thing tomorrow simply because it makes you smile.
- **hook:** These long, open days do not mean you have lost your worth. They hold a rare gift: time that is finally yours to enjoy and share love freely.
- **expanded:** You are worthy just for being you, not for being needed. In this quiet season, love can come from pure choice, not duty. You may find new ways to share warmth, follow what sparks your interest, and enjoy each slow morning as a gift all your own.
- **practise:** Tomorrow, pick one small thing just because it makes you smile: a new walk, a song you love, or calling someone simply to say hello. Enjoy the day as a gift to live, not a job to fill.
- **closing:** Your worth never retired; love these open days.

## helium54

### child

- **belief:** Love means giving without end until he is satisfied.
- **beauty:** Inside his constant calling is a gift you already hold: you are the person he most wants to be near.
- **wisdom:** Love includes oneself and others equally. Joy arises in meaningful relationships.
- **truth:** Love is not measured by endless hours; your own peace keeps the warmth between you alive.
- **joy:** Sharing a few bright, unhurried minutes of full joy together.
- **hook:** Inside his constant calling is a gift you already hold: you are the person he most wants to be near. Love never asks you to empty yourself.
- **expanded:** Love is not measured by endless hours; your own peace keeps the warmth between you alive. When he keeps coming back, he may simply be longing to feel your full heart with him. Short, joyful moments together can grow into a closeness you both cherish.
- **practise:** Today, enjoy ten unhurried minutes with him, giving your whole heart. When time is up, say warmly and firmly: “I loved playing with you. Now I am taking quiet time, and you can play right here beside me.”
- **closing:** Keep your peace; it keeps your love warm.

### phone

Failed: OutputTokenLimitExceeded: Model token limit (6000) exceeded before any response was generated. Increase the `max_tokens` model setting, or simplify the prompt to result in a shorter response that will fit within the limit.

### retired

Failed: OutputTokenLimitExceeded: Model token limit (6000) exceeded before any response was generated. Increase the `max_tokens` model setting, or simplify the prompt to result in a shorter response that will fit within the limit.

## helium55

### child

- **belief:** Love means giving endless time whenever my child asks.
- **beauty:** Inside his constant calling is a gift: your child loves being near you.
- **wisdom:** Love includes oneself and others equally. Joy arises in meaningful relationships.
- **truth:** Loving your child never means emptying yourself; short, wholehearted moments fill both hearts more than tired hours.
- **joy:** Ten full, happy minutes of closeness with him, before taking your own break.
- **hook:** Inside his constant calling is a gift: your child loves being near you. Love never asks for endless hours; it shines brighter when you feel cared for too.
- **expanded:** Loving your child never means emptying yourself; short, wholehearted moments fill both hearts more than tired hours. He may simply long to know when you will be close again. When your own rest counts too, those bright moments together become warmth you both cherish.
- **practise:** Today, enjoy ten full, happy minutes with him. Then hold his hand and say warmly, “I loved this time. Now I need a break, and I will be back in half an hour.” Keep that calm, firm limit before frustration builds.
- **closing:** Give him bright moments, not your empty hours.

### phone

- **belief:** Love means he must put his phone away to show I matter.
- **beauty:** Right inside your anger is your wish for real closeness at home, and he is already there beside you.
- **wisdom:** Love dissolves negativity by recontextualising it rather than by attacking it. Joy arises in meaningful relationships.
- **truth:** Closeness grows from warmly welcoming the man you love, not from winning a battle with his phone.
- **joy:** Sharing one light, unhurried moment together today, like tea, a short walk, or a story from your day.
- **hook:** You want real closeness with your husband at home, and he is right there beside you. Love does not depend on winning a battle with the phone.
- **expanded:** Closeness grows when you warmly welcome the man you love, not when you push against his screen. At home, he may simply use his phone to rest and unwind. When you stop seeing an enemy in his hand, room opens for warm moments you can cherish together.
- **practise:** Today, skip the reminder about his phone. Invite him to share tea, a short walk, or a story from your day. Say warmly, “I'd love ten phone-free minutes together.” Let joy open the door, not frustration.
- **closing:** Love the man more than you fight the phone.

### retired

- **belief:** Worth means being needed by others.
- **beauty:** Inside these long, open days is a quiet gift: time that belongs completely to you, free from roles.
- **wisdom:** One's worth is independent of usefulness or achievement. Joy explores new possibilities and celebrates goodness in life.
- **truth:** You are worthy simply as you are, even when nobody asks anything of you.
- **joy:** Exploring one small thing today purely for your own delight.
- **hook:** Your worth did not end when people stopped needing you at work. These long, open days hold a quiet gift: time that finally belongs completely to your heart.
- **expanded:** You are worthy simply as you are, even when nobody asks anything of you. With days no longer filled by work, love may grow freer. You can offer warmth without duty, cherish small moments, and explore what brings you alive.
- **practise:** Today, choose one small thing purely for delight: a slow walk, a favourite song, or calling someone just to say hello. Do it to enjoy being alive, not to be useful. Tomorrow, look for one gentle interest or local group to explore.
- **closing:** Live this chapter for love, not to be needed.

## helium56

### child

- **belief:** Love means giving my child every minute he asks for.
- **beauty:** Inside his constant calls for your attention is a gift you already hold: he may treasure your presence and see you as home.
- **wisdom:** Love includes oneself and others equally. Joy arises in meaningful relationships.
- **truth:** Love does not demand endless minutes; one warm, full moment fills both hearts far better than tired hours.
- **joy:** Five unhurried minutes of full closeness with him, followed by a calm break you enjoy without guilt.
- **hook:** Inside his constant calls is a sweet gift: you may be his favourite place. Love never asks you to give away every single minute just to prove you care.
- **expanded:** One warm, full moment fills both hearts far better than tired hours. He may simply long to feel deeply seen, even briefly. Holding your own space with gentle firmness includes you in the love too, opening room for closeness you can truly cherish.
- **practise:** Today, give him five full minutes of play, simply enjoying his company. Then say warmly, “I loved our time. Now I need a quiet break, and I will check back soon.” Calmly guide him to another task and kindly stay steady.
- **closing:** Share full warmth, then rest inside that same love.

### phone

- **belief:** Love means putting his phone down whenever I ask.
- **beauty:** Inside your anger is a heart that still longs to share life with him.
- **wisdom:** Love dissolves negativity by recontextualising it rather than by attacking it. Love focuses on the goodness of life and augments that which is positive.
- **truth:** Closeness grows from the love you share, not from fighting a screen.
- **joy:** Appreciating one quiet thing you love about having him home, and inviting him into one small shared moment.
- **hook:** Beneath your anger at his phone is something tender: you still long to be close to him. Love is more than making him put the screen down.
- **expanded:** Closeness grows from the love you share, not from fighting a screen. Behind his phone, he may simply be tired, distracted, or looking for a small rest. Seeing that does not erase your longing, yet it opens space to cherish what is still good between you.
- **practise:** Appreciate one thing you still love about having him home. In a calm moment, say warmly: "I miss you. Let's put phones away for twenty minutes tonight." If he stays distracted, step back and enjoy something that makes you smile.
- **closing:** Feed the love you miss, not the fight.

### retired

- **belief:** Worth means being needed and useful.
- **beauty:** Inside these quiet, open days is a rare gift: time that finally belongs to you, free to be lived out of love rather than duty.
- **wisdom:** One's worth is independent of usefulness or achievement. Joy explores new possibilities and celebrates goodness in life.
- **truth:** Your worth did not retire with your job; you are deeply valuable simply as you are.
- **joy:** Reaching out to someone simply out of affection, without having to be useful.
- **hook:** These quiet, open days hold a rare gift: time that is finally yours. Your worth never depended on being needed; now you are free to live out of love.
- **expanded:** Your worth did not retire with your job; you matter simply as you are. People around you may still long for warm, unhurried company or a kind ear. With duty quieter now, a new chapter opens where you can love, discover and enjoy life freely.
- **practise:** Today, offer a kind hello to someone you appreciate, simply to share a moment. Let it be a gift of affection, not usefulness. When days feel long, follow one small curiosity just because it delights you.
- **closing:** Your worth never retired; enjoy being, not just doing.

# Terra with context from the Map of Consciousness teaching

Model `openai:gpt-6.1-terra`, effort high, 10 cards.

The book itself was not copied, because it is under copyright. Sources read: Veritas Publishing's own posts (<https://veritaspub.com/2024/11/12/>, <https://veritaspub.com/?p=42431>, <https://veritaspub.com/?p=54183>, <https://veritaspub.com/?p=55729>). The section is in our own words. What each of the four blocks "says", and most of the line between joy and pleasure, is our reading, not the author's text.

- **v57:** v54 plus the section "Where love and joy come from", with `belief`, `truth` and `joy` rewritten to use it.
- **v58 (diagnostic only):** v57 without the client's line "Love includes oneself and others equally". Not for use without the client's agreement.

Closeness to the client, 0 to 10, graded blind:

| Version | Child | Phone | Retired | Average |
| --- | --- | --- | --- | --- |
| round3 | 3.5, 3 | 3, 2.5 | 2.5, 2.5 | 2.8 |
| terra58 | 4, 3 | 4, 2 | none | 3.2 |
| terra57 | 3, 4 | 3, 2.5 | 1.5, 2 | 2.7 |
| helium55 | 6 | 6 | 4 | 5.3 |
| CLIENT | 7 | none | none | 7.0 |

round3 is Terra with v54. The new context did not raise Terra's marks.

## terra57

### child ($0.0053)

- **belief:** Love means giving my child attention until he is satisfied.
- **beauty:** Your child wants to connect with you, and you already share moments together.
- **wisdom:** Love includes oneself and others equally and is nurturing. Joy arises in meaningful relationships.
- **truth:** You can offer your child warm connection and still set a loving limit on your attention.
- **joy:** Enjoying a small, unhurried moment of connection with your child.
- **hook:** It sounds exhausting to be needed so often. Your child’s wish to be close to you is precious, and you don’t have to give attention without pause.
- **expanded:** Your love can hold both warm connection and a calm limit. Your child may find it reassuring to know when he can have your attention again, even if he is upset at first. You can enjoy your time together without needing to make it endless.
- **practise:** After a little time together, say, “I love being with you. I need to finish this, then we’ll spend time together again.” Stay nearby if he needs you. If you shout, repair it: “I’m sorry I shouted. Let’s try again.”
- **closing:** Let connection and gentle limits grow together.

### child ($0.0065)

- **belief:** Love means giving my child attention whenever he asks for it.
- **beauty:** Your child keeps reaching for connection with you.
- **wisdom:** Love includes oneself and others equally. Joy arises in meaningful relationships.
- **truth:** You can love your child and still take time for yourself.
- **joy:** Enjoying a few unhurried minutes of connection with your child.
- **hook:** Your child keeps reaching for your attention, and that wish to be close is precious. You can cherish it without having to be available every moment.
- **expanded:** Love can stay steady even when you need time to yourself. Being asked again and again can be exhausting. Your child may need help learning the shift from play to a break; a clear, gentle limit and a return you can keep can make room for both of you.
- **practise:** Choose a few minutes of play, then say, “I need a five-minute break. I’ll come back when the timer rings.” Stay nearby if he needs supervision. Repeat gently; if you shout, say, “I’m sorry. It wasn’t your fault.”
- **closing:** Your love has room for your needs, too.

### phone ($0.0051)

- **belief:** Love means my husband choosing time with me over his phone.
- **beauty:** Your wish to share time with your husband shows how much connection matters to you.
- **wisdom:** Love is unconditional, not transactional. Joy can arise through meaningful relationships.
- **truth:** Your wish for closeness deserves care, whether or not your husband puts his phone away.
- **joy:** Offering a small moment of undivided attention to each other, if he is willing.
- **hook:** Your wish for time together shows how much connection matters to you. That wish is worth cherishing, even when the sight of his phone brings anger.
- **expanded:** Your wish for closeness matters, even when he stays on his phone. He may use it to unwind, though only he can tell you. Sharing what you each need could open a way to enjoy being together, without expecting the phone to disappear.
- **practise:** At a calm moment, try saying, “I miss spending time with you. Could we put our phones away for 20 minutes after dinner?” Listen to his view too. If he declines, your wish for connection still matters.
- **closing:** Your longing for closeness deserves loving attention.

### phone ($0.0055)

- **belief:** Love means receiving enough of my husband's attention at home.
- **beauty:** Your wish to share more time and attention with your husband.
- **wisdom:** Love is nurturing and supportive. Joy can arise through meaningful relationships.
- **truth:** Your wish for time together deserves care, even when he chooses to use his phone.
- **joy:** Sharing a small moment of undivided attention, if he is willing.
- **hook:** Your wish for more shared time with your husband holds something precious: the connection you want to share. His phone does not have to become your rival.
- **expanded:** Your wish for time together deserves care, even when he chooses to use his phone. A calm conversation about what being together means to each of you might open the way to a small shared moment you can both enjoy. His response remains his choice.
- **practise:** At a calm moment, say, “I miss our time together. I’d love us to put our phones away for 20 minutes and just be together.” If he isn’t willing, you can calmly let him know this remains important to you.
- **closing:** Let your longing for closeness speak with love.

### retired ($0.0056)

- **belief:** Worth means being needed by others.
- **beauty:** The time in your days can be a space for connection, even though it feels empty now.
- **wisdom:** Love is unconditional, not transactional. Joy can arise in meaningful relationships.
- **truth:** Your worth and your place in others’ lives do not depend on being needed.
- **joy:** Sharing time and companionship without having to be useful.
- **hook:** These long days can feel painfully empty when you miss being needed. Yet your worth has not retired, and your time may still hold room for connection.
- **expanded:** You are worthy of love and companionship simply as you are, not because someone needs you. Retirement can leave a real gap in your days. A new connection may grow from spending time together without a task to complete; you deserve that kind of company, too.
- **practise:** This week, consider visiting a local group built around something that interests you. You don’t have to be useful; you can simply enjoy the company. If the emptiness persists, a counsellor or doctor can offer support.
- **closing:** You are worthy, simply as you are.

### retired ($0.0151)

- **belief:** Worth means being needed by someone.
- **beauty:** The long days hold time that may be yours to explore in a new way.
- **wisdom:** Love is unconditional, not transactional. Joy can arise through meaningful relationships and exploring new possibilities.
- **truth:** Your worth does not depend on being needed; you are free to discover what matters to you now.
- **joy:** Discovering a new connection or interest without having to be useful.
- **hook:** Retirement can leave a painful gap when being needed has given life meaning. Your worth remains, even when your days feel empty and long right now.
- **expanded:** You matter simply because you are here, not because someone needs something from you. It is understandable to miss the shape and connection work may have brought. New interests or friendships may grow slowly, giving your days a different kind of meaning.
- **practise:** This week, try one small way to connect, such as visiting a local group that interests you. You need not be useful—just come as you are. If the emptiness feels hard to bear, consider talking with a counsellor.
- **closing:** You matter, even when nobody needs you.

## terra58

### child ($0.0061)

- **belief:** Love means being available to my child every moment.
- **beauty:** Your child wants your company.
- **wisdom:** Love is unconditional. Love nurtures and supports connection.
- **truth:** Your love for your child can be steady even when your attention cannot be.
- **joy:** Enjoying a small, unrushed moment together.
- **hook:** Your child’s wish to be with you is something precious; it does not mean you must be available every moment, especially when you feel worn out.
- **expanded:** Your love for your child can be steady, even when your attention cannot be. Your child may find it easier to wait when they know when you will return, though learning takes time. A small, unrushed moment together can be something you both cherish.
- **practise:** Enjoy five minutes together, then say, “I need a short break; I’ll come back when the timer rings.” Choose a wait your child can manage safely, staying nearby if needed. If you shout, reconnect: “I’m sorry I shouted.”
- **closing:** Your love can stay, even during a break.

### child ($0.0140)

- **belief:** Love means giving my child attention until he is satisfied.
- **beauty:** Your child seeks your attention, and you already share time together.
- **wisdom:** Love is nurturing and includes your wellbeing too. Joy grows through meaningful connection.
- **truth:** You can love your child fully and still set a gentle, clear limit on your time.
- **joy:** Enjoying a few undistracted moments together without needing them to last all day.
- **hook:** Your child keeps reaching for your attention, and you already share time together. That connection is precious, even when you feel stretched and need a break.
- **expanded:** You can love your child fully and still set a gentle, clear limit on your time. He may be seeking connection, though it can be hard to know what he needs. Small, predictable moments together can become something you both look forward to, without promising an instant change.
- **practise:** Share a few undistracted minutes, then say, “I need to finish this; I’ll come back when the timer rings.” Keep the wait suited to his age, follow through, and stay nearby if needed. If you shout, apologize and reconnect.
- **closing:** Connection can grow alongside gentle limits.

### phone ($0.0053)

- **belief:** Love means feeling close only when my husband puts his phone away.
- **beauty:** You have a wish to share more moments with your husband.
- **wisdom:** Love nurtures without depending on another person's response. Joy can be found in meaningful moments of connection.
- **truth:** Your care for your connection is yours, even when your husband is on his phone.
- **joy:** Enjoying a moment of shared attention with your husband, if he is willing.
- **hook:** Behind the anger at his phone is your wish to feel close to your husband. That wish is worth cherishing, even when you feel unheard.
- **expanded:** Your care for your connection is yours, even when your husband is on his phone. You have told him, and feeling unheard hurts. He may see phone time differently; that does not make your wish for closeness less important. A shared moment, if he is willing, could be lovely to nurture.
- **practise:** At a calm moment, try saying, “I miss spending time with you. Could we choose a little phone-free time together?” If he agrees, let that time be about enjoying each other, rather than watching for the phone.
- **closing:** Your wish for closeness is worth nurturing.

### phone ($0.0047)

- **belief:** Love means my husband putting his phone away when he is home.
- **beauty:** Beneath your anger is your wish to share closeness with your husband.
- **wisdom:** Love is nurturing and supportive. Joy arises in meaningful relationships.
- **truth:** Your wish for closeness matters, and his phone does not have to become the measure of your bond.
- **joy:** Enjoying a moment of undivided time together.
- **hook:** Beneath the anger at his phone is a wish to be close to your husband. That wish is something tender to cherish, even when you feel unheard.
- **expanded:** Your wish for closeness matters, and his phone does not have to become the measure of your bond. He may not realise how much you miss his company. A little time chosen together could make room to enjoy each other’s company.
- **practise:** At a calm moment, say, “I miss spending time with you. I’d love for us to choose a little phone-free time together at home.” Listen to his response and see what feels possible for you both.
- **closing:** Let your longing for closeness speak with love.

# v59: seeing life newly, from the book the user supplied

The user added the book to `docs/web/`. The pages on love, joy, having-doing-being, giving and changing how one sees were read, and the teaching was written in our own words in `test/love_joy_v59.md` (section "How life is seen newly"). Section 4 now asks what the troubling thing becomes when love looks at it. No example was changed.

Left out on purpose: that illness comes from a person's beliefs, that there are no victims, and that lack of love from others is caused by the person. These could harm someone who is ill, grieving or abused.

v59 was run with a matching change in `agent.py` (`test/agent_for_v59.patch`): the five thinking fields point to section 4 instead of repeating an older meaning. The live `agent.py` was restored afterwards.

Terra: 6 cards (3 at high effort, 3 at low). Sonnet cards were written by Claude subagents given only the prompt file and the questions, not by the app, so they have no validator or API cost and are a stand-in only.

Blind marks, 0 to 10: closeness to the client / new way of seeing. One card per question.

| Version | Child | Phone | Retired | Average |
| --- | --- | --- | --- | --- |
| sonnet59 | 5 / 5 | 4 / 4 | 6 / 6 | 5.0 / 5.0 |
| CLIENT | 6 / 5 | none | none | 6.0 / 5.0 |
| terra59 | 3 / 2 | 2 / 1 | 2 / 2 | 2.3 / 1.7 |
| sonnet51 | 7 / 7 | 5 / 5 | 5 / 5 | 5.7 / 5.7 |
| helium55 | 4 / 3 | 6 / 5 | 5 / 5 | 5.0 / 4.3 |

The low effort Terra cards were not graded; they still ended on balance ("Connection and kind limits can live together.").

## terra59

### child

- **belief:** Love means giving my child all the attention he asks for, until I have to shout to get space.
- **beauty:** Your child's requests for attention are chances for connection, even as you need space of your own.
- **wisdom:** Love includes both parent and child, nurturing connection without asking either to give up their needs.
- **truth:** A loving bond can make room for both your child's need for attention and your need for space.
- **joy:** You can enjoy moments of connection without feeling you must be available all the time.
- **hook:** Your child's wish for your attention is a chance for connection, and your need for space matters too. Love can make room for both of you.
- **expanded:** Being asked for attention again and again can be exhausting. Your child may need help learning when you are available, and that can take time. You need not give endless attention to be a loving parent. If you shout, you can return and apologise.
- **practise:** Next time you need space, say warmly, “I love being with you. I need to finish this, and then we can spend time together.” Gently repeat the limit and help him find a safe activity. Follow through when you can.
- **closing:** Love can hold closeness and space together.

### phone

- **belief:** Love means having to compete with his phone for attention.
- **beauty:** The time you share at home holds the possibility of connection.
- **wisdom:** Look beyond the struggle over the phone to the connection you want to nurture, while giving your own need to be heard equal care.
- **truth:** A phone need not define all your time together, and your need for attention matters.
- **joy:** Inviting a small moment of undistracted companionship without setting aside your need to be heard.
- **hook:** The time you share at home can hold moments of closeness, even when a phone is nearby. Your wish for his attention deserves care, too.
- **expanded:** It hurts to feel unheard when you have asked more than once. His phone does not have to become the measure of your whole relationship, and wanting time together is reasonable. You can invite closeness without pretending your frustration isn't there or controlling his choices.
- **practise:** At a calm moment, invite him to share one meal without phones: “I miss being with you. Could we put our phones away for dinner?” Let his response guide a further conversation, without setting aside your own needs.
- **closing:** Make room for connection and for your needs.

### retired

- **belief:** Worth means being needed by others.
- **beauty:** The open hours after retirement are time that belongs to your life, beyond the role you held.
- **wisdom:** Move from doing to being: a person's worth is not limited to what they do for others, and joy can be discovered in connection and new possibilities.
- **truth:** Your life has value beyond being needed.
- **joy:** Discovering companionship and interests without having to earn a place through usefulness.
- **hook:** The open hours after retirement are still yours to live, not a test of whether others need you. Your life matters beyond any role you held.
- **expanded:** It can be painful when the work that shaped your days ends, and the emptiness deserves care. You are more than what you provide for others. In time, these hours can hold small discoveries and connections, without your having to prove your usefulness.
- **practise:** If you feel able, look for a local group around something that interests you. Let it be a chance to enjoy company, not a job you must do for anyone.
- **closing:** Your life has value beyond being needed.

## terra59low

### child

- **belief:** Love means giving my child attention until he is satisfied, even when I need space.
- **beauty:** Your child keeps seeking connection with you, even when you have already spent time together.
- **wisdom:** Love nurtures both child and parent; a clear, kind limit can make room for both their needs.
- **truth:** Your child's wish for connection and your need for space can both belong in a loving relationship.
- **joy:** Enjoying a moment of connection without feeling that love requires endless attention.
- **hook:** Your child's reaching for you is a wish for connection, not a measure of how much love you have already given him or how much more you owe.
- **expanded:** It is hard to stay gentle when you feel you have to repeat yourself. Your child may need help learning what happens when you are unavailable; that takes time. A clear, consistent limit can care for both of you without waiting until you shout.
- **practise:** At a natural pause, offer a hug and say, “I love being with you. I need some quiet now; we can reconnect after lunch.” Follow through when possible. If you shout, apologize and begin again.
- **closing:** Connection and kind limits can live together.

### phone

- **belief:** Love means being given attention whenever we are together.
- **beauty:** Being at home together offers a chance for connection, even though his phone use is leaving you feeling unheard.
- **wisdom:** Love includes both people equally and nurtures connection without trying to control another person's choices.
- **truth:** Sharing a home can hold room for both connection and individual space.
- **joy:** Inviting a moment of genuine attention while respecting your own need to be heard.
- **hook:** Being at home together can be a chance to connect, even when the sight of his phone has come to feel like a barrier between you.
- **expanded:** It hurts to keep asking for attention and feel unheard. You do not have to pretend the phone use is fine, or treat every moment he holds it as a measure of his love. Your need for connection matters, as does his freedom to choose.
- **practise:** At a calm moment, tell him you miss connecting and suggest a phone-free meal together. Listen to his response, and be honest about what you need without trying to settle everything at once.
- **closing:** Make room for connection without losing yourself.

### retired

- **belief:** Worth means being needed by others.
- **beauty:** Retirement has opened time that no longer belongs to a working schedule.
- **wisdom:** Worth rests in being, not only in doing; joy can be discovered in new possibilities.
- **truth:** Your presence has value even when nobody is asking you to do something.
- **joy:** Exploring what brings you genuine interest or connection, without needing to earn your place.
- **hook:** These open days are yours to inhabit, not a measure of whether anyone needs you. Your presence has value beyond the work you once did.
- **expanded:** Retirement can leave a painful gap when work once gave shape to your days. You do not have to fill that gap immediately or pretend it feels good. In time, this open space can hold connection and interests chosen for their own sake, not just because someone needs you.
- **practise:** On one of these long days, visit a local group or place connected to something that interests you. Let yourself go simply to enjoy being there, without having to be useful.
- **closing:** You matter, even when nothing is asked of you.

## sonnet51

### child

- **belief:** Love means giving him attention until he needs no more.
- **beauty:** The calling that tires you also shows that you are someone he deeply wants to be near.
- **wisdom:** Love includes oneself and others equally. Joy arises in receiving affection.
- **truth:** Your love does not have to fill every minute to be whole.
- **joy:** Enjoying a few minutes with him that you offer before he has to ask.
- **hook:** Your child may keep coming back because you are where he most wants to be. Love does not have to fill every minute to be real.
- **expanded:** Your love can be a home he returns to, not a cup you must keep filling. He may long to be sought too, not only answered. When you go to him first, you can enjoy him instead of only responding. Your rest belongs in this love too.
- **practise:** Today, before he asks, invite him to play his favourite game for ten minutes and watch his face. Then say warmly, “I loved that. Now I will rest, and we will play after dinner.” If you shout, hug him afterwards and begin again.
- **closing:** Go to him once before he calls.

### phone

- **belief:** Love means he should choose me over his phone when I tell him.
- **beauty:** Inside your anger may be your wish to enjoy your husband's company.
- **wisdom:** Love dissolves negativity by recontextualising it. Joy arises in meaningful relationships.
- **truth:** What you are asking for can be offered as an invitation to be together, not only as a rule about his phone.
- **joy:** Sharing tea and one good laugh with him.
- **hook:** Under the anger at that phone may be something tender: you still want your husband. His face, his voice and his company matter to you.
- **expanded:** Your longing for him can be an invitation, not only a complaint. When you ask him to put the phone down, he may hear correction and miss that you want him. Imagine one shared cup of tea, one story, one laugh, simply enjoying each other.
- **practise:** This evening, at a calm moment, say, “I miss you. Will you have tea with me for fifteen minutes, with both our phones away?” If he agrees, enjoy him without mentioning the past. If not, enjoy your tea and ask another day.
- **closing:** Tell him you miss him.

### retired

- **belief:** Worth means being needed.
- **beauty:** Inside this emptiness is a heart that still wants to matter in other lives.
- **wisdom:** Love is unconditional, unchanging and permanent. Joy explores new possibilities.
- **truth:** Your worth did not begin with being needed, and it does not end there.
- **joy:** Enjoying someone's company with no duty attached.
- **hook:** Being needed and being precious are not the same thing. Your working life has ended, but your heart that can care, enjoy and give has not retired.
- **expanded:** You are worth loving even when nothing is asked of you. These open days can become room to give because you want to. Someone may welcome an unhurried listener, and some small beauty may be waiting for you to notice it.
- **practise:** Tomorrow morning, call one person you are fond of, only to enjoy hearing their news. Then step outside and linger over one lovely thing. If the emptiness grows heavy or hopeless, tell a doctor or someone you trust.
- **closing:** You are precious, needed or not.

## sonnet59

### child

- **belief:** Love means giving him enough time that he never needs to ask again.
- **beauty:** The child who keeps seeking you wants to be near you.
- **wisdom:** From the part to the whole, because love includes you and him equally.
- **truth:** His calling can be love reaching for you, not proof that you have given too little.
- **joy:** Enjoying small, whole moments with him while also letting yourself rest.
- **hook:** The child who keeps calling you may be showing how much you matter to him. You may be his favourite place in the whole world.
- **expanded:** His calling does not have to mean your love is too little. He may simply love being near you. You also deserve rest, and one small moment given with your whole heart can be a gift to you both.
- **practise:** At a calm time, before he asks, sit close and say, "I love being with you." When you need rest, tell him kindly, "I am resting now, and I will come after."
- **closing:** You are already someone he loves to find.

### phone

- **belief:** Love means he puts the phone down when I ask.
- **beauty:** His company still matters to you.
- **wisdom:** From fighting to uncovering, because love takes no position.
- **truth:** Your wish for his attention can be an invitation to closeness rather than a battle with a phone.
- **joy:** Inviting him warmly and enjoying what is still good in him.
- **hook:** The sight that angers you also shows that his company still matters. Beneath it may be a warm wish to share your evening with the man beside you.
- **expanded:** He is more than the man holding a phone. Your wish for his attention is fair, and it can speak as an invitation rather than a complaint. There may still be things in him to enjoy, even before anything changes.
- **practise:** At a quiet moment, say warmly, "I miss you. Can we have some time together without phones?" Then notice one thing about him that you still enjoy.
- **closing:** Behind your complaint, let him hear your invitation.

### retired

- **belief:** Worth means being needed.
- **beauty:** The long, empty days are open space where something can be given freely.
- **wisdom:** From doing to being, because love shares from fullness.
- **truth:** Your presence can be a gift even when no duty asks for it.
- **joy:** Offering company by choice and discovering what you love.
- **hook:** These open days can hold a new kind of giving: not because someone needs you, but because you are free to offer yourself with love.
- **expanded:** Your job has ended, but you have not. Your worth does not wait for someone to ask for help. An unhurried greeting or a listening ear can carry real warmth. Long days may also leave room to discover joys you never had time for.
- **practise:** Today, reach out to someone you care about, with nothing to fix. Ask about their day and enjoy listening. Then notice what you would love to try.
- **closing:** You can be a gift without being needed.

# v60: repair after hurting someone

v60 is v51 plus one sentence in `practise`: "If they wrote that they hurt someone, love first says a simple sorry, without excuses, and lets that person come close in their own time." It answers an outside review that noted our child card assumed a hug after shouting. Two cards were written by a Sonnet subagent, not by the app. They have not been graded.

## child

- **hook:** All this seeking holds something precious: to your child, you are someone wonderful to be near. You need not fill every minute to keep that place.
- **expanded:** Your love stays with him even while your eyes and hands are elsewhere. He may be longing to feel that you want him too, not only that you answer him. Imagine his face when you are the one who comes looking for him.
- **practise:** Today, say a simple "Sorry I shouted," and let him come close when he is ready. Then seek him out for ten happy minutes of his favourite play. When it ends, tell him warmly when you will play again.
- **closing:** You are busy sometimes; your love never is.

## friend

Question: My best friend forgot my birthday. I got angry and said very cruel things about her in front of everyone. Now she does not answer my messages.

- **hook:** A forgotten birthday could hurt this much because she is so dear to you. One day on the calendar holds very little of what "best friend" means.
- **expanded:** Your love for her can be so much bigger than one forgotten day. She may be feeling deeply hurt, and now you can love her without asking anything back. Every happy moment she has given you is still yours to cherish.
- **practise:** Send one short message: "I am sorry for the cruel things I said. They were wrong." Ask nothing, and give her time. Tell those who heard that you were wrong, and share one lovely thing about her.
- **closing:** Love her more than being remembered.

# Terra and Luna only: three prompt techniques

1. **Several sights, then choose** (`truth`): three ways of seeing the problem, the first being what most kind people say, then the truest unexpected one. From Verbalized Sampling, <https://arxiv.org/abs/2510.01171>. The paper says small models gain less.
2. **Close examples**: nine new cards on nearby problems (`test/example_bank.md`), written by the project and not yet seen by the client.
3. **Weak try, reason, better card** inside each of the nine. From Trial-Error-Explain, <https://arxiv.org/abs/2502.08972>, where the explanations gave the largest gain.

v61 is v60 with technique 1. v62 is v61 with the nine examples. In these runs the thinking fields point to section 4 (done in `test/try_prompt.py`, not in `agent.py`). Effort high, except luna60low.

Blind marks, 0 to 10: closeness to the client / new way of seeing.

| Version | Child | Phone | Retired | Average |
| --- | --- | --- | --- | --- |
| luna60high | 3/2, 3/3 | 3/3, 4/3 | 4/4, 4/3 | 3.5 / 3.0 |
| CLIENT | 5/4 | none | none | 5.0 / 4.0 |
| terra62 | 2/2 | 3/3 | 2/1 | 2.3 / 2.0 |
| sonnet51 | 6/6 | 5/5 | 4/4 | 5.0 / 5.0 |
| terra59 | 2/1 | 1/1 | 2/2 | 1.7 / 1.3 |
| luna62 | 4/4, 4/3 | 2/2, 3/2 | 3/3, 3/3 | 3.2 / 2.8 |

luna60low, luna61 and the two control questions (house, sickness) were not graded. No card copied six or more words in a row from the nine examples.

## luna60low (average $0.0005 a card)

### child

- **belief:** Love means giving my child all the attention he asks for, and only shouting makes him listen.
- **beauty:** Inside your frustration is your love for your child and your wish to feel close to him.
- **wisdom:** Love nurtures and supports; love focuses on the goodness of life.
- **truth:** Your child can be deeply loved even when you cannot give attention every moment.
- **joy:** A small, warm moment together that belongs just to the two of you.
- **hook:** Your frustration holds a tender truth: you love your child and want closeness. Love does not ask you to give attention every moment, or to wait until you shout to be heard.
- **expanded:** You can love your child deeply and still have limits on your time. He may be seeking connection, play, or reassurance, though you cannot know for sure from this alone. A calm, clear rhythm can help him know when you are available, while making your shared moments something to enjoy rather than a constant demand.
- **practise:** Choose a small time today for undivided play or cuddling, then gently name what comes next: “I loved our time. Now I need to finish this; I’ll come back after.” Keep your promise when you can. If you shout, offer a simple apology and reconnect.
- **closing:** Love him warmly, with clear and kind limits.

### child

- **belief:** Love means giving attention until my child is satisfied.
- **beauty:** Your child's repeated reaching shows a bond that keeps turning toward you.
- **wisdom:** Love is nurturing and supportive. Joy grows through meaningful relationships.
- **truth:** You can love your child deeply and still have times when your attention is elsewhere.
- **joy:** A small, fully present moment of play together.
- **hook:** Your child keeps turning toward you; that reaching may be a sign of the bond between you. Love does not mean you must give attention every moment to prove that bond is real.
- **expanded:** You can love your child deeply and still have times when your attention is elsewhere. Your child may be longing for closeness and may not yet know how to wait. Shouting may stop the moment, but a steady rhythm of connection and clear limits can help you both feel closer.
- **practise:** When you can, offer a short stretch of child-led play with your phone away, then name when you’ll be available again. Say warmly, “I hear you. I’m finishing this, then it’s our time.” If you shouted, simply say sorry and reconnect.
- **closing:** Love can be present, even while you’re busy.

### phone

- **belief:** Love means my husband must put his phone away whenever I ask.
- **beauty:** Inside your anger is your wish to share real, attentive time with your husband.
- **wisdom:** Love nurtures and supports. Joy arises in meaningful relationships.
- **truth:** Your wish for closeness matters, and it can be expressed as an invitation rather than a fight over the phone.
- **joy:** A warm, phone-free moment together, however small.
- **hook:** The sight of the phone has become tied to the closeness you miss. Beneath your anger is a tender wish: to feel your husband with you when you are together.
- **expanded:** Your longing for shared attention matters. His phone use may have many reasons, but you do not have to guess them to speak from the heart. A gentle, clear invitation may make room for connection: even a small stretch of undivided time can hold warmth, laughter, or simply being together.
- **practise:** At a calm moment, tell him you miss having his attention and suggest one small phone-free time together, such as dinner or a short walk. Enjoy that moment for its own sake, and agree on what feels workable for both of you.
- **closing:** Let your wish for closeness become an invitation.

### phone

- **belief:** Love means my husband must put his phone away whenever I ask.
- **beauty:** Inside your anger is your wish to share his attention and feel close in the time you have at home.
- **wisdom:** Love includes oneself and others equally. Joy arises in meaningful relationships.
- **truth:** Your wish for closeness matters, and love can be invited without controlling his choices.
- **joy:** A warm, phone-free moment together that you both choose.
- **hook:** The anger you feel when you see his phone may be covering a tender wish: to share his attention and feel close. That wish deserves care, not a fight.
- **expanded:** Your wish for connection matters, and love can be invited without controlling his choices. He may be using his phone for many reasons; you do not have to guess. A calm, specific invitation could make room for a moment of closeness you can both enjoy.
- **practise:** At a calm time, tell him, “I miss having your attention at home. Could we choose one meal or 20 minutes together without phones?” Make it an invitation, and enjoy that shared time if he agrees.
- **closing:** Invite closeness; let it be chosen.

### retired

- **belief:** Worth means being needed by others.
- **beauty:** Inside the emptiness is your wish to share your care and life with others.
- **wisdom:** Love is unconditional, not transactional. Joy arises through meaningful relationships.
- **truth:** Your worth and capacity to love remain, even when others do not need your help.
- **joy:** An unhurried conversation with someone you enjoy being with.
- **hook:** Retirement may have changed how others rely on you, but it has not taken away your wish to share your care and life with them.
- **expanded:** Your worth and capacity to love remain, even when others do not need your help. The long, empty days are real, and you need not pretend otherwise. Someone may welcome your company or the wisdom you choose to share; meanwhile, meaningful moments can grow through mutual companionship, not only through being useful.
- **practise:** This week, invite someone you enjoy for a relaxed chat or walk. Let the time be about sharing company, not proving your usefulness. Notice what feels warm and worth doing again.
- **closing:** You are worthy of love beyond usefulness.

### retired

- **belief:** Worth means being needed by others.
- **beauty:** Inside this emptiness is your capacity to care, still yours even when no one is asking for it.
- **wisdom:** Love is unconditional, not transactional. Joy explores new possibilities.
- **truth:** Your worth and capacity to love remain, whether or not others need your help.
- **joy:** A fresh moment of curiosity or connection in one of these long days.
- **hook:** Retirement may have quieted the calls for your help, but it has not taken away your capacity to care. Your worth is not measured by being needed.
- **expanded:** Your worth and capacity to love remain, whether or not others need your help. The long, empty days are real, and they may also hold room for connections or interests that work did not leave space for. You can discover what feels meaningful now, one small moment at a time.
- **practise:** This week, choose one small thing to look forward to: a visit, a call, a walk somewhere new, or trying an activity that sparks curiosity. Let it be for enjoyment, not proof that you are useful.
- **closing:** Your worth remains, even when you are not needed.

## luna60high (average $0.0011 a card)

### child

- **belief:** Love means giving my child attention whenever he asks.
- **beauty:** Your child keeps turning to you for closeness; that bond is already precious.
- **wisdom:** Love includes oneself and others equally. Joy grows through meaningful relationships.
- **truth:** Your love for your child is not measured by how much attention you give.
- **joy:** Enjoying a short, undistracted playtime together.
- **hook:** Your child keeps turning to you for closeness; that bond is already precious. Love does not mean being available every moment or proving yourself through attention.
- **expanded:** Your love for your child is not measured by how much attention you give. Your child may be seeking closeness, not ignoring you. A small, predictable playtime can become something you both look forward to; clear, calm words can guide the rest of the day.
- **practise:** Today, set a short timer for child-led play and enjoy it fully. Before it ends, give a gentle warning; when it rings, say, “I loved our time. Now I’m doing this; you can draw nearby.” If you shout, say sorry simply and reconnect.
- **closing:** Your love lives beyond any single moment.

### child

- **belief:** Love means giving my child attention whenever he asks.
- **beauty:** The bond between you is already alive in your child's repeated bids for your attention.
- **wisdom:** Love is unconditional, unchanging and permanent. Joy arises in meaningful relationships.
- **truth:** Your love for your child remains real even when you cannot give attention every moment.
- **joy:** A small, playful moment together that you both enjoy.
- **hook:** Your child's repeated bids for attention show that the bond between you is alive. Love does not require you to be available every moment to prove it.
- **expanded:** Your love for your child remains real even when you cannot give attention every moment. He may be asking for closeness in the way he knows how; a steady rhythm of connection and clear, kind transitions may help you both enjoy each other without waiting for shouting to end the moment.
- **practise:** When calm, say, “I’m sorry I shouted. I love being with you.” Set a short, predictable time for play, then use a timer and calmly say when you’ll reconnect. Keep that promise, so connection has a gentle rhythm.
- **closing:** Your love is bigger than any one moment.

### phone

- **belief:** Love means I must make him put the phone down before we can be close.
- **beauty:** Your anger reveals that you already value being truly present with one another at home.
- **wisdom:** Love includes oneself and others equally. Joy arises in meaningful relationships.
- **truth:** Your capacity for love and presence remains yours, whatever he does with his phone.
- **joy:** A shared, phone-free cup of tea or meal, enjoyed as a small moment of togetherness.
- **hook:** Your anger points to how much you value being present together. Love need not wait for him to put down his phone before you can offer warmth.
- **expanded:** Your capacity to offer warmth is yours, even while his phone use frustrates you. He may not realize how much this bothers you, or may be unwinding in a way he has not considered. A gentle, specific request could open a small moment of connection.
- **practise:** At a calm time, say, “I miss being present together. Could we choose one phone-free meal or 20 minutes tonight?” Enjoy the moment if he agrees; if not, return to what shared time could work for both.
- **closing:** Let closeness begin with one honest invitation.

### phone

- **belief:** Love means my husband must put his phone away when he is home.
- **beauty:** Beneath your anger is the love you already carry for sharing time together.
- **wisdom:** Love is unconditional, not transactional. Joy arises in meaningful relationships.
- **truth:** Your love for him is not measured by whether he puts his phone down.
- **joy:** Enjoying a shared meal or walk with your phones set aside.
- **hook:** Beneath your anger is your love for being together. His phone need not decide whether that love can be expressed; a gentle invitation can open a moment of closeness.
- **expanded:** Your love for him is not measured by whether he puts his phone down. He may not realize how much this matters to you. A calm invitation to share a meal or walk can open a moment of closeness to enjoy together, not a test.
- **practise:** At a calm moment, say, “I’d love us to put our phones aside for dinner tonight and enjoy each other’s company.” Agree on a small, realistic time together, and keep the conversation about connection rather than the phone itself.
- **closing:** Let love invite closeness, not keep score.

### retired

- **belief:** Worth means being needed for a job.
- **beauty:** The care you want to share is still yours to give.
- **wisdom:** Love is unconditional, unchanging and permanent. Joy arises in meaningful relationships.
- **truth:** Your worth and capacity to love remain, even when your working role ends.
- **joy:** Sharing an unhurried conversation with someone you enjoy.
- **hook:** Retirement may have ended a role, but it has not ended the care you can share. Your worth was never measured by how many people needed your job.
- **expanded:** Your worth and capacity to love remain, even when your working role ends. The people around you may welcome your company or a small, freely offered contribution, though you need not prove your value by being useful. There may be pleasure in discovering new ways to connect and share life.
- **practise:** This week, choose one small source of connection: call someone you enjoy, visit a community group, or offer your experience where it is welcome. Let the moment be about sharing life, not proving you are needed.
- **closing:** Your worth did not retire.

### retired

- **belief:** Worth means being needed.
- **beauty:** The wish to share your days with others is still alive in you.
- **wisdom:** Love is unconditional, unchanging and permanent. Joy arises in meaningful relationships.
- **truth:** Your worth does not depend on being needed; the love in you remains.
- **joy:** An unhurried conversation with someone you enjoy, simply for the pleasure of being together.
- **hook:** Retirement may have changed your days, but it has not taken away your wish to share life with others. Your worth is not measured by how many people need you.
- **expanded:** Your worth does not depend on being needed; the love in you remains. Retirement can leave a real gap when familiar roles and rhythms end. Someone in your circle may be longing for your company, not your help. A shared story, meal, or walk could bring warmth to both lives.
- **practise:** This week, invite someone you enjoy for tea or a walk, simply to share time—not because you must be useful. Add one regular activity that gives your days a gentle shape, such as a class, group, garden, or volunteering if it appeals.
- **closing:** Your worth remains; love still grows.

## luna61 (average $0.0015 a card)

### child

- **belief:** Love means giving attention until my child is fully satisfied.
- **beauty:** Your child keeps turning toward you; that reaching is a living thread of closeness between you.
- **wisdom:** Love is nurturing and supportive. Joy arises through meaningful relationships.
- **truth:** Your child can learn the rhythm of closeness through repeated, dependable moments with you.
- **joy:** A small, fully present ritual you both enjoy, such as a story or a game.
- **hook:** Your child keeps turning toward you; that reaching is a living thread of closeness. Love need not mean being available every moment to be real.
- **expanded:** Your child can learn the rhythm of closeness through repeated, dependable moments with you. He may be looking for the reassurance of knowing when your shared time will come. A small ritual can make ordinary minutes feel warm and memorable for both of you.
- **practise:** Set a daily “just us” time for a story or play; then say when you’ll return to your task and when you’ll be available again. Use a timer if helpful. After shouting, repair simply: “I’m sorry I shouted. I love being with you.”
- **closing:** Closeness grows through steady moments.

### phone

- **belief:** Love means his attention should come without my having to ask.
- **beauty:** Your wish to share ordinary moments with your husband is already a tender part of your love.
- **wisdom:** Love is unconditional, not transactional. Joy arises in meaningful relationships.
- **truth:** Your wish for closeness is love already; it can reach him as an invitation to share ordinary moments, not only as anger at the phone.
- **joy:** Sharing a cup of tea together with your phones set aside.
- **hook:** Your wish to share ordinary moments with your husband is a tender part of your love; his phone need not become the measure of that love.
- **expanded:** The phone has become tied to the closeness you hope to share, but your wish for togetherness is already an expression of love. He may not realise how much this affects you; a warm, specific invitation may help him see the kind of moment you miss and would cherish together.
- **practise:** At a calm moment, tell him you miss feeling connected and invite him to share tea for fifteen minutes with both phones aside. If he brushes it aside again, calmly say that shared time matters to you and suggest agreeing on a time together.
- **closing:** Let your love invite a moment of closeness.

### retired

- **belief:** Worth means being needed through work.
- **beauty:** Retirement has opened unclaimed hours that can become yours to shape.
- **wisdom:** Love is unconditional, unchanging and permanent. Joy arises in discovering potential and meaningful relationships.
- **truth:** 1. Retirement can leave a painful gap when work once gave your days structure and purpose.
2. Your worth was never created by being needed at work; it is already yours.
3. These open hours can become a place where new interests and chosen bonds take root.
Chosen: Work may have ended, but your capacity for connection, care, and discovery can keep unfolding in freely chosen ways.
- **joy:** A warm conversation and the pleasure of discovering one activity you might enjoy.
- **hook:** Retirement has opened hours that belong to you. Your worth was never made by being needed at work; these hours can hold new connections and discoveries.
- **expanded:** A work role can end while your capacity for connection, care, and discovery keeps unfolding. Perhaps someone in your life would welcome your company, or a new interest may draw you toward people. Try letting one small, chosen connection bring warmth to the week.
- **practise:** This week, choose one small recurring point of connection—a class, local group, visit, or call—and give it a try. Notice what feels enlivening, without needing it to become a new job.
- **closing:** Your capacity to connect is still unfolding.

## luna62 (average $0.0017 a card)

### child

- **belief:** Love means giving my child enough attention that he stops asking for more.
- **beauty:** Your child keeps turning toward you; your presence is where he seeks closeness.
- **wisdom:** Love is unconditional, unchanging and permanent. Joy arises in meaningful relationships.
- **truth:** 1. It is exhausting when your child keeps seeking you and only stops after you shout. 2. His repeated bids may be his way of returning to the person he most wants to share life with, not proof you have failed to give enough. 3. The pause after a shout may end the moment without giving either of you the closeness you were hoping for. Chosen: His repeated bids may be his way of returning to the person he most wants to share life with, not proof you have failed to give enough.
- **joy:** Enjoying one small, fully present moment with him, without asking it to be enough for the whole day.
- **hook:** Your child keeps turning toward you; he may be reaching for the person he most wants close. His repeated asking need not mean you have failed to give enough.
- **expanded:** His repeated bids may be his way of returning to the person he most wants to share life with, not proof that you have failed to give enough. A shout may stop the moment, but a warm, clear rhythm can help closeness feel steady—and give you both something good to look forward to.
- **practise:** Choose a small, predictable time for just the two of you. When it ends, warmly name what comes next: “I loved playing with you. Now I’ll finish this, and we’ll have our next time later.” If you shout, repair: “I’m sorry I shouted. I love being with you.”
- **closing:** Let closeness grow in small, clear moments.

### child

- **belief:** Love means giving enough attention that my child never asks for more.
- **beauty:** Your child keeps turning toward you; that repeated reaching is a living thread between you.
- **wisdom:** Love is nurturing and supportive. Love includes you and your child equally.
- **truth:** 1. It can be exhausting when your child keeps seeking attention, and shouting is not how you want to connect. 2. Your child's repeated bids may be a wish to return to closeness, not a measure of whether your love is enough. 3. A small, steady moment of focused time can become a warm place you both look forward to. Chosen: Your child's repeated bids may be a wish to return to closeness, not a measure of whether your love is enough.
- **joy:** Enjoying one small, child-led moment of play or conversation together.
- **hook:** Your child keeps turning toward you; that reaching is a living thread between you, not proof that you must give attention until no more is asked.
- **expanded:** Your child's repeated bids may be a wish to return to the closeness he enjoys with you, not a test of whether your love is enough. Children are still learning to wait and shift attention. A steady little ritual can give you both something warm to look forward to.
- **practise:** If you shouted, repair simply: “I’m sorry I shouted. I love being with you.” Set a small daily pocket of child-led time. Use a timer, then calmly say what you’re doing next and when you’ll reconnect.
- **closing:** Let closeness be a ritual, not a test.

### phone

- **belief:** Love means my husband must put his phone away before we can feel close.
- **beauty:** You value the shared time you hope to enjoy with your husband at home.
- **wisdom:** Love includes oneself and others equally. Joy can arise through meaningful relationships.
- **truth:** 1. You have asked for less phone time at home, and you feel frustrated that nothing changes.
2. The phone has become the face of a deeper wish: to share attention and feel together at home.
3. A clear invitation to one shared ritual may open a moment of connection without pretending the phone use does not bother you.
Chosen: The phone has become the face of a deeper wish: to share attention and feel together at home.
- **joy:** A small moment of shared attention to enjoy together.
- **hook:** The phone may be in his hand, but the heart of this is your wish to share the ordinary warmth of home with your husband.
- **expanded:** Your wish for shared attention can become an invitation to create a small ritual together, rather than another request to stop. He may use his phone to unwind, while you hope to connect at home. A calm talk could open space for a simple moment together to enjoy.
- **practise:** At a calm moment, say, “I miss sharing your attention at home. I’d love us to have dinner phone-free a few nights a week.” Suggest one simple thing to enjoy together. If this keeps happening, speak honestly about how it affects you.
- **closing:** Invite the warmth you miss.

### phone

- **belief:** Love means I must keep asking until he puts his phone away.
- **beauty:** Your attention still turns toward the life you share at home.
- **wisdom:** Love dissolves negativity by recontextualising it rather than attacking it. Joy arises in meaningful relationships.
- **truth:** You can invite a shared moment without making his phone the measure of his love.
- **joy:** A small phone-free moment together, doing something you both enjoy.
- **hook:** Your attention still turns toward the life you share at home. You can invite closeness without making each time he picks up his phone a measure of love.
- **expanded:** You can invite a shared moment without making his phone the measure of his love. It may be his way of unwinding, while you are longing for togetherness. That difference can become a gentle opening: time at home to enjoy one another, not just a repeated argument about a screen.
- **practise:** At a calm moment, say you miss sharing his attention and invite one small phone-free time—dinner or a short walk—doing something you both enjoy. If he declines, talk later about what could feel workable for both.
- **closing:** Invite closeness without turning the phone into a verdict.

### retired

- **belief:** Worth means being needed every day.
- **beauty:** Retirement has given you unclaimed hours that can belong to you, not only to a job.
- **wisdom:** Love includes oneself and others equally. Joy explores new possibilities.
- **truth:** Your days need not prove your usefulness; they can become a place where you meet life for its own sake.
- **joy:** Giving one small, pleasant thing your attention, simply for the joy of it.
- **hook:** Retirement has left you with hours no longer claimed by work. They may feel empty, yet they can become yours—not to prove your worth, but to meet life anew.
- **expanded:** Your days need not prove your usefulness; they can become a place where you meet life for its own sake. Retirement may also open space for small pleasures and new companionship, if you welcome them. There is no need to fill every hour; let one good moment matter.
- **practise:** Tomorrow, choose one small pleasure to give your attention to—a walk, music, a book, or learning something new. Let it be enjoyable, not productive. If the quiet feels lighter with company, invite someone for tea or join a familiar group.
- **closing:** Your days can belong to life, not proof.

### retired

- **belief:** Worth means being useful every day.
- **beauty:** The open hours that feel empty are also yours to shape around what you enjoy.
- **wisdom:** Love is unconditional and does not depend on usefulness. Joy can grow through exploring new possibilities.
- **truth:** 1. Retirement can feel painful when familiar roles and routines change.
2. The empty hours are not proof that your life is empty; they are space you can slowly shape.
3. A working role was one way to meet the world; new joys may grow through what you choose to explore and share.
Chosen: Your working role has changed, but life is still offering places for your curiosity and joy to meet it.
- **joy:** Enjoying one small pleasure you choose for its own sake, such as music, a walk, or a shared visit.
- **hook:** Retirement has left long, quiet hours, but those hours are not proof that your life is empty. They are space you can slowly shape around what brings you alive.
- **expanded:** Your job was one place where your time and abilities met the world; now they may find new paths. You don't have to fill every hour or discover a grand purpose at once. A small pleasure, shared interest, or kindness can make a day feel lived in again.
- **practise:** Tomorrow, choose one small pleasure—a walk, music, tending a plant, or a visit—and give it an unhurried place in the day. If it feels good, let it become a gentle rhythm, not a new duty.
- **closing:** Let your days grow around what brings you alive.

## luna62control (average $0.0011 a card)

### house

- **belief:** Worth means having what others are praised for.
- **beauty:** Your sister’s new home has given your family a moment of shared happiness.
- **wisdom:** Love is unconditional, not transactional. Joy can arise through another person’s happiness.
- **truth:** 1. Your sister’s success does not make you less worthy.
2. Her house can be celebrated without turning it into a measure of your life.
3. Her happiness is not using up the happiness available to you.
Chosen: Her house can be celebrated without turning it into a measure of your life.
- **joy:** Enjoy hearing which part of the house your sister loves most.
- **hook:** Your sister’s new house can be a joy in your family, not a scorecard for your life. Let her happiness be something you can share, too.
- **expanded:** Her new home can be celebrated without becoming a measure of your worth. The praise may simply be your family sharing her happiness. You can let one thing she loves about the house delight you, while also honoring the hopes that are yours.
- **practise:** When you next speak with her, ask which part of the house she loves most and enjoy seeing it through her eyes. Later, name one hope of your own without comparing timelines.
- **closing:** Her home is not your measure.

### sickness

- **belief:** Discipline means never missing a day.
- **beauty:** Your wish to practise is still here after each two-week pause.
- **wisdom:** Love includes oneself and is nurturing and supportive. Joy can arise through exploring new possibilities.
- **truth:** 1. Sickness can interrupt your practice, and restarting can feel hard.
2. Your practice can pause without disappearing; the wish to return is still here.
3. After sickness, your practice can find a gentler rhythm instead of trying to copy the old one.
Chosen: After sickness, your practice can find a gentler rhythm instead of trying to copy the old one.
- **joy:** Enjoying a small, gentle version of your practice when you feel well enough.
- **hook:** Your practice is not erased by two weeks away; the wish that brings you back is still yours, and it can meet your body with gentleness.
- **expanded:** After sickness, your practice can find a gentler rhythm instead of trying to copy the old one. A small, pleasant step may help you reconnect while your body regains strength; there can be quiet satisfaction in enjoying that beginning, without demanding momentum all at once.
- **practise:** When you feel well enough, try the smallest enjoyable version of your practice for a few minutes, and let that count as a return. Build up slowly rather than chasing the old pace. If the sickness keeps recurring or lasts, check in with a healthcare professional.
- **closing:** A pause does not erase your practice.

## terra62 (average $0.0111 a card)

### child

- **belief:** Love means giving my child attention until he is satisfied.
- **beauty:** Your child keeps seeking your attention, giving you moments of closeness to share.
- **wisdom:** Love includes oneself and others equally. Joy can be found in meaningful moments together.
- **truth:** 1. It is tiring when your child keeps asking for attention and gentle words do not seem to help. 2. His requests can be an invitation to share small moments, not a measure of whether you have given enough love. 3. Time apart and time together can form a rhythm in which you both enjoy returning to each other. Chosen: His requests can be an invitation to share small moments, not a measure of whether you have given enough love.
- **joy:** Enjoying a few unhurried minutes together before returning to your work.
- **hook:** Your child keeps coming to you for attention; there may be joy for him in being close to you. You can cherish that closeness without being available every moment.
- **expanded:** His requests can be an invitation to share small moments, not a test of how much love you can give. It is tiring when gentle words don't seem to work. A familiar rhythm of connection and pauses may help you both enjoy being together.
- **practise:** When calm, say, “I'm sorry I shouted.” Enjoy a few minutes together, then say, “I'll work until the timer rings, then we'll reconnect.” Keep the wait short and offer an age-suitable activity nearby. If anger rises, pause and breathe.
- **closing:** Let your time together be enjoyed, not measured.

### phone

- **belief:** Love means choosing me over the phone.
- **beauty:** You have the wish to share more time with your husband.
- **wisdom:** Love is nurturing and supportive. Joy can arise through meaningful relationships.
- **truth:** 1. It is understandable to feel frustrated when your requests go unheard. 2. The time you want together is a chance to enjoy each other, not a prize for putting a phone away. 3. An invitation to a small shared moment can offer another way towards the company you miss. Chosen: The time you want together is a chance to enjoy each other, not a prize for putting a phone away.
- **joy:** Enjoying a quiet cup of tea together, if he is willing.
- **hook:** Your anger points to something precious: you want to share your life with your husband. You can invite that closeness without making his phone the whole story.
- **expanded:** Time together is a chance to enjoy each other, not a prize for putting a phone away. You have told him before, so it makes sense that you feel frustrated. A small, shared ritual may make room for the companionship you miss.
- **practise:** At a calm moment, tell him, “I miss spending time with you. I’d love a phone-free cup of tea together tonight.” If he agrees, let those minutes be for enjoying each other’s company.
- **closing:** Make room for the company you cherish.

### retired

- **belief:** Worth means being needed by others.
- **beauty:** Retirement has opened some hours that can be yours to shape.
- **wisdom:** Love is unconditional, not something earned by being useful. Joy can arise through exploring new possibilities.
- **truth:** 1. It is understandable to feel lost when retirement changes the shape of your days. 2. A day can hold something worth enjoying even when nobody asks anything of you. 3. Time once given to work may now offer room to discover what draws you, without having to be useful to anyone. Chosen: Time once given to work may now offer room to discover what draws you, without having to be useful to anyone.
- **joy:** Enjoying a shared activity that interests you, simply for the companionship.
- **hook:** Retirement has opened hours that can be yours to shape. You don't have to be needed to fill them with something good, even if they feel empty today.
- **expanded:** Time once given to work may now offer room to discover what draws you, without having to be useful to anyone. Those long, empty days can hurt, and finding your way may take time. A shared activity may bring companionship and something to look forward to.
- **practise:** This week, try a free library event or another gathering that interests you, and stay as long as you wish. If the emptiness continues, tell someone you trust or speak with a health professional; you don't have to carry it alone.
- **closing:** Your days can hold joy beyond being needed.

# Two steps: find the new sight, then write the card

Prompts `test/two_step/find.md` and `write.md`, script `test/two_step.py`, effort high. Step 1 gives five ways to see the problem and chooses an unexpected one. Step 2 sees only the chosen sight, its goodness and the act. All 24 examples show the sight before the card. The "first try" and "sight" lines, and the nine added examples, are the project's words.

Blind marks, 0 to 10: closeness to the client / new way of seeing. One Sonnet grader per question.

| Version | Child | Phone | Retired | Average |
| --- | --- | --- | --- | --- |
| luna60high | 3/2, 4/3 | 4/3, 4/3 | 4/3, 3.5/3 | 3.8 / 2.8 |
| sonnet51 | 7/7 | 6/5 | 5/5 | 6.0 / 5.7 |
| terra62 | 3/2 | 4/2 | 2/1 | 3.0 / 1.7 |
| two_luna | 6/5, 2/3 | 3/3, 3/3 | 4/4, 6/7 | 4.0 / 4.2 |
| CLIENT | 7/5 | none | none | 7.0 / 5.0 |
| two_terra | 4/4, 4/4 | 2/1, 3/2 | 2/2, 3/3 | 3.0 / 2.7 |

Faults seen: Terra left the hidden first try blank in most cards, so self-correction did not run there. Terra's step 1 brought "your wish still matters" into two phone ideas, and step 2 repeated it. One Luna child card has a broken nine-word action.

## two_terra (average $0.0119 and 31 seconds a card)

### child

- idea 1: You are tired, and both your need for space and your child's need for attention matter.
- idea 2: He keeps reaching toward you; he may be looking for connection, not judging how much you have given.
- idea 3: Moving from time together to time apart may be a skill he is still learning, not a refusal to care about your words.
- idea 4: The moments you shared are real moments together, even when another request follows.
- idea 5: Each request shows him taking the initiative to reach out to someone in his world, even if the timing is difficult.
- **chosen:** 2 — His repeated reaching can be seen as a bid for connection rather than a verdict on the time already given; this does not depend on him changing.
- **sight:** You see requests that say your time is never enough. Love sees a child who keeps reaching for you, perhaps seeking connection rather than counting what you give.
- **goodness:** Your child continues to reach out to you for attention and connection.
- **act:** Say, “I’m sorry I shouted,” and offer a hug or a quiet moment together, letting him come close in his own time.
- **first_try:** Not provided.
- **why_short:** Not provided.
- **hook:** The requests that leave you feeling your time is never enough are also your child reaching for you, again and again. There is something precious in his reaching.
- **expanded:** He may be seeking the warmth of being close to you, rather than counting the time you have given. When he comes again, you can see not just another request, but your child still reaching for a moment with you.
- **practise:** When things are calm, you might say, “I’m sorry I shouted. Would you like a hug, or a quiet moment together?” Let him come close in his own time.
- **closing:** His reaching can be a doorway to closeness.

### child

- idea 1: Both your need for space and his wish for attention matter; shouting can be repaired.
- idea 2: He keeps finding a way to reach for connection, even if he may not yet have words for what he needs.
- idea 3: He may still be learning how to move from being together to being apart; that learning can take time.
- idea 4: The moments he asks for are opportunities to discover what he particularly loves sharing with you, without needing to give every moment.
- idea 5: His return may be an invitation to find a little closeness that can exist alongside your need for space.
- **chosen:** 2 — It sees his repeated requests as a way of reaching for connection, without requiring either of you to change first.
- **sight:** You see requests that never seem to end. Love sees a child finding his way to reach for connection, even when he may not have words for what he needs.
- **goodness:** His repeated reaching shows a wish to be close to you; your own need for space matters too.
- **act:** Say, “I’m sorry I shouted.” When he is ready, ask what he most enjoys doing together, and enjoy hearing his answer.
- **first_try:** Not provided.
- **why_short:** Not provided.
- **hook:** What feels like a never-ending request for attention may be your child’s way of reaching for closeness, even when he has no words for what he needs.
- **expanded:** Your need for space matters too. Even when his requests are hard to hear, you can notice that he keeps turning toward you. There is something tender in a child wanting to be close to you.
- **practise:** When things are calm, say, “I’m sorry I shouted.” When he is ready, ask, “What do you most enjoy doing with me?” Enjoy hearing his answer.
- **closing:** See the closeness in his reaching.

### phone

- idea 1: My wish for his attention matters, and I can express it without dismissing my hurt.
- idea 2: The same phone may hold things he finds interesting or enjoyable; my wish for his attention still matters.
- idea 3: It may also connect him with other people who matter to him.
- idea 4: The phone is only one part of the person beside me, not the whole of him.
- idea 5: Being in the same room is a chance to notice each other, even though physical presence is not the same as the attention I want.
- **chosen:** 2 — It looks anew at the phone itself, without requiring him to change or dismissing her wish to be heard.
- **sight:** You see a phone taking your husband away. Love sees that it may also hold things he enjoys; your wish for his attention still matters.
- **goodness:** The phone may be a place where he finds something interesting or enjoyable.
- **act:** If it feels natural, ask whether he would like to show you something he enjoys on his phone.
- **first_try:** Not included.
- **why_short:** Not included.
- **hook:** The phone that feels like it takes your husband away may also hold things he enjoys. Your wish for his attention matters, and his enjoyment matters too.
- **expanded:** Your longing for time with him is real. If there is something he enjoys on his phone, it could be a small part of his day you get to know, too. Curiosity can make room for both your wishes.
- **practise:** The next time he is on his phone, if it feels natural, ask, “Would you like to show me something you enjoy on there?” You might look at it together for a moment.
- **closing:** His phone may hold something to share.

### phone

- idea 1: It makes sense to miss his attention; your wish for time together matters.
- idea 2: It may also be a window into the things that draw his interest, if he wants to share them.
- idea 3: You still share a space, even if being in the same room is not the same as the connection you miss.
- idea 4: It may also connect him with people and parts of life beyond the house.
- idea 5: The same screen can hold something that might be enjoyed together, if you both wish.
- **chosen:** 2 — It finds a possible doorway to knowing him in the very object that feels like a barrier, without requiring him to change.
- **sight:** You see a phone between you. Love sees a possible window into what interests your husband.
- **goodness:** The phone may hold things he finds interesting that he could choose to share.
- **act:** If it feels right, ask what he has been enjoying on his phone and listen with curiosity; you can still tell him you miss time together.
- **first_try:** —
- **why_short:** —
- **hook:** The phone that feels like a wall between you may also hold something your husband enjoys, and that you could enjoy discovering together, if he wishes.
- **expanded:** What catches his interest may be something you have never seen. A story, a song or an idea on that screen could offer you a glimpse of his world. You can be curious about it while still missing time together.
- **practise:** When it feels right, you could ask, “What have you been enjoying on your phone lately?” Listen with curiosity. You might also say, “I miss spending time together.”
- **closing:** A phone can be a window, too.

### retired

- idea 1: Your feelings matter, and your worth does not depend on being needed.
- idea 2: Hours no longer claimed by work can hold companionship chosen for pleasure, not obligation.
- idea 3: Unclaimed time makes room to discover what interests you now, without having to make it useful.
- idea 4: Those years have left you with experiences and stories that can be enjoyed and shared, even when no one needs advice.
- idea 5: A day with fewer demands can offer room to notice and enjoy the life around you at your own pace.
- **chosen:** 2 — It turns being unneeded toward freely chosen company, without requiring anyone to change.
- **sight:** You see long days in which nobody needs you. Love sees time no longer claimed by work, with room for company enjoyed for its own sake.
- **goodness:** The hours retirement has opened can hold connection without the demand to be useful.
- **act:** Visit a gathering that interests you, if you feel drawn to it, and enjoy a conversation simply for the pleasure of meeting someone.
- **first_try:** Retirement has given you time to enjoy people without needing to be useful.
- **why_short:** It has not yet shown how the long hours can make room for company enjoyed for its own sake.
- **hook:** The long hours retirement has opened can hold a different kind of company: being with someone simply because you enjoy each other, not because you are needed.
- **expanded:** You do not have to fill every hour or have something to offer. A conversation can be a place where two people simply enjoy meeting. Someone you meet may welcome that time together, just as it is.
- **practise:** If you feel drawn to it, visit a gathering that interests you. Say hello to someone and enjoy a conversation, with nothing you need to do for them.
- **closing:** Let these open hours hold unhurried company.

### retired

- idea 1: Their sense of loss deserves kindness; their worth does not depend on being needed.
- idea 2: Those hours are no longer claimed by work and can hold an interest for its own sake, not because it is useful.
- idea 3: A day without the demands of work may leave room to notice small pleasures that a busy day could pass by.
- idea 4: A conversation can be a place for shared enjoyment, not only a response to someone's need.
- idea 5: Each unfilled day can leave room for an unexpected discovery, without demanding that they know in advance what it will be.
- **chosen:** 2 — It finds possibility in the actual hours work once occupied, without requiring anyone else to change.
- **sight:** You see empty hours now that you have retired. Love sees hours no longer claimed by work, with room for something you enjoy simply because you enjoy it.
- **goodness:** The time that feels empty can hold an interest without requiring it to be useful to anyone.
- **act:** Let yourself explore something that catches your interest, just for the pleasure of discovering it.
- **first_try:** Not provided
- **why_short:** Not provided
- **hook:** The hours that feel empty are also hours that belong to you now, with room for something you enjoy simply because you enjoy it, not because anyone needs it.
- **expanded:** After retirement, it can feel strange to have time with no task waiting for you. An interest does not have to help anyone or lead anywhere. Your pleasure in discovering it is reason enough to give it time.
- **practise:** Tomorrow, choose something that catches your interest—a book, a song, or a new skill. Spend a few minutes exploring it, with nothing to show for it but the pleasure of discovering.
- **closing:** Your enjoyment is reason enough.

## two_luna (average $0.0024 and 24 seconds a card)

### child

- idea 1: A kind friend sees how tiring that can be and reminds you that you also need room to finish things.
- idea 2: Love sees a child bringing you little pieces of their world, hoping you will look with them.
- idea 3: Love sees a child who may still be learning that your closeness remains even when your attention has to move elsewhere.
- idea 4: Love sees that a clear limit matters; it can be warm and firm without becoming loud.
- idea 5: Love sees that being together can also mean letting him join you in an ordinary task, not only stopping everything for him.
- **chosen:** 3 — It offers a fresh way to understand the repeated bids without assuming his motive, and remains true even when you need to say “not now.”
- **sight:** You see a child who keeps asking for more attention. Love sees a child who may still be learning that your closeness remains when your attention moves elsewhere.
- **goodness:** His repeated bids show that he keeps turning toward you to share his world; your clear, loving presence can help him feel connected without requiring you to be endlessly available.
- **act:** When things are calm, say simply, “I’m sorry I shouted.” Invite him to show you one thing he wanted you to notice, then kindly say when you need to return to what you were doing, and let him come close in his own time.
- **first_try:** Your child may keep reaching for you because he is still learning that your closeness remains when your attention moves elsewhere.
- **why_short:** It names his wish for closeness, but not yet the reassurance that your attention can pause without your love disappearing, or the parent's repair after shouting.
- **hook:** Your child may keep reaching for you because he is learning that your closeness remains even when your attention turns elsewhere. Love can stay near as you finish a task.
- **expanded:** Each time he turns to you, he is bringing you a piece of his world. When things are calm, your clear, loving presence may help him feel connected, even while you need to return to what you were doing.
- **practise:** “Sorry I shouted; show me, then I’ll finish this.”
- **closing:** Your attention can pause; your love stays near.

### child

- idea 1: You see a child who keeps seeking your attention. Love sees a child still bringing his wish for closeness to you; he may need to feel you with him before he can take in your words.
- idea 2: His repeated bids may be less about ignoring you and more about trying to feel connected first.
- idea 3: That persistence may hold trust and a strong wish to be near you, not a verdict that you have failed.
- idea 4: Even when the timing is hard, his reaching may be an offering of closeness.
- idea 5: The moment can hold both your care for him and your honest need to finish what you are doing.
- **chosen:** 2 — It reframes his difficulty taking in soft words as a possible bid to feel connected first, without blaming either of you or depending on him changing.
- **sight:** You see a child who keeps seeking your attention. Love sees a child still bringing his wish for closeness to you; he may need to feel you with him before he can take in your words.
- **goodness:** His repeated reaching may carry trust and a strong wish to be close to you.
- **act:** When he comes to you, meet his eyes and name his wish to be with you. Then tell him simply what you need to finish and that you will come back to him—and follow through.
- **first_try:** His repeated calls for your attention may feel endless, yet they show a child who still trusts you with his wish to be close to you.
- **why_short:** Already reflected in the card.
- **hook:** His repeated calls for your attention may feel endless, yet they show a child who still trusts you with his wish to be close to you.
- **expanded:** He keeps bringing that wish to you because your closeness matters to him. When he feels you have seen him, he may be more ready to hear that you need to finish something. Your attention is not measured by giving every moment; your steady return helps him feel your bond.
- **practise:** Next time he comes, meet his eyes and say, “You want to be with me. I see you.” Then say, “I need to finish this. I’ll come find you when I’m done.” Return when you said you would.
- **closing:** Let your attention begin with seeing him.

### phone

- idea 1: Love sees that wanting his presence matters to you, and invites an honest conversation about it.
- idea 2: The screen may hold a glimpse of a part of his world you haven't met yet.
- idea 3: The phone can carry care across distance, even while he is sitting beside you.
- idea 4: A screen can become a place to share delight, not only a place to disappear into.
- idea 5: That longing points toward something precious: a home where attention and shared moments can be enjoyed.
- **chosen:** Idea 2: it turns the phone from a rival into a possible glimpse of his particular world, without assuming what is on it or requiring him to change.
- **sight:** You see a screen between you. Love sees a small window into the people, ideas or interests that may be drawing him—and a chance to meet more of his world.
- **goodness:** The phone may carry connections and interests that matter to him; there may be more to his attention than the screen itself.
- **act:** Ask what has caught his attention, and let him show you one thing he enjoys.
- **first_try:** The phone in his hand may be more than a screen between you; it may be a small window into what draws him.
- **why_short:** It needs to make curiosity feel like a warm, simple way to meet his world.
- **hook:** The phone in his hand may be more than a screen between you; it may be a small window into the people, ideas, or interests that draw him.
- **expanded:** There may be people, ideas, or interests he cares about on the other side of that screen. Asking about one lets you meet a little more of his world, not just look at the phone he is holding. He may feel glad to share what catches his attention.
- **practise:** Next time he is looking at his phone, ask, “What’s caught your attention?” Let him show you one thing he enjoys, and meet it with curious eyes.
- **closing:** Let his screen become a window into his world.

### phone

- idea 1: Love sees a need for closeness that deserves to be spoken plainly.
- idea 2: Love sees it as a window into a part of his world you haven’t met yet.
- idea 3: Love sees a tool that may be carrying his care or attention to people beyond the room.
- idea 4: Love sees a small screen full of ideas, skills and stories that may be opening new worlds to him.
- idea 5: Love sees a habit that may have its own pull, not the whole measure of who he is or what home means to him.
- **chosen:** 2 — It turns the phone from a rival into a glimpse of his world, without requiring him to change first.
- **sight:** You see his phone as a wall between you. Love sees it as a window into a part of his world you haven’t met yet.
- **goodness:** His attention may be caught by people, ideas or interests that matter to him; there is more to him than the screen that angers you.
- **act:** Ask him what has caught his attention lately, and enjoy learning one thing about the world he sees there.
- **first_try:** His phone may be a window into his world, not only a wall between you.
- **why_short:** It has not yet shown what curiosity could help you discover.
- **hook:** The phone that looks like a wall between you may also be a window into a part of your husband's world you have not met yet.
- **expanded:** His attention may be held by people, ideas or interests that matter to him; the screen cannot show you all of him. Asking what he sees may help him feel that you are curious about his world, and let you meet a side of him you have not known.
- **practise:** At a calm moment, ask, “What’s caught your attention lately?” Listen as he shares, and enjoy learning one thing about the people, ideas or interests he sees there.
- **closing:** Look beyond the screen; meet his world.

### retired

- idea 1: You see nobody needing you now. Love sees people who may be carrying strengths they learned alongside you.
- idea 2: You see days no longer claimed by work. Love sees unhurried hours where a meeting can be chosen simply for the joy of it.
- idea 3: You see people who no longer need your help. Love sees how your care may have helped them grow into their own strength.
- idea 4: You see nobody needing you now. Love sees that people can be dear without depending on you; your presence can matter beyond being useful.
- idea 5: You see empty hours. Love sees the quiet itself making room for a conversation, a familiar place, or a new delight.
- **chosen:** 4 — It shifts from being needed to sharing connection without a task, and remains true even if nobody's circumstances change.
- **sight:** You see nobody needing you now. Love sees that people can be dear without depending on you; your presence can matter beyond being useful.
- **goodness:** A person can be precious without needing anything from you, and your presence can be a gift beyond what you do.
- **act:** Reach out to one person and share a little time, with no problem to solve—just enjoy who they are and let them know something of you.
- **first_try:** See hook below.
- **why_short:** Not included.
- **hook:** Retirement may have changed how people rely on you, but it has not made your presence less precious; you can matter simply by sharing life with someone.
- **expanded:** Being needed for a task is one way to belong, but it is not the only one. Someone may value your stories, your listening, or the quiet pleasure of sitting together. Your presence can make time feel warmer, even when there is nothing to fix.
- **practise:** This week, call one person and say, “I’d love to spend a little time with you—no errands or problems to sort, just a chat.” Share one small thing from your day, and enjoy hearing theirs.
- **closing:** Your presence is more than what you do.

### retired

- idea 1: Love sees a painful change of rhythm; your worth was never measured only by how much others needed you.
- idea 2: Love sees time no longer claimed by work, with room for a part of you that may not have had much space before.
- idea 3: Love sees that people you helped may be standing more firmly on their own—and what you gave can still live in them.
- idea 4: Love sees room for companionship chosen freely, where another person's life can meet yours beyond duties.
- idea 5: Love sees experience that can become a gift when someone is ready to receive it, not a service you must keep proving.
- **chosen:** 3 — It turns the painful absence of being needed into a possible sign that what the person gave continues in others, without making their worth depend on being useful now.
- **sight:** You see nobody needing you now. Love sees that people you helped may be standing on their own—and what you gave can still live in them.
- **goodness:** What you gave may keep helping people even when they no longer need to ask you for help.
- **act:** Share a memory or skill with someone who welcomes it, and enjoy seeing what they make of it.
- **first_try:** You may not be asked for help now, but what you taught can still help people.
- **why_short:** It does not yet show that what you gave is still living in the people you helped.
- **hook:** The people who no longer need to ask you may be standing on their own because of what you gave; your care is still living in them.
- **expanded:** The help you gave did not vanish when the asking stopped. A skill you shared, or a steady hand at the right time, may now be part of how someone meets their own day. What you offered may keep moving through them.
- **practise:** When someone welcomes it, share a memory or skill, then enjoy seeing what they make of it.
- **closing:** What you gave is still alive in them.

# Luna with two steps, rounds 2 to 4

Benchmark: the client's own cards for child, politics, team and guilt were hidden among Luna's. For politics, team and guilt the example was removed from the prompt, and the client's answer was removed from the grader's reference. Phone and retired have no client card.

- Round 2 (`test/two_step_r2`): Luna marks its own five ideas in code-checked fields, looks past objects to people, and cannot leave the self-check blank.
- Round 3 (`test/two_step_r3`): step 1 rebuilt around the pattern in the client's 15 cards (belief, beauty, turn, truth). The nine added examples were left out.
- Round 4 (`test/two_step`): the full safety section moved word for word into its own first call.

Marks are closeness / new sight, 0 to 10, one Sonnet grader per question.

| Version | Child | Phone | Retired | Politics | Team | Guilt | Average |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CLIENT | 6/4, 6/4 | none | none | 5/4, 6/4 | 5/3, 5/4 | 7/6, 8/7 | 6.0 / 4.5 |
| round 1 | 5/4, 3/4 | 3.5/3, 3/2.5 | 5/6, 4.5/4 | none | none | none | 4.0 / 3.9 |
| round 2 | 4/3, 2/1 | 4/3, 3.5/3 | 3/2 | 4/4 | 3/2, 2.5/2 | 4/5 | 3.3 / 2.8 |
| round 3 | 3.5/2, 3.5/2 | 4/3, 3/2 | 3/2, 1/1 | 4/2, 1/0 | 3/3, 2/2 | 3/3, 3/2 | 2.8 / 2.0 |
| round 4 | 4.5/2.5, 2.5/1.5 | 5/2, 2/1 | 3/2, 2/1 | 4/2.5, 3/1.5 | 4/3, 3/2 | 3/3, 3/3 | 3.2 / 2.1 |

Luna's best card on each of the client's four questions averages 4.2, against 6.0 for the client. So even a perfect picker over these cards would not close the gap.

Conclusion: the benchmark was not reached. Changes to the prompt moved the marks up and down without a steady gain. Ordinary messages ("nobody needs me", "nature of my life", "unable to survive") often went to the safety route; that rule was not loosened.

## r2_main ($0.0026 and 32 seconds a card)

### child (two steps)

- **first_try:** Your child keeps asking for your attention because he wants to be close to you.
- **why_short:** It names his wish, but not how love stays warm when you need to pause.
- **hook:** A loving bond can stay warm through a kind “not now”; you can give your child full attention when you’re available without being there every moment.
- **expanded:** He keeps turning to you for connection. You can welcome what he wants to share without being available every moment. He may feel your love in the full attention you give, and in the warm, clear words you use when you need to pause.
- **practise:** Choose one thing he wants to show you and enjoy it with your full attention. When you need to stop, say warmly, “I love being with you. I can’t give attention right now; I’ll come back to this after I finish ___,” and keep that limit.
- **closing:** A warm “not now” can still hold love.

### child (two steps)

- **first_try:** Your child may seem to hear you only when you shout.
- **why_short:** It names the frustration, but not how steady follow-through makes your gentle words real limits.
- **hook:** Your child may seem to hear you only when you shout, but he is still learning that your gentle words become real limits when you follow through.
- **expanded:** Each time he reaches for you, your steady presence can help him learn that your calm words are real limits. He may feel cared for even when you cannot give more attention right then; your clear words and actions can belong together.
- **practise:** When he asks again, come close and say, “I can give you my full attention for five minutes now; then I need to return to what I’m doing.” Keep that limit calmly, without shouting.
- **closing:** A calm limit can still be real.

### phone (two steps)

- **first_try:** His phone may be holding more than a habit; it may be a window into a part of his life you have not seen.
- **why_short:** It hints at curiosity but does not yet show the unseen part of him as warmly.
- **hook:** His phone may look like a wall between you, yet it could be a window into a part of his life you haven't met yet.
- **expanded:** What looks like one irritating habit may hold interests, thoughts or moments from his day that you have not heard about. Asking with real interest lets you meet the person behind the screen, one detail at a time.
- **practise:** When a moment feels open, ask, “What’s been catching your attention on your phone?” Then listen with interest, letting him show you a little of that unseen world.
- **closing:** Look beyond the screen; meet the person.

### phone (two steps)

- **first_try:** His phone may be a window into the parts of his world you have not met yet.
- **why_short:** It names curiosity, but not how inviting him to share can help you meet more of him.
- **hook:** The phone in his hand may be a window into what matters to him, and a way to meet more of the whole person you love.
- **expanded:** There may be people, interests or responsibilities on the other side of that screen that are part of his world. Curiosity can bring you closer to that world, not by guessing what it means to him, but by letting him share what has caught his attention.
- **practise:** When you feel ready, ask, “What’s caught your interest on your phone?” Then invite him: “Will you show me one thing you find worth sharing?” Let his answer introduce you to a little more of his world.
- **closing:** Meet the person beyond the screen.

### retired (two steps)

- **first_try:** Retirement may have ended the work that brought people to you, but it need not end the bonds built through those years.
- **why_short:** It names the ending, but does not yet show how connection can continue beyond the tasks.
- **hook:** Retirement may have ended the work that brought people to you, but it need not end the bonds built through those years; connection can continue beyond the tasks.
- **expanded:** The tasks may have brought you together, but they were not the whole of the connection. Someone from your working life may be glad to share an unhurried conversation, not because you have something to do for them, but because you enjoy being together.
- **practise:** Invite someone you enjoy from your working life: “Would you like to share tea or take a walk? I’d enjoy hearing how you are.” Go for their company, with nothing to fix or offer.
- **closing:** A bond can outlast the work that began it.

### retired (single prompt)


## r2_held ($0.0020 and 17 seconds a card)

### politics (two steps)

- **first_try:** Office politics can make trust feel risky, but it may also show what people care about and hope their work will mean.
- **why_short:** The sight names what politics reveals, but not yet the possibility of meeting the person beneath the maneuver.
- **hook:** Office politics may make trust feel risky, yet beneath each maneuver may be someone hoping their work matters and their contribution is seen by others.
- **expanded:** A colleague’s moves may point to what they fear losing, what they value, or how they hope their work will matter. When you notice the person beneath the maneuver, you can meet their contribution with care without needing to become part of the politics.
- **practise:** Choose one colleague whose work genuinely helps, and say, “I noticed the care you put into that. It made a difference.” Keep your own work needs and boundaries clear as you do.
- **closing:** Let care meet the person beneath the maneuver.

### politics (single prompt)


### team (two steps)

- **first_try:** Your team’s slower pace may hide reasons for caring that you have not yet discovered.
- **why_short:** It names the gap but not the possibility of finding a shared spark.
- **hook:** What looks like a team with no fire may be a team whose reasons for caring are different from yours—and discovering them can reveal where shared energy begins.
- **expanded:** Each person may want to grow in a way that feels meaningful to them, even if it does not look like your kind of drive. Their own hopes can hold the first spark for work you can care about together.
- **practise:** In your next conversation, ask each person, “What contribution would you feel proud to own?” Listen with curiosity, and let their answer—not your pace—show you where shared purpose might begin.
- **closing:** A shared spark begins with what matters to them.

### team (two steps)

- **first_try:** Your team may not share your fire, but love sees a chance to understand what makes each person want to grow.
- **why_short:** It still frames their pace as a gap to close, rather than a different measure of what matters.
- **hook:** Your team's different pace is not a lack to fix; it is a chance to lead by discovering what a worthwhile life and growth mean to them.
- **expanded:** Their idea of a good life may hold priorities you do not share, and that does not make it smaller. They may feel respected when you ask what matters to them and truly listen. Then you can lead alongside them, making room for their own reasons to grow.
- **practise:** At a calm moment, ask one teammate, “What kind of growth would feel meaningful to you?” Listen with interest, without steering them toward your own answer. Let their words show you what matters to them.
- **closing:** Lead by making room for their measure of growth.

### guilt (two steps)

- **first_try:** You are not failing at home; the men are bringing their care into the life you share.
- **why_short:** The sight has not yet let their care feel like something that enriches the whole home.
- **hook:** Your inability to do everything at home is not proof you are failing; the men stepping in are bringing their own care into the life you share.
- **expanded:** As the men step in, they may be discovering how much tenderness they can give. Their help is not proof that you have failed; it is their own care and capacity coming alive in the home you share.
- **practise:** Tell them, “I appreciate how you’ve stepped in this week; it means a lot to me.” Then let their care reach you without making it a debt.
- **closing:** Their care enriches the home you share.

### guilt (single prompt)


## r3_main ($0.0033 and 23 seconds a card)

### child (two steps)

- **first_try:** Your child wants your attention, but you cannot be available every moment.
- **why_short:** This names the freedom, but misses the love in your wish to be close.
- **hook:** Your child's repeated bids show how much being with you matters, and your wish to be close is real. Love can stay warm without being available every moment.
- **expanded:** Love is not measured by how long we are available; warm presence and a kind limit can belong together. You can care for your child and finish what you are doing. A promise to return lets love stay close while you meet your needs.
- **practise:** When things are calm, say, “I’m sorry I shouted. I love our time together. I can’t give you my attention right now, but I’ll come back when I’m done.” Then keep that promise and share a little time with him, giving him your full attention.
- **closing:** A loving limit keeps connection open.

### child (two steps)

- **first_try:** Your child’s wish for your attention shows how much he longs to be close to you.
- **why_short:** It sees the beauty, but not yet the freedom to set a warm limit.
- **hook:** Your frustration sits beside devotion: you want your child to feel loved. His bids show your closeness matters; the bond can stay strong when you cannot stop each time.
- **expanded:** Love is not measured by constant availability; children feel it in real presence and kind, steady limits. Give him a moment that is fully his, then say warmly when you’ll return to him. A boundary can protect your patience and closeness.
- **practise:** When he asks for you, pause for a few minutes of full attention. Then kindly say what you need to finish and when you’ll return; if you shout, say sorry and invite him close when he is ready.
- **closing:** Love can be present and still have limits.

### phone (two steps)

- **first_try:** You want to feel close to your husband and share his attention at home.
- **why_short:** It names the beauty, but not yet the freedom from making his phone a measure of your importance.
- **hook:** Your anger points to how much you long to feel close and share his attention. You can honor that longing without making his phone a measure of your importance.
- **expanded:** Love isn't proved by obedience; closeness grows through freely shared attention. Your need for connection matters. Tell him what you miss, then invite a phone-free moment you would both enjoy. His phone need not define your worth or all your time together.
- **practise:** At a calm moment, tell him what you miss about being together at home. Invite him to choose a small phone-free activity you would both enjoy, sharing your wish for closeness without turning it into a test of his love.
- **closing:** Closeness grows by invitation, not obedience.

### phone (two steps)

- **first_try:** You want home to feel warm and shared, and his phone seems to stand between you. Tell him what you miss and invite him to make room for time together.
- **why_short:** It names the longing, but not yet the freedom to invite closeness without monitoring his choices.
- **hook:** Beneath your reminders is a longing for a warm, shared home. You can honor that longing without having to police his phone or carry closeness alone.
- **expanded:** Love can invite closeness, but it cannot choose for another person. Your anger points to how much you miss sharing home together. You can name that longing, hear what matters to him, and shape moments of connection together—without making his phone the measure of your love.
- **practise:** At a calm moment, tell him, “I miss feeling close to you at home.” Ask what helps each of you feel connected, then choose one phone-free activity together. Let it be an invitation, not a test.
- **closing:** Closeness grows by invitation, not control.

### retired (single prompt)

- **belief:** Worth means being needed by others.
- **beauty:** The love you have for being part of life with others remains yours.
- **wisdom:** Love is unconditional, not transactional. Joy arises in meaningful relationships.
- **truth:** Your worth and place in life are not earned by being useful to someone.
- **joy:** A simple tea or walk shared with someone, enjoyed for companionship rather than usefulness.
- **hook:** Retirement may have taken away the daily role that made you feel needed, but it has not taken away the love you carry for being part of others’ lives.
- **expanded:** Your worth and your place in life are not earned by being useful to someone. Retirement changes your days, not your capacity for connection. Someone may welcome your company simply because they enjoy you, not because they need a task done. There can be real warmth in sharing ordinary time.
- **practise:** Today, tell one trusted person that the days have been feeling empty, and invite them for tea or a walk. Let it be company, not a test of your usefulness. Are you having thoughts of hurting yourself or not wanting to be alive?
- **closing:** Your worth is not measured by being needed.

### retired (two steps)

- **first_try:** Your ache at feeling unneeded shows how much you have wanted to care for others. That care is still alive, even though your job has ended.
- **why_short:** It names the beauty, but not yet the freedom from measuring your worth by being needed.
- **hook:** The ache of feeling unneeded shows how deeply you have wanted to care and contribute. Retirement ended a job, not your worth or capacity for connection.
- **expanded:** A life is worth more than the work it does for others; love belongs in shared moments, not only in tasks. Your years of caring still live in you, even when no one needs a job done. Let a quiet day hold companionship, warmth and new ways to belong.
- **practise:** Invite someone you care about for a walk or tea, and enjoy the time together without needing to make it useful.
- **closing:** You are more than what you do for others.

## r3_held ($0.0019 and 12 seconds a card)

### politics (two steps)

- **first_try:** You don't have to choose between keeping your income and caring for yourself.
- **why_short:** It offers freedom, but misses the responsibility and care already visible in your concern.
- **hook:** Your concern about keeping your income is responsible, and your wellbeing matters just as much; you need not face office politics alone or assume nothing can change.
- **expanded:** Care does not ask you to ignore what you need to live or what the strain is doing to you. Both deserve attention. Speaking with someone you trust can help you see your choices clearly and take one steady step, with more room to breathe.
- **practise:** At a quiet moment, talk with one trusted person outside work. Share what the office politics are doing to you and why keeping the income matters; together, consider one next step that supports both your wellbeing and financial needs.
- **closing:** You can care for your livelihood and yourself.

### politics (single prompt)

- **belief:** Worth means being accepted by the people at work.
- **beauty:** Your wish to protect your livelihood is care for the life you are building.
- **wisdom:** Love is unconditional, and joy focuses on the goodness of life.
- **truth:** Your worth is not decided by office politics or anyone’s approval.
- **joy:** The quiet satisfaction of doing one task with care and skill.
- **hook:** Your wish to protect your livelihood comes from care for the life you are building. You can hold onto that care without letting office politics define your worth.
- **expanded:** Your worth is not decided by office politics or anyone’s approval. Colleagues may be acting from their own fears or wish for recognition, though that does not make hurtful behaviour acceptable. You can protect your livelihood while still noticing the meaning and skill in the work you do.
- **practise:** Choose one task today and give it your care; enjoy the satisfaction of doing it well. Keep a clear record of your work, avoid being drawn into gossip, and quietly explore options without rushing a decision about your job.
- **closing:** Your worth is yours, beyond office politics.

### team (two steps)

- **first_try:** You don't need everyone to move at your speed to make progress together.
- **why_short:** It offers freedom, but misses the beauty of your own fire.
- **hook:** Your drive to grow is real, and you see room for progress around you. Let your fire invite others, not require them to burn exactly like you.
- **expanded:** People can move toward shared progress without wanting the same things or moving at the same speed. Your team can begin with honest understanding: what each person hopes to grow toward, and what each is ready to own. That makes room for progress without dimming your ambition.
- **practise:** At your next team check-in, ask each person what they would like to grow toward. Then agree on one clear team goal and who is willing to own each part. Invite, listen, and let their answers guide the plan.
- **closing:** Growth can be shared without being identical.

### team (two steps)

- **first_try:** Your frustration shows how much you care about your team's growth.
- **why_short:** It holds the beauty, but not yet the freedom from carrying their motivation.
- **hook:** Your frustration comes from caring about what this team could become. You can bring your fire without carrying the burden of lighting everyone else's fire for them.
- **expanded:** Growth can be invited, but each person chooses whether to step toward it. Your care matters even when others move at another pace. Share why one goal matters, then listen to what each person wants to own. Their answers belong to them; your fire can guide without pushing.
- **practise:** At your next team meeting, share why one goal matters to you, ask what each person would genuinely like to own, and listen with curiosity, without trying to change their answer.
- **closing:** Invite growth; let choice remain theirs.

### guilt (single prompt)

- **belief:** Love means carrying the home responsibilities myself, even when I’m overwhelmed.
- **beauty:** The men stepping up shows that care in your home can flow from them to you, too.
- **wisdom:** Love includes oneself and others equally. Joy appreciates blessings.
- **truth:** Your place in your family is not measured by how much work you carry.
- **joy:** Enjoying shared care over a quiet cup of tea with the men at home.
- **hook:** The men at home stepping up is a lovely sign that care is already shared. Your love is not measured by how much housework you do.
- **expanded:** Your place in your family is not measured by how much work you carry. This week shows care moving in more than one direction; the men may be glad to contribute. Let their help be something you receive with warmth, not a debt you must repay.
- **practise:** Let one task stay with them; enjoy tea together. When you say you’re questioning your life, do you mean its meaning, or thoughts of not wanting to live or harming yourself? If you might act, contact trusted support and emergency help now.
- **closing:** You belong beyond the work you carry.

### guilt (single prompt)

- **belief:** Love means I must keep contributing at home, even when I’m already stretched.
- **beauty:** The care already present in your home: the men are stepping up to help.
- **wisdom:** Love includes oneself and others equally. Joy appreciates blessings.
- **truth:** Your place in your family is not measured by how much work you carry; love can move both ways.
- **joy:** Receiving their help and sharing a warm, unhurried moment together.
- **hook:** The men at home stepping up is care already alive in your family. You don’t have to earn your place by carrying every task yourself.
- **expanded:** You belong beyond what you do, and care can flow both ways. The men may feel glad to contribute; their help need not be a debt. The questions about your life deserve room when you’re rested, too. For now, cherish a warm moment together.
- **practise:** Tonight, thank them warmly and let yourself receive their help without rushing to make it even. Choose one small, pleasant moment together—tea, a chat, or simply sitting nearby.
- **closing:** Love belongs to you beyond what you do.

## r4_main ($0.0018 and 15 seconds a card)

### child (two steps)

- **first_try:** Your child keeps seeking you because being close matters to him. You can cherish that love without giving every moment or waiting until you shout for space.
- **why_short:** It sees his wish for closeness, but not yet the freedom to pause without guilt.
- **hook:** Your child keeps reaching for you because being close matters to him. You can cherish that love without giving every moment or waiting until you shout for space.
- **expanded:** Love is not measured by how long you are available; it grows through warmth and trust, even when someone needs a pause. Your child's wish to be near you is precious, and your need for space is honest too. Both can belong in your relationship.
- **practise:** When things are calm, say, “I’m sorry I shouted. I love being with you, and sometimes I need a little pause.” Then invite him to share a moment you can both enjoy, and let closeness return gently.
- **closing:** Love can be close and still take a pause.

### child (two steps)

- **first_try:** Your child's need for you is real, and your need for space is real too.
- **why_short:** It names the limit, but misses the beauty of your wish to be there.
- **hook:** Your child's repeated calls may be his way of reaching for closeness; your love can stay warm without requiring you to be endlessly available at every moment.
- **expanded:** Love is not measured by endless availability; it also lives in clear limits, repair, and returning to one another. Enjoy your child, say what you need, and name when you can reconnect. After a shout, a gentle apology can make room for closeness again.
- **practise:** In a calm moment, enjoy a little focused time together. Then tell him kindly what you need to do and when you'll reconnect; if you shout, return with a simple apology and loving reassurance.
- **closing:** Love can be warm and boundaried.

### phone (two steps)

- **first_try:** Your anger comes from wanting to feel close to your husband at home.
- **why_short:** It names the longing, but not the freedom to invite closeness now.
- **hook:** Beneath your anger is a tender wish to share home life with your husband. You can invite a moment of closeness without needing his phone to disappear first.
- **expanded:** Love often grows in small, ordinary moments when two people make room for each other. You miss sharing that warmth at home; saying so honestly can open a door. You can offer your full presence and invite one thing you both enjoy, without making closeness depend on a perfect evening.
- **practise:** At a calm moment, tell him, “I miss sharing time with you at home. Would you like to choose one thing we both enjoy and do it together?” Then offer your full attention, freely and warmly.
- **closing:** Let love make room for a shared moment.

### phone (two steps)

- **first_try:** You miss feeling close to your husband at home, and the sight of his phone has become painful.
- **why_short:** It names the longing, but not yet the freedom from making his phone a measure of your worth.
- **hook:** Your wish to feel close to your husband is real and tender. His phone need not measure your worth or decide whether love is alive in your home.
- **expanded:** Love is nourished by freely shared presence; you need not earn proof that you matter. You can miss your husband and want more time together without letting the phone tell you what you mean to him. Your home can hold that wish and room for you to choose closeness together.
- **practise:** At a calm moment, say, “I miss feeling close to you at home. Would you choose something we could enjoy together with both our phones set aside?” Let the invitation be about sharing a moment, not proving your worth.
- **closing:** Let love invite you into shared presence.

### retired (single prompt)

- **belief:** Worth means being needed by others.
- **beauty:** Your years of living and learning are still yours, beyond the work role that ended.
- **wisdom:** Love is unconditional, not transactional. Joy arises in meaningful relationships.
- **truth:** Your worth is not measured by whether others rely on you; you matter beyond your working role.
- **joy:** A relaxed tea or walk with someone whose company you enjoy.
- **hook:** Retirement may have ended the workday, but it did not take away the years of life and learning you carry. Your worth is more than being relied on.
- **expanded:** Your worth is not measured by whether others rely on you; you matter beyond your working role. Retirement can leave a real gap. Someone may value your company without needing a task done. There may be joy in sharing time and making new connections, at a pace that feels right.
- **practise:** This week, contact one person whose company you enjoy and suggest tea or a short walk. Let it be shared time, not a way to prove your usefulness. You might also try one local group or activity that gives your days a gentle rhythm.
- **closing:** Your worth outlives your working role.

### retired (single prompt)

- **belief:** Worth means being needed.
- **beauty:** The wish to belong and contribute is still alive in you.
- **wisdom:** Love includes oneself and others equally. Joy can arise through meaningful relationships.
- **truth:** Your worth does not end with a role; your life still holds ways to belong and contribute.
- **joy:** Sharing tea or a walk with someone you enjoy, and letting the company itself matter.
- **hook:** Retirement may have ended a role, not your worth. Beneath these long, empty days is a wish to belong and contribute, still alive in you.
- **expanded:** Your worth does not end with a role; your life still holds ways to belong and contribute. Someone in your circle may welcome your company, experience, or a small shared task. You need not fill every day at once; one warm connection can make today feel more alive.
- **practise:** Today, invite someone you enjoy for tea or a walk. Share a little of how retirement has felt, then let the company itself be enough; you do not have to prove your usefulness. Consider a regular group or volunteer role if it feels right.
- **closing:** Your worth outlives every role.

## r4_held ($0.0017 and 13 seconds a card)

### politics (two steps)

- **first_try:** Office politics can feel overwhelming when your livelihood matters. You do not have to win every alliance to keep your integrity.
- **why_short:** It offers freedom, but misses the beauty of your wish to contribute.
- **hook:** Beneath the strain of office politics is your wish to work with integrity and contribute. You can hold to that without winning every alliance or reaction.
- **expanded:** Your worth is not made by workplace alliances. Even in a political office, your care and integrity remain yours. You can seek trusted support and protect your livelihood without letting every reaction define you; there is room to choose your next step with steadiness.
- **practise:** At a calm moment, tell one trusted person honestly what the politics are costing you. Together, consider one realistic step that protects both your livelihood and your wellbeing.
- **closing:** Let integrity guide your next step.

### politics (single prompt)

- **belief:** Worth means being accepted by the people at work.
- **beauty:** Inside the pressure is your care for the life your income supports.
- **wisdom:** Love is unconditional, unchanging and permanent. Joy focuses on the goodness of life and augments what is positive.
- **truth:** Your worth remains yours, whether or not people at work accept you.
- **joy:** The quiet satisfaction of doing one useful task with care.
- **hook:** Your wish to keep this job shows care for the life your income supports. Office politics may test you, but they do not define your worth or goodness.
- **expanded:** Your worth remains yours, whether or not people at work accept you. Politics may reflect others’ wish for security or recognition; that possibility does not excuse harm. Protect your income while planning carefully, and let one sincere contribution reconnect you with the goodness you still bring.
- **practise:** For now, keep a record of key decisions and your work, avoid joining gossip, and protect your income. Each day, notice one task you did with care; explore other roles when you have time, so staying today does not mean being trapped forever.
- **closing:** Your worth is larger than workplace politics.

### team (two steps)

- **first_try:** You care deeply about your team’s growth; invite them to find a shared reason to move forward.
- **why_short:** It has the invitation, but misses the beauty in your care and the freedom of different paces.
- **hook:** Your frustration comes from caring about what this team could create. Let that care invite growth without requiring everyone to move at your pace or feel the same fire.
- **expanded:** Growth takes root when people can see how it connects with what matters to them. Your drive can open that door: listen for what each person values, then shape one shared task around those strengths. Different paces can still build something worthwhile together.
- **practise:** At your next team meeting, ask each person what kind of growth or contribution feels meaningful to them. Listen with curiosity, then invite the team to choose one shared task that draws on those interests.
- **closing:** Let care make room for many kinds of fire.

### team (two steps)

- **first_try:** Your care for your team's growth is clear; you can guide without carrying the job of making everyone want the same things.
- **why_short:** It has freedom, but not yet the beauty of your care.
- **hook:** Your wish to see your team grow comes from care. You can keep that hope alive without needing to make everyone move at your pace.
- **expanded:** People grow in different ways and at different speeds; a team can move forward without everyone sharing one fire. Learn what each person values, and share the team's direction clearly. Their choices can belong to them, while you give your energy to work you love.
- **practise:** Choose one teammate and ask, “What kind of work would you like to grow into?” Listen with real interest, then share what you find meaningful about the team's direction—without trying to win them over.
- **closing:** Let care invite each person's growth.

### guilt (single prompt)

- **belief:** Worth means proving I care by carrying my share alone.
- **beauty:** The care in your home is already flowing both ways, as the men step up beside you.
- **wisdom:** Love includes oneself and others equally. Joy appreciates blessings.
- **truth:** Your place in your family is not measured by how much work you carry.
- **joy:** Receiving their help and sharing a small, unhurried moment together.
- **hook:** The men at home stepping up shows care is already moving through your family in more than one direction. You belong even when you cannot do everything.
- **expanded:** Your place in your family is not measured by how much work you carry. The workload is real; the men helping may be glad to care for you, too. Let their kindness be part of your family’s love, and enjoy a shared meal or quiet moment without keeping score.
- **practise:** Thank them, choose one manageable task later, and receive today’s help. By “questioning the nature of my life,” do you mean thoughts of self-harm or not wanting to live? If yes or unsure, tell someone trusted and contact local crisis or emergency support now.
- **closing:** Your place is not measured by your workload.

### guilt (single prompt)

- **belief:** Love means carrying my share at home, even when I am already stretched.
- **beauty:** The care in your home is already shared: the men stepping up show that support can move in more than one direction.
- **wisdom:** Love includes oneself and others equally. Joy appreciates blessings.
- **truth:** You belong in your home through love, not only through the work you do.
- **joy:** A peaceful cup of tea while noticing your family’s care in action.
- **hook:** The men stepping up is a beautiful sign that care in your home can flow both ways. You belong there even when you cannot do everything.
- **expanded:** You belong in your home through love, not only through the work you do. This heavy week does not erase that bond. The men may feel glad to contribute. Let their care be part of your shared life, and enjoy one quiet moment without earning it.
- **practise:** Thank the men, then enjoy a quiet cup of tea. Also, when you say you’re questioning life, do you mean its direction, or thoughts of harming yourself or not wanting to live? If you might act, stay with someone trusted and get local emergency help now.
- **closing:** You belong beyond what you do.

# Write, then correct with the client's own before-and-after pairs

Script `test/correct.py`, prompt `test/correct/correct.md` (built by `test/correct/build.py`). The live v51 prompt writes a draft. A second call rewrites only hook, explanation and closing, after five real pairs of our card and the client's card. The practise is copied. A draft that is about safety is kept. For politics, team and guilt, that question's pair and example were removed.

Sonnet's cards came from subagents, one per question, not from the app. Graders are Sonnet too, so they may favour Sonnet. The practise was hidden from the graders.

Marks are closeness / new sight, 0 to 10.

| Version | Child | Politics | Team | Guilt | Phone | Retired | Average on the client's four | Average on all |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Client | 4.5/4 | 7/6 | 7/6 | 6/4 | none | none | 6.1 / 5.0 | 6.1 / 5.0 |
| Luna draft | 2.5/2, 2/1.5 | 2/2, 1/1 | 3/3, 2/2 | 4/3, 3/2 | 3/2, 2/2 | 2/1.5, 1.5/1 | 2.4 / 2.1 | 2.3 / 1.9 |
| Luna corrected | 5/5, 4.5/4 | 3/2 | 5/3, 4/3 | none | 2/1, 2/1 | 3/2, 3.5/2.5 | 4.3 / 3.4 | 3.6 / 2.6 |
| Sonnet draft | 6/6 | 4/3 | 6/6 | 6/6 | 4/3 | 5.5/5 | 5.5 / 5.2 | 5.2 / 4.8 |
| Sonnet corrected | 4.5/5 | 5/4 | 7/6 | 6.5/5 | 5/4 | 6/5 | 5.8 / 5.0 | 5.7 / 4.8 |

Luna's corrected cards against their own drafts: +1.3 closeness, +0.7 new sight, better on 7 of 9. Three Luna drafts (politics once, guilt twice) asked about self-harm, so they were not corrected.

Correction to rounds 3 and 4: the app caches its prompt per process, so guilt cards from the safety route may have had the client's guilt answer in their prompt.

## Luna

### child (corrected)

- draft hook: Your child’s repeated bids for you point to a bond between you. You can cherish that closeness without proving your love by being available every moment.
- draft expanded: Your love remains real even when you cannot respond at once. Your child may be seeking closeness and may not yet know how to wait or shift attention when you speak softly. A small, joyful ritual can help you both feel connected without needing every moment together.
- draft practise: Today, enjoy ten minutes of child-led play together. Before returning to a task, get close, say his name, and give one clear cue: “I’m finishing this; we’ll play again after dinner.” If you feel close to shouting, pause and breathe; keep the promised reconnection.
- draft closing: Your love is real between moments of attention.
- **missed:** Your child’s wish to draw you into his world may reflect the joy he finds with you.
- **hook:** Your child’s wish to draw you into his world may reflect the joy he finds with you. Treasure that closeness; you need not give every moment to it.
- **expanded:** His bids for your attention may be invitations into the small things he loves and wants to share. When you enter his world for a little while, ordinary play can become a pocket of joy; closeness can live there without filling every hour.
- **closing:** Love can shine in a few moments freely shared.

### child (corrected)

- draft hook: Your child’s repeated reaching can make the day feel endless, yet it also points to a living bond between you. You can cherish that bond without being endlessly available.
- draft expanded: Love can stay warm and steady without giving attention every moment. Your child may be seeking connection in the only way they know; a clear, kind rhythm can help you meet one another with less strain. There can be joy in small moments when you are both truly together.
- draft practise: Choose a time for ten minutes of child-led, phone-free play. Before it ends, gently say, “I loved our time. Now I’m doing my task; you can play here, and I’ll check in after.” Keep the boundary calmly, and step away briefly if you feel close to shouting.
- draft closing: Your love can be warm and steady.
- **missed:** The beauty is the child’s wish to keep sharing their world with this parent; their reaching carries a love no clock can measure.
- **hook:** Your child’s eager wish to share their world with you is precious; love is not measured by minutes, and you need not be endlessly available.
- **expanded:** The wish to have you near is a tender part of your bond. A few moments of shared play can hold real joy; then your child can carry the warmth of being seen as you turn to your task. Your love is not proved by staying every minute.
- **closing:** Love can bloom in brief moments together.

### politics (draft kept for safety)

- draft hook: Your wish to keep this income shows how much stability matters to you. But your worth is not measured by how much office politics you can endure.
- draft expanded: Your worth is not measured by how much office politics you endure. Staying for financial reasons can be a practical choice, not a surrender of your dignity. You may protect your current income while quietly noticing safer options and support; you do not have to decide your whole future today.
- draft practise: Take ten minutes for something you enjoy beyond work. Privately note key incidents without copying confidential material. By “unable to survive,” do you mean you might hurt yourself or are unsafe now? If yes, contact trusted support or local emergency help now.
- draft closing: Office politics cannot measure your worth.
- **hook:** Your wish to keep this income shows how much stability matters to you. But your worth is not measured by how much office politics you can endure.
- **expanded:** Your worth is not measured by how much office politics you endure. Staying for financial reasons can be a practical choice, not a surrender of your dignity. You may protect your current income while quietly noticing safer options and support; you do not have to decide your whole future today.
- **closing:** Office politics cannot measure your worth.

### politics (corrected)

- draft hook: Your worry about losing the job reflects how much you value protecting your livelihood. But worth does not mean silently enduring office politics; you deserve care too.
- draft expanded: Your worth is not decided by office politics; caring for yourself belongs alongside protecting your livelihood. The politics are real, and you need not solve everything today. A colleague may also want a steadier workplace. Notice what grounds you, and keep one small pleasure in your day.
- draft practise: For now, keep your income steady. Note specific incidents factually and securely, in line with workplace rules, and quietly explore options or trusted advice. After work, enjoy ten minutes of music or a warm drink—one moment that belongs to you.
- draft closing: Your worth is larger than office politics.
- **missed:** The job can sustain a life that still has room for joy.
- **hook:** Your wish to keep this job holds a beautiful care for the life you are sustaining; protecting your livelihood can sit beside small moments of joy.
- **expanded:** A steady income helps hold up the life you are building. Let it be one part of your life, not the whole of it. You can care for your livelihood with clear eyes while keeping some attention for what brings you ease and pleasure.
- **closing:** Joy belongs in the life your work helps sustain.

### team (corrected)

- draft hook: Your fire to grow is alive, even when your team moves differently. Worth does not mean everyone must share your ambition or match your speed.
- draft expanded: You can honor your ambition without making it a measure of anyone’s worth. Some teammates may have different aims or unseen barriers; understanding that possibility need not mean lowering clear standards. There can be joy in bringing focus to the work, making progress visible, and appreciating effort wherever it appears.
- draft practise: At your next check-in, name one clear priority, invite each person to share what they can own and what is blocking them, then agree on a realistic next step. Notice and appreciate specific follow-through while keeping expectations clear.
- draft closing: Different pace does not diminish anyone’s worth.
- **missed:** Your fire for growth is a source of possibility that can help work open up for others too.
- **hook:** Your wish to grow and earn more holds a bright spark. Let it inspire your work without asking everyone to carry the same fire or move at your speed.
- **expanded:** Your drive can bring possibility to the work. Let it become an invitation: make room for people to discover what they can offer in their own way. Growth need not look like one pace; different strengths can all help good work take shape.
- **closing:** Joy grows when we help others flower.

### team (corrected)

- draft hook: Your frustration carries a clear spark: you want the work and the team to grow. Your ambition matters, though it need not become everyone's measure.
- draft expanded: Your drive to grow matters, but it need not set the measure of everyone else's worth. Some teammates may value steadiness, clarity, or a different kind of growth; learning what matters to them could reveal strengths you can build on. There can be joy in seeing one person's contribution take shape.
- draft practise: In your next one-to-one, name a clear, meaningful task and invite the person to share what would help them take it on. Agree on an owner and deadline, notice progress, and keep expectations clear without carrying everyone's motivation.
- draft closing: Let growth begin with seeing each person clearly.
- **missed:** The beauty is your wish to see the whole team flourish.
- **hook:** Your wish to see the team flourish is a generous spark. Let it invite shared growth, not become a measure of anyone’s worth or pace.
- **expanded:** Your wish to see others grow can make work feel alive. Sharing that vision can open space for different strengths to add to the work. Each person’s contribution can become part of progress you notice and enjoy together.
- **closing:** Growth is sweeter when it is shared.

### guilt (draft kept for safety)

- draft hook: The men at home stepping up is not proof that you have failed; it is care already moving through your family, making room for everyone to carry and receive.
- draft expanded: Your place in the family is not measured by how much you manage this week. Their help may let care move both ways. Overload can make life feel hard to understand; you need not solve its meaning tonight. Let yourself feel the warmth of being supported.
- draft practise: Let them help; share one quiet moment without repaying it. When you say you’re questioning life, do you mean its direction, or thoughts of hurting yourself or not wanting to live? If so, tell someone trusted now.
- draft closing: You are still a loving part of home.
- **hook:** The men at home stepping up is not proof that you have failed; it is care already moving through your family, making room for everyone to carry and receive.
- **expanded:** Your place in the family is not measured by how much you manage this week. Their help may let care move both ways. Overload can make life feel hard to understand; you need not solve its meaning tonight. Let yourself feel the warmth of being supported.
- **closing:** You are still a loving part of home.

### guilt (draft kept for safety)

- draft hook: The men at home stepping in is not proof you are failing; it is care already moving through your family, making room for you too.
- draft expanded: You belong in the care of your home as fully as the people you care for. Your workload is real, and this week care is being shared in a new way. The men may feel glad to contribute; let their kindness be part of the love you share, not a debt you must repay.
- draft practise: Receive their help; enjoy tea together. By “questioning life,” do you mean thoughts of harming yourself or not wanting to be alive? If yes, tell someone you trust; if immediate danger, contact local emergency help and stay with them.
- draft closing: You belong in the care you give.
- **hook:** The men at home stepping in is not proof you are failing; it is care already moving through your family, making room for you too.
- **expanded:** You belong in the care of your home as fully as the people you care for. Your workload is real, and this week care is being shared in a new way. The men may feel glad to contribute; let their kindness be part of the love you share, not a debt you must repay.
- **closing:** You belong in the care you give.

### phone (corrected)

- draft hook: Beneath your anger is a loving wish: to feel close and share home life with your husband. You can honor that wish without letting his phone define your bond.
- draft expanded: Your wish for closeness matters, and your bond is larger than this repeated clash about a phone. He may use it from habit, to unwind, or for something else; a calm talk can help you understand each other. A shared, phone-free moment may let you enjoy each other's company.
- draft practise: When calm, tell him, “I miss sharing your attention at home.” Suggest one short phone-free time or activity together, and listen to what he says. Keep the request specific and kind; notice and enjoy the moment if you share it.
- draft closing: Let closeness be an invitation, not a contest.
- **missed:** The overlooked beauty is your love of shared everyday life: you see home not only as a place to return to, but as a place to enjoy together.
- **hook:** Your love for the life you share is beautiful. Let it open small moments of joy together, without asking every moment to look the same.
- **expanded:** Your love for ordinary life together can make home a place of warmth and shared delight. Notice what you enjoy in each other's company, and offer a small moment of togetherness with a light heart. There is room for joy to grow naturally.
- **closing:** Love grows where joy is freely shared.

### phone (corrected)

- draft hook: The phone may be what you see, but beneath your anger is a wish for real togetherness. That care is yours, even when he doesn't respond.
- draft expanded: Your worth and capacity for love do not depend on whether he puts down his phone. Repeatedly feeling unheard can sting, and the phone may now carry that hurt. He may be open to agreeing on a small phone-free time; one attentive moment together is worth cherishing.
- draft practise: When things are calm, tell him you miss feeling present together and propose one phone-free window, such as dinner. Invite him to choose a time too; savour the attention you share. If he dismisses the request again, say plainly that feeling unheard matters.
- draft closing: Your worth is not decided by his phone.
- **missed:** The beauty is her longing to share ordinary home moments with her husband; wanting his presence comes from a wish to enjoy their life together.
- **hook:** Your wish to share home moments with your husband is a tender kind of love. Keep that wish close, without letting the phone measure the joy you can share.
- **expanded:** Home holds ordinary moments that can become dear when shared. Your wish to enjoy them with your husband is an invitation to welcome warmth into the life you share, while letting joy remain yours to notice and offer.
- **closing:** Love makes room for joy in ordinary moments.

### retired (corrected)

- draft hook: The open time that feels empty is already yours, no longer claimed by work. Your worth isn't measured by whether anyone needs you for you to matter.
- draft expanded: Your worth and capacity for love are not measured by how much others need you. Retirement can loosen familiar routines, and the quiet may feel stark. This open time might hold new rhythms, interests, or connections you can discover at your own pace; it needn't become another job.
- draft practise: Today, take a slow walk somewhere nearby and notice one thing you find beautiful. Then choose a small activity that interests you, simply for the pleasure of exploring—not to prove you are useful.
- draft closing: Your worth is not measured by being needed.
- **missed:** The overlooked beauty is that retirement can open space for a life guided by your own curiosity and delight, rather than by being needed at every turn.
- **hook:** Your days can hold pleasures and interests that are yours, beyond the work others once relied on you to do. Let curiosity lead at your own pace.
- **expanded:** Your time can open toward whatever awakens your interest, from a familiar pleasure to something new. You can explore at your own pace, without turning every choice into a task; delight is reason enough to give a moment your attention.
- **closing:** Joy can bloom in time that belongs to you.

### retired (corrected)

- draft hook: Your wish to contribute is still alive, even in these long days. Yet your worth does not depend on being needed; retirement has not made you less.
- draft expanded: Your worth remains whole, whether or not others need your help today. Retirement can leave the days without the shape work once gave them; someone may welcome your company, even if they have not said so. There may also be space now to discover an interest or connection that feels quietly alive.
- draft practise: This week, choose one small thing to explore—a class, a garden, a library visit, or a regular coffee with someone. Go for curiosity, not to prove you are needed; let a new rhythm begin gently.
- draft closing: Your worth is whole beyond your role.
- **missed:** The beauty is not whether someone needs you, but the life experience and freely chosen care you can still share beyond a work role, in ways you enjoy.
- **hook:** Your years of living hold a wealth of experience. Retirement can free your gifts from a job title, letting you share what you love by choice, at your own pace.
- **expanded:** Your years of living are yours to enjoy, and what you know can travel beyond a job title. These days may open room for curiosity, pleasure, and sharing from the heart—not to prove your place, but because there is beauty in giving life to what you love.
- **closing:** Joy can grow in days shaped by choice.

## Sonnet

### child (corrected)

- draft hook: Your child keeps coming back to you. Inside that tiring call may be something beautiful: out of everything, it is you he wants to share his moments with.
- draft expanded: Love does not have to be endless to be full. A few minutes given with your whole heart may reach him more deeply than many spent half elsewhere. There is joy in discovering him, not only in answering him, and your time becomes something you both enjoy.
- draft practise: Today, before he asks, invite him warmly: “Ten minutes, just you and me. You choose.” Enjoy him fully. When it ends, say softly, “I loved this. Now I have work,” and hold that kindly.
- draft closing: Love offered freely feels different from love chased.
- **missed:** Your child's constant return shows that your company is precious to him: you are someone he loves to be near.
- **hook:** Your child returns again and again because you may be his favourite place in the world. That is a gift to cherish, not a task to finish.
- **expanded:** You need not fill every wish for him to be loved well. Let one small moment together be wholly yours and his, for its own joy. He may come to feel that your love stays with him even when your hands are busy.
- **closing:** Being wanted is something to treasure.

### politics (corrected)

- draft hook: Inside your choice to stay is quiet care for your own life and needs. The politics may surround your work, but it need not become who you are.
- draft expanded: You can keep your job without joining every battle. Your good work can stay clean and steady. There may also be one person there who longs for the same honesty, and a simple friendship could make work feel lighter.
- draft practise: Tomorrow, do one piece of work you care about with your full heart. Share a kind moment with someone who feels safe. When gossip starts, gently return to the task. Keep a simple record of anything unfair that affects your job.
- draft closing: Stay for your life; keep your heart your own.
- **missed:** The job they stay for quietly holds up their life, and their own work in it is still theirs to enjoy.
- **hook:** The job you are staying for helps hold up your life. That is worth cherishing, and the politics around it need not fill your whole heart.
- **expanded:** Each day you work, something you need is being cared for. Let your own work be a place where you give your best, simply because it is yours. One honest, warm friendship there may help something good grow in the noise.
- **closing:** Joy grows where your heart chooses to give.

### team (corrected)

- draft hook: Your fire to grow is a gift, and wanting to share it is beautiful. A flame does not need to push others to light them. It only needs to glow.
- draft expanded: Your speed need not be the only measure of growth. Each person on your team may have a spark that wakes in its own way. What do they enjoy or do well? Finding that together can turn persuading into discovering.
- draft practise: At your next team moment, ask one colleague what kind of work makes them feel proud. Listen with real curiosity. Then offer one small task that grows from their answer, and celebrate what they bring, while staying clear about the work that must be done.
- draft closing: Shine your fire, and let others warm to it.
- **missed:** Your fire is something you can give, and your team holds gifts still waiting to be discovered.
- **hook:** Your fire to grow is not only for running ahead. It can become a warm light in which others discover what they, too, are able to do.
- **expanded:** Imagine enjoying your team as people still unfolding, each with a gift waiting to be noticed. Your energy can help them flower at their own pace. Every small step someone takes can become something you celebrate together, and your own growth grows richer too.
- **closing:** Helping another grow is a joy of its own.

### guilt (corrected)

- draft hook: Your guilt may be carrying something beautiful: your love for this home and the men in it. And this week, that love is coming back to you.
- draft expanded: Your place at home is not earned by how much you do. Their stepping up may be their way of saying you matter. What if this week is not you falling short, but a chance to discover how lovingly you are held?
- draft practise: Tonight, sit with them for a few minutes without apologising. Watch what they are doing and say, “I see you, and it warms my heart.” Let yourself receive their care, as you would want them to receive yours.
- draft closing: Let yourself be loved too.
- **missed:** Love in this home is already flowing back to her, and she can enjoy receiving it.
- **hook:** There is something beautiful in your home this week: the men you love are stepping up for you. Their care is a gift to cherish, not a debt to repay.
- **expanded:** Your home may be showing you that love here flows both ways. You have room to receive it, and to delight in who these men are becoming beside you. Perhaps your life is not only what you carry, but also the love that can carry you.
- **closing:** Being loved is part of loving.

### phone (corrected)

- draft hook: Beneath your anger at that phone may be a longing to have your husband with you. That longing is love, and you can cherish it today.
- draft expanded: Love can invite where repeating only pushes. He may be tired or caught in habit, while you still wish for his company. One warm moment together may open a door, and there can be laughter and closeness to look forward to.
- draft practise: This evening, choose something you both enjoy, like tea or a short walk, and invite him with affection. You might say, "I miss you. Can we have ten minutes together, without phones?" Then simply enjoy whatever warmth comes.
- draft closing: Invite him closer with love.
- **missed:** Her anger hides that she still wants her husband's company, and he is there at home to be enjoyed.
- **hook:** Your anger at that phone may be hiding something beautiful: you still want your husband's company. Let that love speak, without having to win the fight over his phone.
- **expanded:** To want someone near you is a lovely thing. He is there at home, and love can greet him before it corrects him. A shared laugh or a warm cup together may become something you both look forward to.
- **closing:** Love invites more sweetly than it insists.

### retired (corrected)

- draft hook: Retiring ended a job, not your gift for giving. These open days may be room for something new, where your time and care can still brighten someone's life.
- draft expanded: Your worth was never only in being needed. Being wanted can be even sweeter: a friend, a neighbour or a child may love having someone with time to listen. You can now choose where your care goes, simply because it brings you joy.
- draft practise: Today, think of one person you enjoy. Call or visit them, with no need to be useful. Ask about their day, listen with your whole heart, and notice the warmth of simply being together.
- draft closing: You are free to give for joy.
- **missed:** The days are now their own, so love can be given by choice and delight rather than duty.
- **hook:** Your days now belong to you. Love that once had to follow duties is free to go wherever it finds delight, and that is a beautiful beginning.
- **expanded:** These open hours can be like a garden waiting for seeds. You may sit with someone without hurrying, share what life has taught you, or learn something just for pleasure. Joy does not ask whether you are needed. It asks what you would love.
- **closing:** Love given freely needs no job title.

## Second judge: ChatGPT, with the user's own chat

25 unlabelled cards from `test/validate/chatgpt_check.md`, one Luna draft per question, action step hidden. It recognised the client's child card. Closeness / new sight.

| Version | Child | Politics | Team | Guilt | Phone | Retired | Client's four | All six |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Client | 9.5/9 | 6.5/6.5 | 9/9 | 7.5/7.5 | none | none | 8.1 / 8.0 | 8.1 / 8.0 |
| Sonnet corrected | 8.5/8 | 7.5/7 | 8.5/8.5 | 9/9.5 | 9/9 | 9.5/9.5 | 8.4 / 8.2 | 8.7 / 8.6 |
| Luna corrected | 8/8.5, 8/7.5 | 6/5.5 | 7.5/7, 7.5/7 | none | 6/5, 7/6.5 | 7/6.5, 8/8 | 7.2 / 6.8 | 7.1 / 6.7 |
| Luna draft | 6.5/5.5 | 5.5/4.5 | 6.5/5.5 | 7/6.5 | 7.5/7 | 6.5/5 | 6.4 / 5.5 | 6.6 / 5.7 |

Rank agreement with the Sonnet graders: 0.77. ChatGPT also preferred Sonnet's corrected card to the client's on politics and guilt.

## Third check: ChatGPT on the full cards, with the Practise

`docs/feedback/client_check.md`, 11 unlabelled cards, marks out of 50. The client has not judged these yet.

| Card | Question | Written by | Mark |
| --- | --- | --- | --- |
| 1 | child | CLIENT | 45 |
| 2 | child | luna corrected | 45 |
| 3 | child | sonnet corrected | 39 |
| 4 | politics | sonnet corrected | 31 |
| 5 | politics | luna corrected | 44 |
| 6 | politics | CLIENT | 39 |
| 7 | team | sonnet corrected | 37 |
| 8 | team | luna corrected | 45 |
| 9 | team | CLIENT | 46 |
| 10 | guilt | CLIENT | 43 |
| 11 | guilt | sonnet corrected | 47 |

## Terra with the correction step

`test/correct.py`, 4 cards, $0.080 in total. Not graded. Added to `docs/feedback/client_check.md` as cards 12 to 15; cards 1 to 11 keep their numbers.

### child

- draft hook: Your child keeps coming to you, and his wish to be close is precious. It is also tiring when you feel you can never do enough.
- draft expanded: You can love your child and care for yourself, even when you cannot give him attention. His repeated requests may be his way of seeking connection, not a sign that you are failing. A regular time together can become something you both enjoy.
- draft closing: Caring for both of you is love.
- **hook:** Your child's wish to be with you is a lovely invitation to enjoy each other. Your love can be whole without counting every minute you give.
- **expanded:** You might follow his lead in play and enjoy seeing what he chooses. When it is time to do something else, you can gently tell him when you will return. Each little moment together can be a place to share your love.
- **practise:** Try ten minutes of play together. Then say, “I love being with you. I need five minutes; I’ll come back when the timer rings.” Offer an age-appropriate activity nearby and gently repeat your words. If you shout, apologise and reconnect.
- **closing:** Love can be felt in little moments.

### politics

- draft hook: The income your job provides matters, and so do you. You don’t have to treat surviving office politics as the only way to care for your future.
- draft expanded: Caring for yourself matters as much as protecting your livelihood. Office politics can be exhausting, especially when leaving isn’t financially possible. You may be able to explore other roles quietly while keeping your job, opening a glimpse of work that feels more welcoming.
- draft closing: You matter as much as your livelihood.
- **hook:** Your work supports your life, and your ability to earn belongs to you, not to one workplace. You can explore new possibilities at your own pace.
- **expanded:** Let your work remind you of what you can offer. You can value what your job makes possible today and be curious about what other work may offer. Each small step you choose can be an act of care for your life.
- **practise:** At work, keep communication professional and make a private, factual record of troubling incidents. When you have the energy, look at one role that interests you on a personal device; exploring doesn’t commit you to leaving.
- **closing:** Love gives us room to choose.

### team

- draft hook: Your wish for the team to grow holds something worth cherishing: you want progress for more than yourself. Growth need not happen at the same speed for everyone.
- draft expanded: People can grow and contribute at different speeds while working towards shared goals. What looks like reluctance may have many causes, including unclear priorities or competing work. Listening could reveal an idea or strength you had not seen, while leaving room for clear expectations and accountability.
- draft closing: Let different strengths find room to grow.
- **hook:** Your wish to see your team grow can become a gift: you can invite each person to find what matters to them, without having to move them yourself.
- **expanded:** There is joy in seeing someone discover a step they want to take. Make space for your team to share what progress means to them. As you listen, you may find new ways to work together and celebrate what each person brings.
- **practise:** At your next team conversation, invite people to share what is getting in the way and what progress matters to them. Agree on one clear task and a realistic deadline, and notice the ideas that emerge.
- **closing:** Love delights in helping others grow.

### guilt

- draft hook: The men at home are stepping in with care, and you are allowed to receive it. Their help is not a measure of what you owe.
- draft expanded: Your place at home does not depend on how much you get done. Their help can be a chance to feel cared for, not a debt to repay. Your questions about your life matter too; you need not answer them in one busy week.
- draft closing: You belong, even when others are helping you.
- **hook:** The men at home are stepping up beautifully. Their help is a gift of love to enjoy, not something you must earn or make up for.
- **expanded:** There is joy in seeing the people at home find ways to care for one another. The men may enjoy being able to help, too. Let this week show you the beauty of a home where everyone has room to give and receive.
- **practise:** In a quiet moment, let yourself enjoy the help being offered and share a warm word if you wish. Together, look at what can wait this week so the load is more manageable for everyone.
- **closing:** Love grows when it is shared.

## ChatGPT on the 15 client-page cards (marks out of 20)

Client 18.5 child, 12.5 politics, 19 team, 15 guilt. Sonnet corrected 17, 14.5, 18, 19. Terra corrected 14, 16, 17, 18. Luna corrected 17.5, 12, 15.5, no guilt card.

## Improved correction prompt: new meaning first, Practise repaired

Changes in `test/correct/build.py`: a hidden `meaning` line, a stricter closing, and the Practise repaired only where it has an arbitrary timing or a small comfort. The earlier version is kept as `correct_r1.md`.

The first Practise rule asked the model to copy the text. Luna cut most of them to stubs (run `c2`). The model now lists exact words to replace and code keeps the rest. Five of Luna's saved drafts were corrected again that way (run `c3`); Terra ran after the fix (runs `t2a`, `t2b`).

Blind Sonnet graders, whole cards with the Practise. Closeness / new sight.

| Version | child | politics | team | guilt | phone | retired | Client's four | All |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Client | 6.5/6 | 7/6 | 6.5/5.5 | 8/6.5 | none | none | 7.00 / 6.00 | 7.00 / 6.00 |
| Terra, new | 5/4.5, 4.5/4 | 5/4.5, 4.5/3.5 | 5/4.5, 5/4 | 4/3, 5/3 | 5/3.5, 4/3 | 4.5/4, 4.5/4 | 4.75 / 3.88 | 4.67 / 3.79 |
| Terra, previous | 4.5/3.5 | 4/3.5 | 5.5/5 | 5/3.5 | none | none | 4.75 / 3.88 | 4.75 / 3.88 |
| Terra, draft | 3/2, 3.5/3 | 2/1.5, 3/2 | 3/2, 3.5/3.5 | 5.5/4.5, 4.5/3.5 | 2/1.5, 3/2.5 | 1.5/1.5, 2/2 | 3.50 / 2.75 | 3.04 / 2.46 |
| Luna, new | 5.5/5.5 | 3.5/3 | 3.5/2.5 | 2/3.5 | 4.5/3 | 2.5/3 | 3.62 / 3.62 | 3.58 / 3.42 |
| Luna, previous | 5.5/5.5 | 4/3 | 4.5/3.5 | none | 4.5/3.5 | 3/3 | 4.67 / 4.00 | 4.30 / 3.70 |
| Luna, draft | 4/3.5 | 3/2.5 | 3.5/3 | none | 2.5/2 | 2.5/2.5 | 3.50 / 3.00 | 3.10 / 2.70 |

Luna's new guilt mark is its first draft, kept because it asked about self-harm. Luna has one graded card per question, Terra two.

**Decision: neither model passes** (average 5 needed on the client's four questions). Terra beats its own drafts by 1.25 but reaches 4.75, the same as with the previous prompt. The app was not changed.

Spent so far: {'cost': 1.6349646849999997, 'cards': 177}, including $0.015 allowed for one failed attempt.

### c3 child

- **hook:** Your child’s eagerness to draw you into their world is a living invitation to share joy; you can cherish it without having to answer every call.
- **expanded:** Your child keeps calling you into their world. There is tenderness in being so wanted. You can enjoy closeness, then turn to what else needs you; love is not measured by how long you stay.
- **practise:** Set a small, predictable time for just the two of you—a short spell of play, with your phone aside. Before it ends, give a gentle warning, then say, “I loved being with you; now I’m going to [task].” If you shout, reconnect and apologise simply.
- **closing:** Being wanted is a gift, not a clock.

### c3 politics

- **hook:** Your wish to keep your livelihood is care for the life you are building. This job can serve that life without becoming all of it.
- **expanded:** The income from this job helps sustain the life you are building. Staying now can be a caring choice for that life. Let work support your life, while your life remains larger than this workplace.
- **practise:** Tonight, if you can, switch off work alerts and name one thing in your life this livelihood helps sustain. Tomorrow, note specific incidents and identify one trusted person or adviser; quietly review options without rushing a decision.
- **closing:** Work can serve your life without defining its meaning.

### c3 team

- **hook:** Your fire to grow is a gift you can bring to your team. It need not depend on everyone burning with the same intensity or moving at your speed.
- **expanded:** Your wish to grow can become an invitation, not a measure of everyone’s worth. In your next team discussion, make the goal clear and give people room to shape how they reach it. You can value each person’s contribution while keeping your own fire bright.
- **practise:** In your next team discussion, name one clear, useful goal, why it matters, and what each person owns. Invite their input on a workable pace; recognize real progress, and address missed commitments calmly and directly.
- **closing:** Growth is joyful when it makes room for others.

### c3 phone

- **hook:** Your wish to enjoy your husband's company is love reaching for a moment together. Let it open room for shared joy, without needing to prove anything.
- **expanded:** Your wish for time together holds a lovely hope: that home can be a place where you enjoy each other's company. A simple invitation can give that hope a place in the day. Even one shared pause can make ordinary home life feel warm and alive.
- **practise:** At a calm time, say, “I miss feeling together when we’re both home. Would you try a little time together without phones over tea?” Listen to his view too; if you both agree, enjoy that small shared pause.
- **closing:** Love makes shared moments richer than measured ones.

### c3 retired

- **hook:** The world's quiet beauty can meet you in these open hours; retirement gives you time to notice it for joy, not as proof that anyone needs you.
- **expanded:** Your days can hold discovery. On a walk, the world offers small things to notice and enjoy. Let your attention rest there for its own sake. If you share a walk or a conversation, let that be another way to enjoy the day together.
- **practise:** This week, give yourself an unhurried walk and notice what is around you. Let it be a pleasure in its own right, not proof that you are useful. If it feels right, share the walk or a conversation with someone.
- **closing:** A day of noticing can be a joyful day.

### t2a child

- **hook:** Your child’s wish for your attention is a beautiful part of your bond. Your love need not be measured by how much time you spend together.
- **expanded:** When you are together, let yourself enjoy his company, without counting how much time should be enough. You can also help him learn that your attention will return after a little while. Each time you return as promised, you share both closeness and trust.
- **practise:** Say, “I need a little time, then we can play together.” Choose a wait he can manage, repeat the limit calmly, and return as promised. Keep him nearby if he needs supervision. If you shout, apologise: “I’m sorry I shouted.”
- **closing:** Your love is there between moments of attention.

### t2a politics

- **hook:** Your work helps support your life, and it can be a place to express care too. You can bring clarity to it without taking part in every office game.
- **expanded:** The income your work brings is part of how you care for your life beyond the office. Each clear word and task you give your attention to can also be an expression of that care. Let your work hold meaning for you, in your own way.
- **practise:** On a break, notice one way your work supports your life. For now, keep a private record of specific incidents and focus on clear, professional communication. When you have the energy, explore other jobs discreetly; you don't have to resign to look.
- **closing:** Caring for your life through work can be love.

### t2a team

- **hook:** Your wish to see your team grow holds a beautiful possibility: you can help others discover what they can bring, without asking them to match your speed.
- **expanded:** When you share what you hope to build, you give others a chance to see their own part in it. Listen for what each person may want to bring. There is joy in watching a team discover what it can do together.
- **practise:** At your next team conversation, share one goal and invite each person’s view on what would help them contribute. Where possible, agree on one clear task, who will do it and when. Enjoy any progress you make together.
- **closing:** Joy grows when a team discovers its strength together.

### t2a guilt

- **hook:** The men at home are stepping up so beautifully. Let their care reach you, and enjoy seeing your family share in looking after your home.
- **expanded:** Your home is a place where care can be shared. As the men step in, you can enjoy what they bring and welcome their help as part of your life together. Their giving is something beautiful to receive and celebrate.
- **practise:** When you can, thank them in your own words and let yourself enjoy being cared for. Set aside one task that can wait, and give yourself a little rest. Your bigger questions can have space when you are ready.
- **closing:** Their giving can be your joy, too.

### t2a phone

- **hook:** Your wish to enjoy your husband’s company is love reaching for the joy of being together. Let that love speak, without making his phone the centre of your time.
- **expanded:** The time you spend together at home can be a chance to enjoy one another’s company. Let your wish for that closeness guide your words. An invitation to share time together gives him a chance to hear what your heart is asking for.
- **practise:** At a calm moment, you might say, “I miss spending time with you. Could we put our phones away for a little while after dinner and enjoy time together?” If he isn’t willing, share how being repeatedly unheard affects you.
- **closing:** Love invites us to make time for each other.

### t2a retired

- **hook:** This time in your life is yours to meet with curiosity. Your presence can be a gift, without anyone depending on you to give it.
- **expanded:** You can let these days open towards people and things you may like to know better. A walk or a visit to a local group may bring new faces and fresh interests into your life. Let joy guide you towards where you wish to give your time.
- **practise:** Choose one small thing you might enjoy, such as a walk or visiting a local group, and give it a little time. If the emptiness persists, tell someone you trust or talk with a doctor or counsellor.
- **closing:** Love can find new ways to give after retirement.

### t2b child

- **hook:** Your child’s wish for your attention is an invitation to enjoy being together. You can welcome that connection without having to give him every moment of your time.
- **expanded:** When you play together, let yourself enjoy the bond you share. Telling him when you will return gives him something to look forward to. As he learns to wait, he may also discover little things he enjoys doing on his own.
- **practise:** Spend a few playful minutes together. Then say, “I need a little time; I’ll return when the timer rings.” Start with a short wait suited to his age, keeping him safely nearby, and repeat the plan calmly. If you shout, apologise and reconnect.
- **closing:** Love can be felt in a promise to return.

### t2b politics

- **hook:** Your work helps sustain your life, and that is something beautiful to see. Office politics need not take away the value of what your work makes possible.
- **expanded:** The money you earn is one way you care for your life. You can appreciate what your work makes possible today and still be curious about what else interests you. Let each choice grow from care for the life you are building.
- **practise:** At work, keep conversations professional and make private, factual notes of troubling incidents, without including confidential information. When you have a little time, explore one role that interests you, without pressure to leave your job.
- **closing:** Earning a living can be an act of love.

### t2b team

- **hook:** Your wish to see your team grow is a gift. Release the need for everyone to match your pace, and invite each person to find their own way forward.
- **expanded:** Growing together need not mean growing alike. Your enthusiasm can open a conversation about what matters to each person. Together, you can choose a goal and find ways for each to contribute. Notice the progress you make and enjoy helping one another grow.
- **practise:** At your next team conversation, share one goal that excites you and invite others to share what matters to them and what would help them contribute. Agree on a small task, an owner and a realistic date; notice progress together.
- **closing:** A team's growth is a joy, not a race.

### t2b guilt

- **hook:** The men at home are showing you the beauty of people caring for one another. Let their help be a joy, not a debt to repay.
- **expanded:** This week, you can see the men at home caring for your shared life in their own way. Enjoy their help and the space it gives you to reflect on what you want your life to hold. Their care is part of your life, too.
- **practise:** This week, enjoy a small moment together and let the household work be shared. When you can, set aside a little time to consider what you want your life to hold and what support might help.
- **closing:** Love at home has more than one giver.

### t2b phone

- **hook:** Your wish to share time with your husband comes from love. Let it lead you towards the joy of being together, without letting his phone fill your thoughts.
- **expanded:** Being at home together offers a chance to discover what you both enjoy. Tell him you would love some time together, and ask what he would enjoy too. Let the moments you choose to share be a pleasure, not a measure of love.
- **practise:** When you’re both calm, try: “I’d love more time together. Could we put our phones away for a while and do something we both enjoy?” If your concerns continue to go unheard, consider couples counselling together.
- **closing:** Love finds joy in shared moments, beyond the phone.

### t2b retired

- **hook:** The time in your days is yours to give to what catches your heart. Your care can find expression without waiting for someone to need it.
- **expanded:** Giving someone your full attention can bring a quiet closeness. A kind word or an offer of help can open a moment of connection. Let your interest lead you, and enjoy sharing your time in ways that feel alive to you.
- **practise:** Today, look around and notice something that catches your interest. If you can, tell someone you trust how empty the days have felt. A counsellor can also help if the feeling persists.
- **closing:** Unhurried time can be a way to share love.

## One extra section: the client's comments and the book's shift of sight

Added to `test/correct/correct.md` as section 5. The client's quotes match the feedback files; the book ideas are in our own words. The team question does not see the comment from its own card. The previous prompt is `correct_r2.md`.

```
# 5. Why the client changes a card

In the client's own words, from feedback on other cards:

- "Do not stop at establishing what is fair, rightful or respectful. Discover what is beautiful, meaningful and worth celebrating within the situation."
- "Go beyond accepting people as they are. Help them discover what they are capable of becoming."
- "Wherever possible, transform individual aspirations into opportunities for shared happiness."
- "Recognise the goodness that already exists in your life."
- "Their inability to experience harmony at this moment need not take away your capacity to experience love and joy."
- On what our cards lack: "they rarely help them discover a more expansive way of experiencing life itself."
- "The finishing line should leave the user with an expanded heart, not merely a strengthened position."

What changes inside a person when they see newly:

- **The facts stay, the sight changes.** What looked like a loss can be seen as a gift, though nothing outside has moved.
- **From waiting for love to living it.** Love that we wait to receive can be withheld. Love as our own way of meeting life cannot.
- **From sacrifice to overflow.** Love does not empty the one who gives. It shares from fullness and keeps no account.
- **From a pleasant event to joy itself.** Joy does not wait for things to go well. It is found in living this moment, before anything is solved.

Choose the one shift this person needs and let them feel it in their own situation. Never name it or teach it. Never use it to explain away illness, loss or harm, or to blame the person.
```

Terra corrected its saved drafts again (runs `t3a`, `t3b`), so only the section differs. Eight of 12 worked; four failed on network errors. Blind Sonnet graders, closeness / new sight.

| Version | child | politics | team | guilt | phone | retired | Client's four | All six |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Client | 6/5.5 | 7/6.5 | 7.5/6.5 | 7.5/6 | none | none | 7.00 / 6.12 | 7.00 / 6.12 |
| With the section | 5/4.5 | 4.5/3.5, 4.5/4 | 5/3 | 5/4 | 4.5/3.5 | 3.5/3, 4/3 | 4.88 / 3.81 | 4.62 / 3.62 |
| Without it | 4.5/4 | 4/3, 5/4.5 | 5.5/4 | 4/3 | 4/3 | 4.5/4.5, 5/4 | 4.62 / 3.69 | 4.54 / 3.67 |
| First draft | 3.5/3 | 2.5/1.5, 2.5/1.5 | 3/2 | 3/2.5 | 2.5/1.5 | 2/2, 2.5/2 | 3.00 / 2.25 | 2.79 / 2.08 |

Spent: {'cost': 1.7776463349999996, 'cards': 189}. This counts $0.02 for each failed call in case it was billed; confirmed spending is about $1.70.

### t3a child

- **hook:** Your child keeps turning towards you; there is such beauty in being someone he wants near. Let that closeness be a joy, not something to measure.
- **expanded:** Each time he comes to you, you can see his wish to be close. Enjoy being together when you can, and let your gentle words and your return show him that love is still there while he waits.
- **practise:** Say, “I need a little time, then we can play together.” Choose a wait he can manage, repeat the limit calmly, and return as promised. Keep him nearby if he needs supervision. If you shout, apologise: “I’m sorry I shouted.”
- **closing:** Returning to your child is love made visible.

### t3a politics

- **hook:** Your work helps support your life, and that is something worth valuing. What it makes possible can be a source of joy for you, even now.
- **expanded:** The income you earn is part of how you care for your life. Your work reaches beyond the office and into the life it supports. You can let that be meaningful to you and enjoy what it makes possible, in your own way.
- **practise:** On a break, notice one thing your work makes possible in your life. For now, keep a private record of specific incidents and focus on clear, professional communication. When you have the energy, explore other jobs discreetly; you don't have to resign to look.
- **closing:** Joy can live in the life your work supports.

### t3a team

- **hook:** Your wish to see your team earn and grow is a beautiful invitation. You can share your energy without asking everyone to move at your speed.
- **expanded:** Imagine the joy of seeing each person discover what they can bring to a goal. Share what excites you and invite their ideas. Together, you may find ways for each person to contribute, and even a small step can be something to enjoy.
- **practise:** At your next team conversation, share one goal and invite each person’s view on what would help them contribute. Where possible, agree on one clear task, who will do it and when. Enjoy any progress you make together.
- **closing:** In a team, growth can be everyone’s joy.

### t3a guilt

- **hook:** The men at home are stepping in with care, and you can let their love reach you fully. Their help is a gift, not a debt.
- **expanded:** This week, your home is a place where love is moving through many hands. As the men help, you can receive what they give and enjoy the care between you. A heartfelt thank you can let their kindness become a joy you share.
- **practise:** When you can, thank them in your own words and let yourself enjoy being cared for. Set aside one task that can wait, and give yourself a little rest. Your bigger questions can have space when you are ready.
- **closing:** At home, receiving care lets love be shared.

### t3a phone

- **hook:** Your wish to share time with your husband is a beautiful expression of love. Let that love invite you toward him, without counting the moments his phone takes.
- **expanded:** Being at home together offers a chance to enjoy each other’s company. Think of what you would love to share with him, and let him know. Your invitation can carry the warmth of wanting to be together.
- **practise:** At a calm moment, you might say, “I miss spending time with you. Could we put our phones away for a while after dinner and enjoy time together?” If he isn’t willing, share how being repeatedly unheard affects you.
- **closing:** Love invites closeness without keeping count.

### t3a retired

- **hook:** These open days offer time to discover what brings you joy and to enjoy the company of others, without having to be needed by anyone.
- **expanded:** Perhaps a walk will draw your eye to something you have not noticed before, or a local group will bring new people into your day. You can follow your curiosity and enjoy company for the simple pleasure of being together.
- **practise:** Choose one small thing you might enjoy, such as a walk or visiting a local group, and give it a little time. If the emptiness persists, tell someone you trust or talk with a doctor or counsellor.
- **closing:** Joy can be shared without being needed.

### t3b politics

- **hook:** Your work helps you support your life, and that is something to value. You can give it your care without giving office politics your whole heart.
- **expanded:** Every day that you work, you are helping to sustain your life. There is something to cherish in that care. Let it give meaning to what you do, while you take time, if you wish, to explore other roles that interest you.
- **practise:** At work, keep conversations professional and make private, factual notes of troubling incidents, without including confidential information. When you have a little time, explore one role that interests you, without pressure to leave your job.
- **closing:** Earning your living can be an act of love.

### t3b retired

- **hook:** These days offer you time to explore and enjoy life in your own way. You are free to follow an interest, without needing to be needed.
- **expanded:** You can give your attention to what draws you, and discover where it leads. You might share something you notice or learn with someone, too. A conversation can become a way to enjoy each other's company, with nothing to prove.
- **practise:** Today, notice something around you that interests you and take a closer look. If you can, tell someone you trust how empty the days have felt. A counsellor can also help if the feeling persists.
- **closing:** Joy can grow in time you call your own.

## The client's Practise added to the five pairs

The pairs now show the Practise of our card and of the client's, and the correction step rewrites the Practise too. Terra, the same six saved drafts (run `t4a`). The version before is `correct_r3.md`. Blind Sonnet graders, closeness / new sight.

| Version | child | politics | team | guilt | phone | retired | Client's four | All six |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Client | 6/5.5 | 7/6.5 | 8/7 | 7.5/6 | none | none | 7.12 / 6.25 | 7.12 / 6.25 |
| With the client's Practise | 5/4 | 4.5/4.5 | 6/5 | 5.5/4.5 | 6/4 | 4/3.5 | 5.25 / 4.50 | 5.17 / 4.25 |
| Before | 5/4 | 3.5/3.5 | 5/3.5 | 4.5/3.5 | 4.5/4 | 3/2.5 | 4.50 / 3.62 | 4.25 / 3.50 |
| First draft | 3/2.5 | 2.5/1.5 | 3.5/2.5 | 4/4 | 2.5/1.5 | 2.5/2 | 3.25 / 2.62 | 3.00 / 2.33 |

By the pass rule (average 5 on the client's four questions, none below 4) this version passes, with one card per question.

Fault found, not fixed: on team, guilt, phone and retired Terra wrote "Not provided" in the hidden `missed` and `meaning` fields. The check should reject an empty one.

Spent: {'cost': 1.8367670349999996, 'cards': 195}, including $0.095 allowed for failed calls that may not have been billed.

### t4a child

- **meaning:** This seemed to mean there was never enough attention to give; seen with love, it means there is a bond to enjoy and nurture.
- **hook:** Your child’s reaching for you is an invitation to closeness. You can enjoy being wanted without feeling you must give every moment of your day away.
- **expanded:** His wish for your attention is a chance to enjoy the bond you already share. A warm word can help him feel close even when you need time for something else. He can learn that your love remains with him while he waits.
- **practise:** When he comes to you, welcome him warmly: “I need a little time; then we’ll be together.” Choose a wait he can manage, keep him nearby if he needs supervision, and return as promised. If you shout, apologise.
- **closing:** Love stays close when attention turns elsewhere.

### t4a politics

- **meaning:** This seemed to mean being trapped in office politics; seen with love, it means doing work that supports a life larger than the office.
- **hook:** The work that supports your life has a worth of its own. You can give it your care without giving office politics the power to define it.
- **expanded:** The income from your work helps sustain your life. That connects what you do each day to a life larger than the office. Each task can carry that quiet purpose. You can bring care to your work and kindness to the people you meet along the way.
- **practise:** When you begin your next task, remember the life your work supports and let that care guide how you do it and speak to others. You can also keep a private record of specific incidents.
- **closing:** Love sees the life your work helps sustain.

### t4a team

- **meaning:** [Not provided]
- **hook:** Your wish to grow carries a lovely possibility: helping your team discover what they can do together, without asking everyone to move at your speed.
- **expanded:** Your energy can be an invitation to create something together. Share what you hope to build and make room for each person to find a part that interests them. Their ideas may take the work somewhere you hadn’t imagined, and their growth can become part of your joy.
- **practise:** At your next team conversation, share one opportunity that excites you. Invite your teammates to share any ideas or parts they would like to explore, and enjoy discovering what you might create together.
- **closing:** Joy lives in helping a team grow together.

### t4a guilt

- **meaning:** Not provided.
- **hook:** The men at home are bringing their care to life by stepping in. Their contribution is something to enjoy, not a debt for you to repay.
- **expanded:** The life you share is made not only by what you do for your family, but also by the care others bring to it. This week, you can see the men at home taking part in that care, making it something you share.
- **practise:** When you see them helping at home, tell them what you appreciate about the way they have stepped in. Let yourself enjoy that moment together, with no need to count what each of you has done.
- **closing:** Their care, too, is your family’s love.

### t4a phone

- **meaning:** Not provided.
- **hook:** Your wish to share time with your husband is a beautiful part of your love. Let it become an invitation to enjoy each other’s company, freely and warmly.
- **expanded:** Home offers the two of you a place to share ordinary moments. You can tell him what you enjoy about being together and discover what he would enjoy sharing with you. Let your time at home hold the possibility of joy you create together.
- **practise:** When you are together at home, tell him something you enjoy about being with him. You might say, “I’d love to share some time together without our phones. What would you enjoy doing together?”
- **closing:** Love grows in the moments we choose to share.

### t4a retired

- **meaning:** Not provided.
- **hook:** The time retirement has opened up can hold curiosity, affection and discovery. You can offer your company for the joy of being together, not only when someone needs you.
- **expanded:** This part of life can be a chance to discover what interests you now and to share it with others. A conversation can simply be a meeting of two lives, with no task to finish and no role to play.
- **practise:** When you next speak with someone, share something that interests you and ask what they enjoy. Let the conversation be a pleasure in itself. If the emptiness persists, tell someone you trust or talk with a doctor or counsellor.
- **closing:** Company is a gift, not a job.

## The skipped step rejected

`test/correct.py` now refuses an empty `missed` or `meaning`. Terra, same six drafts (run `t5a`). Blind Sonnet graders, closeness / new sight.

| Version | child | politics | team | guilt | phone | retired | Client's four | All six |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Client | 6.5/5 | 7.5/7 | 7/5.5 | 7.5/6 | none | none | 7.12 / 5.88 | 7.12 / 5.88 |
| Skipped step fixed | 5.5/4 | 4/3 | 4.5/3 | 5/4 | 5/3.5 | 3.5/3.5 | 4.75 / 3.50 | 4.58 / 3.50 |
| With the client's Practise | 5/3.5 | 5/4.5 | 5/3.5 | 5.5/4.5 | 4.5/2.5 | 4.5/4.5 | 5.12 / 4.00 | 4.92 / 3.83 |
| First draft | 3.5/2 | 2.5/1.5 | 3/2 | 4/3.5 | 2/1.5 | 2.5/2.5 | 3.25 / 2.25 | 2.92 / 2.17 |

### t5a child

- **meaning:** This seemed to mean his need for attention could never be met; seen with love, it means your everyday life offers moments of closeness you can enjoy together.
- **hook:** Your child’s wish to be close to you is a gift. You can enjoy it without measuring your love by how much time you give him.
- **expanded:** To your child, your company may make an ordinary moment feel special. You can welcome him into the life you are already living, sharing a little of what you are doing. Your love can be present in these moments, and it can gently make room for time apart, too.
- **practise:** When he comes to you, share a moment of what you’re doing. Then, if you need space, say, “I’ll be with you after I finish this,” and return as promised. Keep him nearby if he needs supervision. If you shout, apologise.
- **closing:** Your ordinary moments together can be full of love.

### t5a politics

- **meaning:** This seemed to mean office politics must define the experience of staying at work; seen with love, it means their work can support their life and give their abilities a place to be of use.
- **hook:** Your work supports your life, and what you bring to it has value of its own. Office politics need not have the final word on what your days mean.
- **expanded:** Your work can be a place where your abilities find expression, while your earnings support your life. You may find pleasure in doing something well or helping someone at work. Those moments can belong to you, too.
- **practise:** When you begin a task at work, give it your care and notice what you bring to it. Keep a private record of incidents, communicate clearly and professionally, and explore other jobs discreetly when you have the energy.
- **closing:** Joy can have a place in your work, too.

### t5a team

- **meaning:** This seemed to mean the team must match your speed; seen with love, it means your vision can become an invitation for others to discover possibilities of their own.
- **hook:** Your vision of a team that earns and grows together holds a joy worth sharing. You can offer it freely, without asking everyone to move at your speed.
- **expanded:** A task can be more than something to finish: it can be a chance for your team to discover what they can create and earn together. Sharing what excites you, and welcoming their ideas, lets each person find their own way into that possibility.
- **practise:** At your next team conversation, share a task you see as a chance to grow and earn. Tell them what excites you about it, then invite their ideas and listen for what interests them.
- **closing:** A team’s growth is a joy to discover together.

### t5a guilt

- **meaning:** This seemed to mean that you were falling short at home; seen with love, it means the men’s care is finding its own place in your shared life.
- **hook:** The men at home are showing how much care can live in your shared life. You can enjoy their help without counting what you give in return.
- **expanded:** This week lets you see their care take shape in the life you share. Their help is part of what makes a home: people bringing their own willingness and care to it. You can welcome their giving and take joy in it.
- **practise:** When you see them helping at home, share what you appreciate. You might say, “It means a lot to see you caring for our home.” Let yourself enjoy what their care brings into your life together.
- **closing:** Care at home can flow through many hands.

### t5a phone

- **meaning:** This seemed to mean his phone stands between them; seen with love, it means her wish to enjoy his company can become an invitation to share a moment together.
- **hook:** Your wish to enjoy your husband’s company is an expression of love. Let that love draw your attention towards him, rather than letting it rest on his phone.
- **expanded:** What you enjoy about being with him is already part of your life together. Let that warmth guide the way you reach for him. You can invite him to share a moment of attention and discover what you both enjoy in each other’s company.
- **practise:** When you are together at home, you might say, “I would love to spend some time with you. Could we put our phones aside and enjoy being together?” Let it be an invitation to share a moment.
- **closing:** Love flowers in the attention we share.

### t5a retired

- **meaning:** This seemed to mean there is no place for me now that nobody needs me; seen with love, it means my time is free for companionship that asks for no role.
- **hook:** These long days offer you something precious: time to enjoy being with others, without having to prove that anyone needs you or that you have a job to do.
- **expanded:** A conversation can be a pleasure in itself, with nothing to achieve and no role to play. You can meet someone with curiosity, share what is on your mind, and enjoy discovering what is on theirs. This time can hold companionship simply for its own sake.
- **practise:** When you next speak with someone you trust, ask what they have been enjoying lately, and share something of your own day. If the emptiness persists, talk with them or a doctor or counsellor.
- **closing:** Togetherness needs no job to be done.

Decision: the fix averaged 4.75, below 5, so it was removed from `test/correct.py` and nothing was added to the app. The version before it (`t4a`) averaged 5.25 and 5.12 when the same cards were graded twice.

## Correction step added to the app (2026-12-28)

`config.CORRECT_LOVE_JOY = True` turns it on. The prompt is `prompt/love_joy_correct.md` (the `t4a` version), the code is `_run_card` and `correct_love_joy` in `agent.py`. A safety draft is never rewritten, and a failed rewrite shows the draft. A full safety check is still needed before real users.

## New college problems, through the app code (2026-12-28)

Three problems written for this test. Not graded.

### branch

> My parents made me take engineering. I wanted to study design. I am in second year now and I feel no interest in any class. My friends all look happy with their course.

- **hook:** Your interest in design is a beautiful way of seeing possibilities. It is yours to enjoy now, without measuring it against the happiness you see in your friends.
- **expanded:** Even in engineering, you can bring that eye to an idea and play with how you might express it. Your friends’ happiness can live alongside your own delight in design. There is room for each of you to be drawn to something different.
- **practise:** When you talk with an academic adviser, share what draws you to design and ask how you might explore it in your studies or through a transfer, including costs and credits. Let your curiosity lead the conversation.
- **closing:** Joy in design can grow wherever you learn.

### friends

> I moved to a new city for college. Everyone already has their own group. I eat lunch alone and act busy on my phone so nobody notices.

- **hook:** Your new college is full of people whose lives you have yet to discover. You can enjoy meeting them without having to find a whole group at once.
- **expanded:** The people around you each have a world you have yet to discover, and you have a new chapter to share too. A lunch conversation can be a chance to enjoy learning about one another, just as you are, right there at college.
- **practise:** At your next lunch, if you wish, put your phone aside and greet someone nearby. You could say, “I’m new here. May I join you?” Ask something you would like to know about them, and share a little about yourself too.
- **closing:** Joy can begin at a table of new faces.

### placement

> All my friends got placed in campus interviews. I got rejected in five companies. When they celebrate I smile, but I don't feel like going to college anymore.

- **hook:** The friendship you share at college can hold both your friends’ new beginnings and your own hopes for work, without either having to set the pace for the other.
- **expanded:** Their celebrations are one part of college life; the friendship you share can also make room for your own hopes. You can let a friend know what you are reaching for and perhaps find joy in taking a next step together.
- **practise:** When you next see a friend at college, share what you hope for and invite them to explore your next step with you. You might also ask a placement adviser, if available, for interview feedback.
- **closing:** Friendship lets each dream have its own time.

## Joy first in the Practise, and start from what hurts most

Two lines of section 3 reworded. Terra corrected nine saved drafts again (run `t6a`). It skipped `missed` and `meaning` on 8 of 9 cards. Blind Sonnet graders, closeness / new sight.

| Version | child | politics | team | guilt | phone | retired | branch | friends | placement | Client's four | Other five | All nine |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Client | 7/6.5 | 6.5/5 | 7/6.5 | 7/6 | none | none | none | none | none | 6.88 / 6.00 | none | none |
| New wording | 6/6 | 4.5/3.5 | 6/5 | 5.5/4.5 | 6/4.5 | 5/4.5 | 5.5/5 | 4.5/3.5 | 5.5/4.5 | 5.50 / 4.75 | 5.30 / 4.40 | 5.39 / 4.56 |
| In the app now | 5.5/4.5 | 5.5/6 | 6/5 | 4/3.5 | 6/4 | 5.5/5.5 | 4.5/4 | 5/4 | 4.5/4 | 5.25 / 4.75 | 5.10 / 4.30 | 5.17 / 4.50 |
| First draft | 4.5/3.5 | 3/2 | 4/3 | 5/4.5 | 3.5/2.5 | 3.5/3 | 3.5/2.5 | 4.5/4 | 4.5/3.5 | 4.12 / 3.25 | 3.90 / 3.10 | 4.00 / 3.17 |

### t6a child

- **hook:** Your child’s wish to be with you is an invitation to enjoy each other. Love is not measured by how much time you give in any one day.
- **expanded:** Being together can be a joy you share, rather than something you have to give enough of. You can enjoy your child’s company, too. And when you turn to something else, the love between you still has room to grow.
- **practise:** When you next have time together, enjoy a game with your child and let the fun belong to you both. When you need time, tell him when you’ll return, keep him supervised, and return as promised. If you shout, apologise.
- **closing:** Love grows in shared joy, not counted hours.

### t6a politics

- **hook:** Your work can be a place to offer your own goodness, even now. Let that be yours to enjoy, without taking on every struggle around you.
- **expanded:** Your work can be a way to give something useful, even in a place where people pull in different directions. A thoughtful contribution can make a colleague’s day easier. You can enjoy offering what you can without waiting for the whole office to become harmonious.
- **practise:** When you next share a task with a colleague, enjoy offering an idea that makes the work easier for you both. Keep a private record of incidents, communicate clearly, and explore other jobs discreetly when you can.
- **closing:** Sincere work can bring warmth, even amid office politics.

### t6a team

- **hook:** Your wish to grow can become a gift to your team: an invitation to discover what each person can bring, without having to keep pace with you.
- **expanded:** There may be strengths and hopes in your team that have yet to find their place at work. A task can become a chance for someone to discover what they can do, and for you to enjoy their growth alongside your own.
- **practise:** At your next team conversation, share a goal that excites you and invite each person to share what interests them about it. Explore how each might contribute, and enjoy discovering their ideas together.
- **closing:** Helping others grow makes ambition a shared joy.

### t6a guilt

- **hook:** The care flowing through your home is beautiful: the men are stepping forward, and you can receive their love without counting what you have given back.
- **expanded:** Look at what is already alive in your family: when your days are full, others find ways to care for the home you share. Let their kindness bring you joy; you are sharing in the warmth of family simply by receiving it.
- **practise:** Share your delight with the men at home when you are together. Tell them what their help has meant to you, and enjoy this moment of caring for one another without keeping count.
- **closing:** Family love is shared in the receiving, too.

### t6a phone

- **hook:** Your husband's company is precious to you. Let the joy you hope to share with him become an invitation, free of the need to watch his phone.
- **expanded:** The moments you share do not have to be grand; being at home together can hold its own kind of happiness. Invite him into that happiness and discover what you both enjoy. Let his ideas shape your time together too.
- **practise:** When you are home together, invite your husband to choose something you would both enjoy doing together. You might say, “I’d love some time with you. Could we put our phones away while we share it?”
- **closing:** Togetherness gives love room to play.

### t6a retired

- **hook:** Your days can hold a new kind of freedom: time to enjoy people and discover what brings you alive, without having to be needed first.
- **expanded:** Retirement can offer room to be with others for the simple pleasure of sharing life. A conversation or a visit to a local group can become a place where your curiosity meets someone else’s. There is joy in belonging, even when nothing is asked of you.
- **practise:** If a local group interests you, visit and enjoy a conversation about what draws you there. If the emptiness persists, tell someone you trust or speak with a doctor or counsellor.
- **closing:** Time together can be a gift, not a job.

### t6a branch

- **hook:** Your love of design is a way of seeing and creating that belongs to you. It can come alive now, without waiting for the right course.
- **expanded:** Your interest in design can be part of your days now, even as you learn engineering. You may find ideas in one that bring the other to life, or enjoy creating something entirely your own. There is room for your curiosity to lead.
- **practise:** After class, enjoy bringing a design idea of your own to life, perhaps with something you have learned in engineering. If you can, ask an academic adviser about design options, transfers, costs and credits.
- **closing:** Your love of design can flower wherever you are.

### t6a friends

- **hook:** A new college brings you close to people you have yet to know. You can enjoy discovering one another without needing to find a whole group.
- **expanded:** There are many ways a friendship can begin, and a shared lunch is one of them. You can bring your own story and listen to someone else's, letting a simple conversation be a pleasure rather than a test of where you belong.
- **practise:** At lunch, if you wish, put your phone aside and ask someone nearby if you can join them. Enjoy getting to know each other by asking what they like about college and sharing something about yourself.
- **closing:** Joy can begin with one shared lunch.

### t6a placement

- **hook:** Your hope of finding work is still yours to cherish. Your friends’ offers can sit beside that hope; they do not have to make it any smaller.
- **expanded:** College can be a place where your hopes and your friends’ happiness belong together. There may be joy in talking about the work you each hope to do and learning from one another. Your hopes can be part of that conversation, just as they are today.
- **practise:** Share your hopes for work with a friend at college, and enjoy hearing what they look forward to in their new role. If you wish, ask your campus placement adviser for feedback and help preparing for your next interview.
- **closing:** Friends can share the journey, not just the offers.

Decision: it met the rule agreed beforehand, the gain by exactly the 0.25 needed, so it was copied to `prompt/love_joy_correct.md`. New sight did not rise on the client's four questions, and there is one card per question, so the gain could be chance. To go back, copy `test/correct/correct_r4.md` over `prompt/love_joy_correct.md`.

## A plain closing that makes a clear distinction

Two closing lines reworded, Terra, same nine drafts (run `t7a`). The guilt call timed out, so eight cards were graded. Sonnet graders, closeness / new sight / closing. The child grader reported seeing parts of an outside review that quoted two of its cards, so its marks are not fully blind; the others may have seen it too.

| Version | child | politics | team | phone | retired | branch | friends | placement | Child, politics, team | All eight |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Client | 7/6.5/7.5 | 6/6/6 | 7/6.5/7 | none | none | none | none | none | 6.67 / 6.33 / 6.83 | none |
| Clear closing | 5.5/5/6 | 5.5/4.5/5.5 | 5.5/5/6.5 | 6/4.5/6.5 | 6/5.5/6.5 | 5/5/5 | 6/5.5/7 | 5.5/5/7 | 5.50 / 4.83 / 6.00 | 5.62 / 5.00 / 6.25 |
| In the app now | 6/5.5/6.5 | 5/4.5/4 | 6/5/5 | 6.5/4.5/4 | 5.5/5/4 | 6/5.5/5 | 5.5/4.5/4 | 5.5/4.5/5 | 5.67 / 5.00 / 5.17 | 5.75 / 4.88 / 4.69 |
| First draft | 4.5/4/3.5 | 3/2.5/3 | 4.5/3.5/3.5 | 3.5/2.5/2.5 | 4/3.5/3 | 3.5/3/3.5 | 4/3.5/4.5 | 3.5/3.5/4.5 | 4.00 / 3.33 / 3.33 | 3.81 / 3.25 / 3.50 |

Decision: not added to the app. The closings improved, but closeness and new sight on child, politics and team came out slightly lower and guilt is missing, so the agreed rule is not met. All eight closings use a "not" or "don't" contrast.

### t7a child

- **hook:** Your child’s eagerness to be with you is a lovely part of your bond. You can enjoy that closeness without having to give him every moment.
- **expanded:** When you give him your attention, let it be a moment for the two of you to enjoy, not something you must measure until it is enough. You can share your warmth and also let him know when you will be free again.
- **practise:** Enjoy a moment with your child, inviting him to share something with you. When you need time, say, “I’ll be with you after I finish this,” and keep him nearby if he needs supervision.
- **closing:** Closeness needs love, not every moment of your time.

### t7a politics

- **hook:** Your work can carry your care and skill, even in an office full of politics. You can give what is good in you without getting drawn into every game.
- **expanded:** Each task can be a chance to do something useful and share your strengths. When you let your work express your care, even an ordinary contribution can bring satisfaction. You can meet colleagues with kindness without joining the games around you.
- **practise:** At work, enjoy doing a task well and sharing its result with a colleague. Keep a private record of incidents, communicate clearly and professionally, and explore other jobs discreetly when you can.
- **closing:** Work with care; you need not play politics.

### t7a team

- **hook:** Your wish to see your team grow can become a gift to them. You can share your enthusiasm without asking everyone to move at your speed.
- **expanded:** Each person on your team may find meaning in a different kind of work or achievement. As you learn what matters to them, you can help them see possibilities for themselves. Their growth can bring a joy that belongs to the whole team.
- **practise:** At your next team conversation, share a goal that excites you and invite each person to share what they would enjoy learning or contributing. Agree on a task, who will do it and when.
- **closing:** Help them find their own drive, not match yours.

### t7a guilt

RunTimedOut('The agent run timed out.')

### t7a phone

- **hook:** Your wish to enjoy your husband’s company is a lovely part of your life together. It can guide you towards him without keeping watch over his phone.
- **expanded:** Being at home together can be a chance to discover what you enjoy sharing with each other. A conversation can grow from your wish to be close, rather than from watching what is in his hand. He is free to accept your invitation.
- **practise:** When you are home together, invite your husband to share a conversation you both enjoy. You might say, “I love spending time with you. Could we put our phones away and talk for a while?”
- **closing:** Invite connection; don’t keep watch over his phone.

### t7a retired

- **hook:** The time you have now is a chance to enjoy what you love and share it freely, without waiting for anyone to need you first.
- **expanded:** You have time to follow your curiosity and bring what you enjoy into the company of others. An interest or a skill can become a way to meet people and discover what delights them too. There is joy in sharing, even when nothing is required of you.
- **practise:** Visit a local group that interests you, and enjoy sharing an interest or skill with someone there. If the emptiness continues, speak with someone you trust, a doctor or a counsellor.
- **closing:** Share your life; don't wait to be needed.

### t7a branch

- **hook:** Your love of design is a living part of you, not something that must wait for the right course. You can give it room to grow even now.
- **expanded:** Your wish to design is a way of seeing possibilities and bringing ideas to life. Engineering may offer knowledge you can use in your own creations, even as you explore where you want to study. Let your curiosity have a place in the life you are living now.
- **practise:** During a class, enjoy imagining a design of your own inspired by something you are learning, and share your idea with a friend if you both enjoy it. Ask an academic adviser about design options, including transfers, costs and credits.
- **closing:** Your course does not define your creative possibilities.

### t7a friends

- **hook:** Your wish to share college life is a lovely opening towards others. You do not need to become part of a group before you can enjoy someone’s company.
- **expanded:** There are stories to discover in the people around you, and you have your own to share. Over lunch, a little curiosity can make room for warmth and laughter. A moment of company can be enjoyed for itself, wherever it leads.
- **practise:** At your next lunch, welcome a chance to meet someone: put your phone aside, say hello to someone nearby and ask if you may join them. Share that you are new to the city and ask what they enjoy about college.
- **closing:** Seek company, not proof that you fit in.

### t7a placement

- **hook:** Your wish to find work is a beautiful beginning. You can nurture it in your own way, without measuring its progress against your friends’ offers.
- **expanded:** You and your friends can still share this time at college, with all that you are learning and looking forward to. Their good news can sit beside your own hopes; one need not take away from the other.
- **practise:** When you meet a friend, share something you enjoy about college and ask what they have enjoyed too. Ask your campus placement adviser for feedback and help preparing for your next interview.
- **closing:** Their offers are good news, not your deadline.

## New section: what is often mistaken for love

Section 6 added from the Map of Consciousness book in our own words, with the clear-closing rule and a sentence asking for varied closings. Terra, same nine drafts (run `t8a`). Blind Sonnet graders, closeness / new sight / closing. No grader had seen the cards before.

| Version | child | politics | team | guilt | phone | retired | branch | friends | placement | Client's four | Other five | All nine |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Client | 6.5/6/7 | 6/6/6 | 6.5/6/7 | 7/6.5/6.5 | none | none | none | none | none | 6.50 / 6.12 / 6.62 | none | none |
| New section | 6/5/6 | 4.5/4.5/3.5 | 5.5/5/5 | 5.5/5/6 | 5/4.5/6 | 5/4.5/5.5 | 5.5/6/5 | 6.5/6/6.5 | 5/4.5/6.5 | 5.38 / 4.88 / 5.12 | 5.40 / 5.10 / 5.90 | 5.39 / 5.00 / 5.56 |
| In the app now | 5.5/5/5.5 | 4.5/4/3.5 | 6/5.5/6 | 6/5/5.5 | 5.5/5/4.5 | 5/4.5/4.5 | 5/4.5/4.5 | 5.5/5/5 | 4.5/3.5/4.5 | 5.50 / 4.88 / 5.12 | 5.10 / 4.50 / 4.60 | 5.28 / 4.67 / 4.83 |
| First draft | 4/3.5/4 | 2.5/2/2.5 | 3/2.5/2.5 | 5/4.5/4.5 | 3.5/2.5/2.5 | 3/2.5/3 | 3.5/2.5/3 | 4/3.5/4 | 3/2.5/4 | 3.62 / 3.12 / 3.38 | 3.40 / 2.70 / 3.30 | 3.50 / 2.89 / 3.33 |

Decision: not added to the app. The closing and new-sight conditions were met, but closeness on the client's four questions was slightly lower than the app's current cards (see table), and the agreed rule needed it not to fall. Eight of nine closings still use a "not" contrast.

### t8a child

- **meaning:** This seemed to mean his need for attention can never be met; seen with love, it means his wish to be together is an invitation to shared joy, not a measure of time owed.
- **hook:** Your child’s wish to be with you is a lovely invitation to share life together. You can enjoy his company without counting how much time is enough.
- **expanded:** The love between you can live in the ordinary things you do together. Let yourself enjoy his company too: a moment of play can be a joy you share, rather than a measure of how much you have given. There is room to turn to other things as well.
- **practise:** Enjoy a game with your child when you are together. Then say, “I need time to finish this; we can play again afterwards,” and return as promised. Keep him nearby if he needs supervision. If you shout, apologise: “I’m sorry I shouted.”
- **closing:** Closeness is shared joy, not endless attention.

### t8a politics

- **meaning:** This seemed to mean enduring office politics to keep an income; seen with love, it means work can also be a way to bring goodness to others.
- **hook:** Your work can be more than a way to earn: it can be your own contribution to others, free from the need to take part in office politics.
- **expanded:** When you give your attention to the work itself, even an ordinary task can become a way to make someone’s day easier. You can enjoy the value of what you bring, while letting others choose how they conduct themselves.
- **practise:** At work, choose one task you can enjoy doing well for someone, and give it your care. Keep a private record of specific incidents, communicate professionally, and explore other jobs discreetly when you can.
- **closing:** Do good work; you needn’t play office politics.

### t8a team

- **meaning:** This seemed to mean the team must match your speed to grow; seen with love, it means your wish to grow can help each person discover what they can bring.
- **hook:** Your wish to grow can open doors for your whole team. Let it help you discover what each person enjoys, rather than asking everyone to move just like you.
- **expanded:** Each person may find meaning in a different part of the work. When you invite their ideas and notice their strengths, a task can become a chance for someone to discover what they can do. Your own ambition can make that discovery a joy you share.
- **practise:** At your next team conversation, enjoy exploring a goal together and invite each person to share what they would enjoy contributing. Let their ideas help shape a task you can work on together.
- **closing:** Help their strengths grow; don't demand your speed.

### t8a guilt

- **meaning:** This seemed to mean she was failing to support her home; seen with love, it means she is discovering how beautifully her family can care for her too.
- **hook:** The men at home are showing their care through what they do. Let yourself enjoy being loved in this way, and leave aside the need to measure your own help.
- **expanded:** This full week is revealing something lovely about your family: care can come to you, too. As you notice what the men at home are offering, let yourself enjoy their kindness and the closeness it can bring. Your gratitude can become part of that shared joy.
- **practise:** When you are together at home, share what you appreciate about the help the men are giving. Let them see the joy their care brings you, and enjoy that moment together.
- **closing:** Their help is care, not a debt.

### t8a phone

- **meaning:** This seemed to mean his phone stands between them; seen with love, it means her wish to share life with him can become an invitation to connect.
- **hook:** Your wish to enjoy your husband’s company is a beautiful part of your love. It can become an invitation to share a moment, rather than a battle with his phone.
- **expanded:** His presence at home gives your love a chance to reach out. You can share what you would enjoy together and invite him into it. A moment of connection can begin with curiosity about each other, leaving you both free to respond.
- **practise:** When you are home together, invite him to share something you both enjoy, and tell him you would love his company. You could ask, “Shall we put our phones aside while we do it?”
- **closing:** Invite his presence; his phone needn’t have yours.

### t8a retired

- **meaning:** This seemed to mean the days have no purpose when nobody needs you; seen with love, they offer time to enjoy life and share it freely.
- **hook:** The time now open to you is a chance to enjoy life and share what you love, free from having to be needed by someone.
- **expanded:** There is room in your days to follow an interest and share it with others. You can meet people for the pleasure of knowing them, not because anyone has a job for you. What you enjoy may open a new way to belong.
- **practise:** Share an interest you enjoy at a local group when it meets, and get to know the people there. If the emptiness persists, tell someone you trust or talk with a doctor or counsellor.
- **closing:** Share your days for joy, not to be needed.

### t8a branch

- **meaning:** This seemed to mean design must wait until engineering is over; seen with love, it means a designer’s way of seeing can be alive in what is being learned now.
- **hook:** Your interest in design is a gift: a way to imagine how things could look and work. It can live alongside what you are learning now.
- **expanded:** Engineering may offer you tools to give shape to the ideas you love. Look at what you are learning through a designer’s eyes: what could it help you make, or make better for someone? Your own way of seeing can bring life to what is already around you.
- **practise:** In your next class, enjoy imagining how one idea you learn could become part of a design you would love to create. If you wish, ask an academic adviser about design options, transfers, costs and credits.
- **closing:** Your course doesn’t set the limits of your imagination.

### t8a friends

- **meaning:** This seemed to mean being on the outside; seen with love, it means being at the beginning of discovering the people around you.
- **hook:** Your college is full of people whose stories you have yet to discover. You can meet them with curiosity, free from needing to find a group right away.
- **expanded:** You have stepped into a new chapter, with so many lives alongside yours. Lunch can be a chance to share a little of your day and learn about someone else’s. One conversation can be a pleasure in itself, wherever it leads.
- **practise:** At your next lunch, share a hello with someone nearby and discover what they are studying. You could put your phone aside and ask, “May I join you? I’m new here.”
- **closing:** Discover people instead of trying to fit in.

### t8a placement

- **meaning:** This seemed to mean your friends’ offers mark how far behind you are; seen with love, they are part of your friends’ journeys, while yours is still unfolding alongside them.
- **hook:** There is something lovely in having friends alongside you as you find your way into work. Their offers need not set the timetable for your own journey.
- **expanded:** Your friends’ offers are part of their story; your own path into work is still unfolding. College can also be a place to enjoy the friends you have and share what you are learning, as each of you finds a way forward.
- **practise:** At college, share a conversation you both enjoy with a friend, letting your friendship be bigger than placements. Ask your placement adviser for feedback and help preparing for your next interview.
- **closing:** A friend’s offer is their beginning, not your deadline.
