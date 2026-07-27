"""
F.R.I.D.A.Y - Voice Assistant with Emotion-Aware Speech
--------------------------------------------------------
Complete, working version of the original script.

Bugs fixed vs. the version you pasted:

1. `track_emotion_phrases(text)` was CALLED in speakbasic() but never
   DEFINED anywhere in the file - this would crash with a NameError
   every single time speak() ran. Replaced with the real keyword
   detector, detect_emotion().
2. `detect_emotion()` used `word in text_lower`, so "sad" matched
   inside "saddle". Now uses word-boundary regex.
3. `get_emotion()` had duplicate/unreachable elif branches (two
   `0.5<=sentiment<0.6` ranges, two `-0.1<sentiment<0.05` ranges) -
   the second branch in each pair could never run. Ranges are now
   unique, non-overlapping, and cover -1.0 to 1.0.
4. The second number in each emotion tuple is used as pyttsx3's
   `volume`, which must be between 0.0 and 1.0 - the original had
   values like 1.5 and 1.4, which are invalid. All volumes are now
   clamped to that range.
5. Keyword lists expanded from a single word per emotion to dozens
   of synonyms/phrases per emotion (see comments below).

Everything else (speak, speakbasic, print_animated_message, threading
setup) is unchanged in structure/behavior from your version.
"""

import re
import sys
import time
import threading
import pyttsx3
from textblob import TextBlob


# ----------------------------------------------------------------------
# 1. KEYWORD DICTIONARIES
# ----------------------------------------------------------------------
love_keywords = [
    'love', 'in love', 'loving', 'romance', 'romantic', 'affection',
    'affectionate', 'passion', 'passionate', 'adoration', 'adore',
    'devotion', 'devoted', 'warmth', 'infatuation', 'infatuated',
    'desire', 'attraction', 'attracted', 'yearning', 'yearn',
    'admiration', 'enchantment', 'enchanted', 'sweetheart', 'heartfelt',
    'tender', 'tenderness', 'embrace', 'cherish', 'butterflies',
    'sweetness', 'amorous', 'woo', 'serenade', 'hug', 'kiss', 'kissed',
    'lover', 'connection', 'affinity', 'magnetic pull', 'beloved',
    'enamored', 'darling', 'heartwarming', 'heartstrings', 'soulmate',
    'crush on', 'head over heels', 'smitten', 'my heart melts',
    'can\'t stop thinking about', 'i love you', 'i adore you'
]

excitement_keywords = [
    'excited', 'excitement', 'thrilled', 'thrilling', 'pumped',
    'stoked', 'hyped', 'hyped up', 'can\'t wait', 'buzzing',
    'exhilarated', 'exhilarating', 'electrified', 'fired up',
    'psyched', 'giddy', 'on the edge of my seat', 'so ready for this',
    'butterflies in my stomach', 'adrenaline', 'amped'
]

ecstatic_keywords = [
    'ecstatic', 'euphoric', 'euphoria', 'overjoyed', 'over the moon',
    'on top of the world', 'in seventh heaven', 'walking on air',
    'on cloud nine', 'bursting with joy', 'jumping for joy',
    'could not be happier', 'happiest i have ever been'
]

joyful_keywords = [
    'joyful', 'joyous', 'joy', 'elated', 'elation', 'blissful', 'bliss',
    'radiant', 'beaming', 'overflowing with happiness', 'delightful',
    'delighted', 'delight', 'gleeful', 'glee', 'jubilant', 'jubilation',
    'rejoicing', 'triumphant'
]

happy_keywords = [
    'happy', 'happiness', 'glad', 'cheerful', 'cheery', 'sunny',
    'upbeat', 'positive', 'smiling', 'smile', 'grinning', 'grin',
    'laughing', 'laugh', 'chuckling', 'wonderful', 'fantastic',
    'awesome', 'amazing', 'great mood', 'good mood', 'feeling good',
    'feeling great', 'thriving', 'bubbly', 'chipper', 'jolly', 'merry',
    'playful', 'lighthearted', 'in high spirits', 'can\'t stop smiling',
    'having a great day', 'today has been wonderful', 'i am thrilled',
    'life is good', 'feeling blessed'
]

calm_keywords = [
    'calm', 'peaceful', 'peace', 'relaxed', 'relaxing', 'at ease',
    'tranquil', 'tranquility', 'serene', 'serenity', 'chill', 'chilled',
    'mellow', 'unbothered', 'centered', 'grounded', 'zen',
    'nothing to worry about', 'stress-free', 'quiet mind'
]

content_keywords = [
    'content', 'contentment', 'satisfied', 'satisfaction', 'fulfilled',
    'fulfilling', 'comfortable', 'settled', 'at peace with', 'pleased',
    'pleasant', 'pleasing', 'gratified', 'okay with how things are'
]

hope_keywords = [
    'hope', 'hopeful', 'hoping', 'optimistic', 'optimism', 'looking up',
    'things will get better', 'silver lining', 'faith that',
    'confident it will work out', 'bright future', 'looking forward to'
]

gratitude_keywords = [
    'grateful', 'gratitude', 'thankful', 'thanks to', 'blessed',
    'appreciate', 'appreciative', 'appreciation', 'means a lot to me',
    'so thankful', 'counting my blessings'
]

pride_keywords = [
    'proud', 'pride', 'accomplished', 'accomplishment', 'achieved',
    'achievement', 'i did it', 'so proud of myself', 'sense of pride',
    'triumph'
]

confidence_keywords = [
    'confident', 'confidence', 'self-assured', 'i can do this',
    'capable', 'empowered', 'empowering', 'i believe in myself',
    'unstoppable', 'i got this'
]

surprise_keywords = [
    'surprised', 'surprise', 'shocked', 'shocking', 'astonished',
    'astonishing', 'stunned', 'speechless', 'i can\'t believe it',
    'no way', 'wow that is unexpected', 'caught off guard',
    'didn\'t see that coming', 'jaw dropped'
]

curiosity_keywords = [
    'curious', 'curiosity', 'intrigued', 'intriguing', 'fascinated',
    'fascinating', 'wonder if', 'i wonder', 'interested in learning',
    'want to know more'
]

confusion_keywords = [
    'confused', 'confusion', 'puzzled', 'puzzling', 'baffled',
    'bewildered', 'lost', 'don\'t understand', 'unsure what is happening',
    'not sure what to think', 'mixed up', 'perplexed'
]

fear_keywords = [
    'afraid', 'fear', 'fearful', 'scared', 'scary', 'terrified',
    'terrifying', 'frightened', 'frightening', 'petrified', 'spooked',
    'dread', 'dreadful', 'horrified', 'panic', 'panicking'
]

anxious_keywords = [
    'anxious', 'anxiety', 'nervous', 'nervousness', 'uneasy', 'unease',
    'on edge', 'jittery', 'apprehensive', 'worried', 'worry', 'worrying',
    'nail-biting', 'nerve-wracking', 'nervous about tomorrow',
    'can\'t stop worrying'
]

stress_keywords = [
    'stressed', 'stress', 'stressful', 'overworked', 'burned out',
    'burnt out', 'under pressure', 'too much to handle', 'swamped',
    'running on empty', 'at my limit'
]

overwhelmed_keywords = [
    'overwhelmed', 'overwhelming', 'can\'t keep up', 'drowning in',
    'too much at once', 'in over my head', 'buried in work'
]

anger_keywords = [
    'angry', 'anger', 'furious', 'fury', 'enraged', 'rage', 'livid',
    'mad', 'pissed off', 'seething', 'irate', 'outraged', 'outrage',
    'boiling with anger', 'so angry'
]

frustration_keywords = [
    'frustrated', 'frustrating', 'frustration', 'annoyed', 'annoying',
    'irritated', 'irritating', 'fed up', 'sick of this', 'exasperated',
    'this is so frustrating'
]

disgust_keywords = [
    'disgusted', 'disgusting', 'disgust', 'repulsed', 'repulsive',
    'revolted', 'revolting', 'gross', 'grossed out', 'nauseated',
    'nauseating', 'sickened', 'makes me sick'
]

shame_keywords = [
    'ashamed', 'shame', 'shameful', 'humiliated', 'humiliation',
    'mortified', 'i feel so ashamed'
]

guilt_keywords = [
    'guilty', 'guilt', 'remorse', 'remorseful', 'regret it',
    'i shouldn\'t have', 'feel bad about', 'my fault'
]

embarrassment_keywords = [
    'embarrassed', 'embarrassing', 'embarrassment', 'awkward',
    'red-faced', 'cringing', 'cringe', 'i want to disappear'
]

sad_keywords = [
    'sad', 'sadness', 'unhappy', 'down', 'blue', 'low', 'gloomy',
    'sorrow', 'sorrowful', 'tearful', 'crying', 'cried', 'tears',
    'feeling low', 'not okay', 'having a hard time'
]

grief_keywords = [
    'grief', 'grieving', 'mourning', 'mourn', 'loss of', 'lost someone',
    'passed away', 'heartbroken over losing', 'devastated by the loss'
]

heartbreak_keywords = [
    'heartbroken', 'heartbreak', 'broken hearted', 'broke my heart',
    'devastated', 'devastating', 'shattered', 'crushed', 'gutted'
]

loneliness_keywords = [
    'lonely', 'loneliness', 'alone', 'isolated', 'isolation',
    'no one understands me', 'i miss having someone', 'left out',
    'i miss her', 'i miss him', 'i miss them'
]

depression_keywords = [
    'depressed', 'depression', 'hopeless', 'hopelessness', 'numb',
    'empty inside', 'everything feels pointless', 'no motivation at all',
    'can\'t get out of bed', 'nothing matters', 'worthless'
]

mournful_keywords = [
    'mournful', 'despondent', 'despondency', 'melancholy',
    'melancholic', 'wistful', 'somber', 'downcast'
]

jealousy_keywords = [
    'jealous', 'jealousy', 'envious of', 'green with envy',
    'wish i had what they have'
]

envy_keywords = [
    'envy', 'envying', 'covet', 'wish that were me'
]

regret_keywords = [
    'regret', 'regretful', 'wish i hadn\'t', 'i should have',
    'if only i had', 'looking back i wish'
]

boredom_keywords = [
    'bored', 'boredom', 'boring', 'nothing to do', 'so dull',
    'uninterested', 'unmotivated', 'meh'
]

determination_keywords = [
    'determined', 'determination', 'driven', 'focused on my goal',
    'not giving up', 'pushing through', 'resolute', 'i will make this work'
]

motivation_keywords = [
    'motivated', 'motivation', 'inspired', 'inspiring', 'energized',
    'ready to take on the day', 'fired up to start', 'let\'s do this'
]

relief_keywords = [
    'relieved', 'relief', 'weight off my shoulders', 'finally over',
    'thank goodness that\'s done', 'phew'
]

nostalgia_keywords = [
    'nostalgic', 'nostalgia', 'takes me back', 'reminds me of the old days',
    'miss those days', 'good old days'
]

trust_keywords = [
    'trust', 'trustworthy', 'i trust you', 'faith in you', 'reliable',
    'i believe you'
]

compassion_keywords = [
    'compassion', 'compassionate', 'kindhearted', 'caring for others',
    'my heart goes out to'
]

empathy_keywords = [
    'empathy', 'empathetic', 'i understand how you feel',
    'i feel for you', 'i can imagine how hard that is'
]

neutral_keywords = [
    'neutral', 'fine i guess', 'nothing special', 'it is what it is',
    'okay i suppose', 'so-so'
]

indifferent_keywords = [
    'indifferent', 'don\'t care either way', 'whatever',
    'doesn\'t matter to me', 'not bothered'
]

detached_keywords = [
    'detached', 'disconnected', 'checked out', 'emotionally numb',
    'going through the motions'
]

EMOTION_KEYWORDS = {
    "ecstatic": ecstatic_keywords,
    "excited": excitement_keywords,
    "joyful": joyful_keywords,
    "love": love_keywords,
    "happy": happy_keywords,
    "gratitude": gratitude_keywords,
    "pride": pride_keywords,
    "confidence": confidence_keywords,
    "hope": hope_keywords,
    "calm": calm_keywords,
    "content": content_keywords,
    "relief": relief_keywords,
    "trust": trust_keywords,
    "compassion": compassion_keywords,
    "empathy": empathy_keywords,
    "nostalgia": nostalgia_keywords,
    "curiosity": curiosity_keywords,
    "surprise": surprise_keywords,
    "motivation": motivation_keywords,
    "determination": determination_keywords,
    "boredom": boredom_keywords,
    "confusion": confusion_keywords,
    "fear": fear_keywords,
    "anxious": anxious_keywords,
    "stress": stress_keywords,
    "overwhelmed": overwhelmed_keywords,
    "anger": anger_keywords,
    "frustration": frustration_keywords,
    "disgust": disgust_keywords,
    "shame": shame_keywords,
    "guilt": guilt_keywords,
    "embarrassment": embarrassment_keywords,
    "jealousy": jealousy_keywords,
    "envy": envy_keywords,
    "regret": regret_keywords,
    "grief": grief_keywords,
    "heartbreak": heartbreak_keywords,
    "loneliness": loneliness_keywords,
    "depression": depression_keywords,
    "mournful": mournful_keywords,
    "sad": sad_keywords,
    "neutral": neutral_keywords,
    "indifferent": indifferent_keywords,
    "detached": detached_keywords,
}


# ----------------------------------------------------------------------
# 2. COMPILE WORD-BOUNDARY PATTERNS (fixes the "sad" -> "saddle" bug)
# ----------------------------------------------------------------------
def _build_patterns(keyword_dict):
    compiled = {}
    for emotion, phrases in keyword_dict.items():
        patterns = []
        for phrase in phrases:
            if " " in phrase:
                pattern = re.compile(re.escape(phrase), re.IGNORECASE)
            else:
                pattern = re.compile(r'\b' + re.escape(phrase) + r'\b', re.IGNORECASE)
            patterns.append(pattern)
        compiled[emotion] = patterns
    return compiled


EMOTION_PATTERNS = _build_patterns(EMOTION_KEYWORDS)


# ----------------------------------------------------------------------
# 3. KEYWORD-BASED DETECTION (replaces the undefined track_emotion_phrases)
# ----------------------------------------------------------------------
def detect_emotion(text):
    """Return the first matching emotion category, or 'unknown'."""
    text_lower = text.lower()
    for emotion, patterns in EMOTION_PATTERNS.items():
        if any(pattern.search(text_lower) for pattern in patterns):
            return emotion
    return "unknown"


# ----------------------------------------------------------------------
# 4. SENTIMENT-SCORE-BASED DETECTION
# ----------------------------------------------------------------------
# Each tuple is (rate_wpm, volume). volume is clamped to pyttsx3's
# valid 0.0-1.0 range (your original had 1.5, 1.4, etc. which pyttsx3
# would reject or silently misbehave on).
_SENTIMENT_RANGES = [
    (0.7,   1.01,  "ecstatic",     (220, 1.0)),
    (0.6,   0.7,   "overjoyed",    (205, 1.0)),
    (0.5,   0.6,   "elated",       (195, 0.95)),
    (0.4,   0.5,   "joyful",       (185, 0.9)),
    (0.3,   0.4,   "happy",        (175, 0.85)),
    (0.2,   0.3,   "cheerful",     (165, 0.8)),
    (0.1,   0.2,   "content",      (155, 0.75)),
    (0.05,  0.1,   "pleased",      (145, 0.7)),
    (-0.05, 0.05,  "neutral",      (140, 0.65)),
    (-0.1,  -0.05, "indifferent",  (135, 0.6)),
    (-0.2,  -0.1,  "disappointed", (125, 0.6)),
    (-0.3,  -0.2,  "unhappy",      (115, 0.55)),
    (-0.4,  -0.3,  "sad",          (105, 0.55)),
    (-0.5,  -0.4,  "frustrated",   (100, 0.5)),
    (-0.6,  -0.5,  "anxious",      (95,  0.5)),
    (-0.7,  -0.6,  "overwhelmed",  (90,  0.45)),
    (-0.8,  -0.7,  "guilty",       (85,  0.45)),
    (-0.9,  -0.8,  "disgusted",    (80,  0.4)),
    (-1.01, -0.9,  "devastated",   (60,  0.35)),
]


def get_emotion(sentiment):
    """
    Map a numeric sentiment score (-1.0 to 1.0) to an emotion label
    and a (rate, volume) tuple. Ranges are unique/non-overlapping -
    the duplicate branches from the original are gone.
    """
    for low, high, label, voice_params in _SENTIMENT_RANGES:
        if low <= sentiment < high:
            return label, voice_params
    return "neutral", (140, 0.65)


# ----------------------------------------------------------------------
# 5. SPEECH / DISPLAY
# ----------------------------------------------------------------------
def print_animated_message(message):
    for char in message:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.01)
    print()


def speakbasic(text):
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        if voices:
            engine.setProperty('voice', voices[1].id)

        blob = TextBlob(text)
        sentiment = blob.sentiment.polarity
        emotion, (adjusted_rate, adjusted_volume) = get_emotion(sentiment)

        # keyword match overrides the sentiment-score emotion label
        # (this replaces the undefined track_emotion_phrases call)
        tracked_emotion = detect_emotion(text)
        if tracked_emotion != "unknown":
            emotion = tracked_emotion

        # clamp volume defensively in case any tuple is out of range
        adjusted_volume = max(0.0, min(1.0, adjusted_volume))

        engine.setProperty('rate', adjusted_rate)
        engine.setProperty('volume', adjusted_volume)

        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"Error: {e}")


def Fspeak(text):
    speak_thread = threading.Thread(target=speakbasic, args=(text,))
    speak_thread.start()

    print_thread = threading.Thread(
        target=print_animated_message, args=(f"F.R.I.D.A.Y:{text}",)
    )
    print_thread.start()

    speak_thread.join()
    print_thread.join()


if __name__ == "__main__":
    Fspeak("I am very excited to assist you sir")