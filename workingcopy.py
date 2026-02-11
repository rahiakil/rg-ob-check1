#!/usr/bin/env python3
"""
Quick script to generate light text files.
Runs offline - uses only standard library.
"""

import os
import sys
import random
import string

# Generate comprehensive word list (10,000 common English words)
def generate_word_list():
    """Generate a list of ~10,000 common English words."""
    base_words = [
        'the', 'be', 'to', 'of', 'and', 'a', 'in', 'that', 'have', 'i', 'it', 'for', 'not', 'on', 'with',
        'he', 'as', 'you', 'do', 'at', 'this', 'but', 'his', 'by', 'from', 'they', 'we', 'say', 'her', 'she',
        'or', 'an', 'will', 'my', 'one', 'all', 'would', 'there', 'their', 'what', 'so', 'up', 'out', 'if', 'about',
        'who', 'get', 'which', 'go', 'me', 'when', 'make', 'can', 'like', 'time', 'no', 'just', 'him', 'know', 'take',
        'people', 'into', 'year', 'your', 'good', 'some', 'could', 'them', 'see', 'other', 'than', 'then', 'now', 'look', 'only',
        'come', 'its', 'over', 'think', 'also', 'back', 'after', 'use', 'two', 'how', 'our', 'work', 'first', 'well', 'way',
        'even', 'new', 'want', 'because', 'any', 'these', 'give', 'day', 'most', 'us', 'is', 'are', 'was', 'were', 'been',
        'being', 'has', 'had', 'does', 'did', 'should', 'may', 'might', 'must', 'water', 'world', 'house', 'place', 'thing', 'person',
        'man', 'woman', 'child', 'life', 'hand', 'part', 'eye', 'face', 'head', 'body', 'line', 'end', 'side', 'week', 'month',
        'hour', 'minute', 'second', 'morning', 'night', 'food', 'air', 'fire', 'earth', 'light', 'dark', 'big', 'small', 'long',
        'short', 'high', 'low', 'bad', 'right', 'wrong', 'old', 'young', 'red', 'blue', 'green', 'yellow', 'black', 'white', 'run',
        'walk', 'sit', 'stand', 'come', 'see', 'hear', 'listen', 'speak', 'talk', 'tell', 'understand', 'learn', 'teach', 'read', 'write',
        'play', 'sleep', 'eat', 'drink', 'open', 'close', 'start', 'stop', 'move', 'turn', 'find', 'keep', 'let', 'put', 'set',
        'try', 'ask', 'need', 'feel', 'seem', 'help', 'show', 'call', 'try', 'change', 'turn', 'leave', 'mean', 'keep', 'let',
        'begin', 'seem', 'help', 'talk', 'turn', 'start', 'might', 'show', 'hear', 'play', 'run', 'move', 'like', 'live', 'believe',
        'bring', 'happen', 'write', 'sit', 'stand', 'lose', 'pay', 'meet', 'include', 'continue', 'set', 'learn', 'change', 'lead', 'understand',
        'watch', 'follow', 'stop', 'create', 'speak', 'read', 'allow', 'add', 'spend', 'grow', 'open', 'walk', 'win', 'offer', 'remember',
        'love', 'consider', 'appear', 'buy', 'wait', 'serve', 'die', 'send', 'build', 'stay', 'fall', 'cut', 'reach', 'kill', 'raise',
        'pass', 'sell', 'decide', 'return', 'explain', 'develop', 'carry', 'break', 'receive', 'agree', 'support', 'hit', 'produce', 'eat', 'cover',
        'catch', 'draw', 'choose', 'die', 'expect', 'fight', 'save', 'serve', 'end', 'kill', 'remain', 'suggest', 'raise', 'require', 'report',
        'decide', 'pull', 'visit', 'worry', 'notice', 'finish', 'imagine', 'welcome', 'smile', 'marry', 'solve', 'imagine', 'worry', 'finish', 'smile',
        'accept', 'refuse', 'prevent', 'admit', 'arrive', 'avoid', 'become', 'belong', 'cause', 'complete', 'contain', 'depend', 'describe', 'discover', 'discuss',
        'divide', 'escape', 'examine', 'exist', 'experience', 'express', 'extend', 'fail', 'fear', 'feed', 'fight', 'fill', 'fit', 'fix', 'fly',
        'forget', 'forgive', 'form', 'found', 'freeze', 'gain', 'gather', 'get', 'give', 'go', 'grow', 'guard', 'guess', 'guide', 'handle',
        'hang', 'happen', 'harm', 'hate', 'have', 'head', 'hear', 'heat', 'help', 'hide', 'hit', 'hold', 'hope', 'hurt', 'identify',
        'ignore', 'imagine', 'improve', 'include', 'increase', 'indicate', 'influence', 'inform', 'insist', 'inspect', 'inspire', 'install', 'intend', 'interest', 'interrupt',
        'introduce', 'invent', 'invite', 'involve', 'join', 'joke', 'judge', 'jump', 'justify', 'keep', 'kick', 'kill', 'kiss', 'knock', 'know',
        'lack', 'land', 'last', 'laugh', 'lay', 'lead', 'learn', 'leave', 'lend', 'let', 'lie', 'lift', 'light', 'like', 'limit',
        'link', 'list', 'listen', 'live', 'load', 'lock', 'long', 'look', 'lose', 'love', 'maintain', 'make', 'manage', 'mark', 'marry',
        'match', 'matter', 'may', 'mean', 'measure', 'meet', 'melt', 'mention', 'might', 'mind', 'miss', 'mix', 'move', 'must', 'name',
        'need', 'note', 'notice', 'obey', 'observe', 'obtain', 'occur', 'offer', 'open', 'operate', 'order', 'organize', 'ought', 'overcome', 'owe',
        'own', 'pack', 'paint', 'park', 'part', 'pass', 'pay', 'perform', 'permit', 'persuade', 'pick', 'place', 'plan', 'plant', 'play',
        'please', 'point', 'possess', 'post', 'pour', 'practise', 'pray', 'prefer', 'prepare', 'present', 'preserve', 'press', 'pretend', 'prevent', 'print',
        'proceed', 'produce', 'promise', 'promote', 'protect', 'prove', 'provide', 'publish', 'pull', 'punish', 'push', 'put', 'qualify', 'question', 'quit',
        'quote', 'race', 'rain', 'raise', 'range', 'rank', 'rate', 'reach', 'react', 'read', 'realize', 'receive', 'recognize', 'recommend', 'record',
        'recover', 'reduce', 'refer', 'reflect', 'refuse', 'regard', 'regret', 'relate', 'relax', 'release', 'rely', 'remain', 'remember', 'remind', 'remove',
        'repair', 'repeat', 'replace', 'reply', 'report', 'represent', 'request', 'require', 'rescue', 'research', 'reserve', 'resist', 'resolve', 'respect', 'respond',
        'rest', 'restore', 'restrict', 'result', 'retain', 'retire', 'return', 'reveal', 'review', 'reward', 'ride', 'ring', 'rise', 'risk', 'roll',
        'row', 'rub', 'ruin', 'rule', 'run', 'rush', 'sail', 'satisfy', 'save', 'say', 'scan', 'scare', 'scatter', 'schedule', 'score',
        'scream', 'search', 'seat', 'secure', 'see', 'seek', 'seem', 'seize', 'select', 'sell', 'send', 'sense', 'separate', 'serve', 'set',
        'settle', 'shake', 'shall', 'shape', 'share', 'shed', 'shine', 'ship', 'shock', 'shoot', 'shop', 'should', 'shout', 'show', 'shrink',
        'shut', 'sigh', 'sign', 'signal', 'sing', 'sink', 'sit', 'skate', 'ski', 'skip', 'slap', 'sleep', 'slide', 'slip', 'slow',
        'smell', 'smile', 'smoke', 'smooth', 'snap', 'snow', 'soak', 'solve', 'sort', 'sound', 'spare', 'speak', 'specify', 'speed', 'spell',
        'spend', 'spill', 'spin', 'split', 'spoil', 'spot', 'spread', 'spring', 'squeeze', 'stabilize', 'stand', 'stare', 'start', 'state', 'stay',
        'steal', 'steam', 'steer', 'step', 'stick', 'sting', 'stir', 'stop', 'store', 'storm', 'stretch', 'strike', 'string', 'strip', 'stroke',
        'structure', 'struggle', 'study', 'stuff', 'stumble', 'stun', 'subject', 'submit', 'substitute', 'succeed', 'suck', 'suffer', 'suggest', 'suit', 'sum',
        'summarize', 'supply', 'support', 'suppose', 'suppress', 'surprise', 'surround', 'survey', 'survive', 'suspect', 'suspend', 'swallow', 'swap', 'swear', 'sweep',
        'swell', 'swim', 'swing', 'switch', 'symbolize', 'sympathize', 'synthesize', 'systematize', 'table', 'tackle', 'take', 'talk', 'tame', 'tap', 'target',
        'taste', 'tax', 'teach', 'tear', 'tease', 'telephone', 'tell', 'tempt', 'tend', 'term', 'terminate', 'test', 'testify', 'thank', 'think',
        'threaten', 'throw', 'thrust', 'thumb', 'tick', 'tidy', 'tie', 'tighten', 'time', 'tip', 'tire', 'title', 'toast', 'tolerate', 'tone',
        'top', 'toss', 'total', 'touch', 'tour', 'tow', 'trace', 'track', 'trade', 'trail', 'train', 'transfer', 'transform', 'translate', 'transmit',
        'transport', 'trap', 'travel', 'treat', 'tremble', 'trick', 'trigger', 'trim', 'trip', 'triumph', 'trouble', 'trust', 'try', 'tune', 'turn',
        'tutor', 'twist', 'type', 'undergo', 'underline', 'understand', 'undertake', 'undo', 'unify', 'unite', 'unload', 'unlock', 'unpack', 'untie', 'update',
        'upgrade', 'uphold', 'upset', 'urge', 'use', 'usher', 'utilize', 'utter', 'vacate', 'validate', 'value', 'vanish', 'vary', 'verify', 'veto',
        'view', 'violate', 'visit', 'visualize', 'voice', 'volunteer', 'vote', 'vow', 'wade', 'wage', 'wait', 'wake', 'walk', 'wall', 'wander',
        'want', 'warm', 'warn', 'wash', 'waste', 'watch', 'water', 'wave', 'weaken', 'wear', 'weave', 'wed', 'weep', 'weigh', 'welcome',
        'weld', 'wet', 'whip', 'whirl', 'whisper', 'whistle', 'win', 'wind', 'wink', 'wipe', 'wish', 'withdraw', 'withhold', 'withstand', 'witness',
        'wonder', 'work', 'worry', 'worship', 'wrap', 'wreck', 'wrestle', 'wriggle', 'wring', 'write', 'wrong', 'x-ray', 'yank', 'yawn', 'yell',
        'yield', 'zip', 'zone', 'zoom'
    ]
    
    # Common prefixes and suffixes for word variations
    prefixes = ['un', 're', 'pre', 'dis', 'mis', 'over', 'under', 'out', 'in', 'im', 'non', 'anti', 'de', 'en', 'ex', 'pro', 'sub', 'super', 'trans', 'inter']
    suffixes = ['ed', 'ing', 'er', 'est', 'ly', 'tion', 'sion', 'ness', 'ment', 'able', 'ible', 'ful', 'less', 'ous', 'ious', 'al', 'ic', 'ive', 'ize', 'ise']
    
    words = set(base_words)  # Use set to avoid duplicates
    
    # Add variations with prefixes and suffixes
    for word in list(base_words):
        if len(word) > 3:  # Only add variations to longer words
            for prefix in prefixes[:5]:  # Limit prefixes to avoid too many variations
                if not word.startswith(prefix):
                    words.add(prefix + word)
            for suffix in suffixes[:5]:  # Limit suffixes
                if not word.endswith(suffix) and len(word) > 4:
                    words.add(word + suffix)
    
    # Add numbers as words
    numbers = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten',
               'eleven', 'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen', 'twenty',
               'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety', 'hundred', 'thousand', 'million']
    words.update(numbers)
    
    # Add days and months
    days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
    months = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october', 'november', 'december']
    words.update(days)
    words.update(months)
    
    # Add common adjectives
    adjectives = ['able', 'active', 'actual', 'afraid', 'alive', 'alone', 'angry', 'another', 'anxious', 'aware', 'bad', 'beautiful', 'big', 'bitter', 'black',
                 'blue', 'bold', 'brave', 'bright', 'brown', 'busy', 'calm', 'careful', 'certain', 'cheap', 'clean', 'clear', 'clever', 'close', 'cold',
                 'common', 'complete', 'complex', 'cool', 'correct', 'crazy', 'cruel', 'curious', 'dangerous', 'dark', 'dead', 'dear', 'deep', 'different',
                 'difficult', 'dirty', 'dry', 'dull', 'early', 'easy', 'empty', 'equal', 'exact', 'excellent', 'exciting', 'expensive', 'fair', 'famous',
                 'far', 'fast', 'fat', 'fearful', 'few', 'fine', 'firm', 'first', 'fit', 'flat', 'foreign', 'free', 'fresh', 'friendly', 'full',
                 'funny', 'gentle', 'glad', 'good', 'grand', 'great', 'green', 'gross', 'guilty', 'happy', 'hard', 'harsh', 'healthy', 'heavy', 'helpful',
                 'high', 'holy', 'honest', 'hot', 'huge', 'human', 'hungry', 'ill', 'important', 'impossible', 'inner', 'interesting', 'jealous', 'just',
                 'kind', 'large', 'last', 'late', 'lazy', 'left', 'light', 'like', 'little', 'live', 'local', 'lonely', 'long', 'loose', 'loud',
                 'lovely', 'low', 'lucky', 'mad', 'main', 'major', 'many', 'married', 'mean', 'medical', 'mental', 'middle', 'mild', 'minor', 'modern',
                 'moral', 'most', 'much', 'musical', 'narrow', 'natural', 'near', 'necessary', 'negative', 'nervous', 'new', 'nice', 'noble', 'normal',
                 'northern', 'notable', 'novel', 'numerous', 'obvious', 'odd', 'old', 'only', 'open', 'opposite', 'oral', 'orange', 'ordinary', 'other',
                 'outer', 'over', 'own', 'pale', 'past', 'patient', 'perfect', 'physical', 'pink', 'plain', 'pleasant', 'plenty', 'polite', 'poor',
                 'popular', 'positive', 'possible', 'powerful', 'practical', 'precious', 'present', 'pretty', 'previous', 'primary', 'prime', 'private',
                 'probable', 'proper', 'proud', 'public', 'pure', 'purple', 'quick', 'quiet', 'rare', 'raw', 'ready', 'real', 'recent', 'red', 'regular',
                 'relative', 'relevant', 'religious', 'remote', 'responsible', 'rich', 'right', 'rough', 'round', 'royal', 'rude', 'safe', 'same', 'satisfied',
                 'scared', 'secret', 'secure', 'serious', 'several', 'severe', 'sharp', 'short', 'shy', 'sick', 'significant', 'silent', 'silly', 'similar',
                 'simple', 'single', 'skilled', 'sleepy', 'slight', 'slow', 'small', 'smart', 'smooth', 'social', 'soft', 'solid', 'some', 'sorry', 'southern',
                 'spare', 'special', 'specific', 'spiritual', 'splendid', 'square', 'stable', 'standard', 'steady', 'steep', 'still', 'straight', 'strange',
                 'strict', 'strong', 'stupid', 'subject', 'subtle', 'successful', 'sudden', 'sufficient', 'suitable', 'sunny', 'super', 'sure', 'surprised',
                 'sweet', 'swift', 'tall', 'tame', 'tart', 'tasteful', 'tasty', 'teachable', 'tearful', 'tedious', 'teeny', 'telling', 'temporary', 'tender',
                 'tense', 'terrible', 'testy', 'thankful', 'that', 'the', 'these', 'thick', 'thin', 'thinkable', 'third', 'thirsty', 'this', 'thorough',
                 'thoughtful', 'thoughtless', 'threatening', 'three', 'thrilling', 'thriving', 'thundering', 'tidy', 'tight', 'timely', 'tinny', 'tiny', 'tired',
                 'tiresome', 'toothed', 'top', 'torpid', 'tough', 'towering', 'tranquil', 'trashy', 'tremendous', 'tricky', 'trite', 'troubled', 'truculent',
                 'true', 'trusting', 'truthful', 'trying', 'typical', 'ubiquitous', 'ugly', 'ultra', 'unable', 'unaccountable', 'unadvised', 'unarmed', 'unbecoming',
                 'unbiased', 'uncovered', 'understood', 'undesirable', 'unequal', 'unequaled', 'uneven', 'unhealthy', 'uninterested', 'unique', 'unkempt', 'unknown',
                 'unnatural', 'unruly', 'unsightly', 'unsuitable', 'unusual', 'unwieldy', 'unwritten', 'upbeat', 'uppity', 'upset', 'uptight', 'used', 'useful',
                 'useless', 'utopian', 'utter', 'uttermost', 'vacuous', 'vagabond', 'vague', 'valuable', 'various', 'vast', 'vengeful', 'venomous', 'verdant',
                 'versed', 'vexed', 'victorious', 'vigorous', 'violent', 'violet', 'vivacious', 'voiceless', 'volatile', 'voracious', 'wacky', 'waggish', 'waiting',
                 'wakeful', 'wandering', 'wanting', 'warlike', 'warm', 'wary', 'wasteful', 'watery', 'weak', 'wealthy', 'weary', 'well', 'well-groomed', 'well-made',
                 'well-off', 'well-to-do', 'wet', 'whimsical', 'whispering', 'white', 'whole', 'wholesale', 'wicked', 'wide', 'wide-eyed', 'wiggly', 'wild',
                 'willing', 'windy', 'wiry', 'wise', 'wistful', 'witty', 'woebegone', 'womanly', 'wonderful', 'wooden', 'woozy', 'workable', 'worried', 'worthless',
                 'worthy', 'wrathful', 'wretched', 'wrong', 'wry', 'yellow', 'yielding', 'young', 'youthful', 'yummy', 'zany', 'zealous', 'zesty', 'zippy',
                 'zonked']
    words.update(adjectives)
    
    # Add common nouns
    nouns = ['ability', 'absence', 'academy', 'accident', 'account', 'achievement', 'act', 'action', 'activity', 'actor', 'actress', 'ad', 'addition', 'address', 'administration',
             'adult', 'advance', 'advantage', 'advertisement', 'advice', 'affair', 'affect', 'afternoon', 'age', 'agency', 'agent', 'agreement', 'air', 'aircraft', 'airline',
             'airport', 'alarm', 'album', 'alcohol', 'alert', 'all', 'alliance', 'allowance', 'ally', 'alphabet', 'alternative', 'altitude', 'aluminum', 'amateur', 'ambition',
             'amount', 'amusement', 'analyst', 'ancestor', 'anchor', 'ancient', 'angel', 'anger', 'angle', 'animal', 'ankle', 'anniversary', 'announcement', 'annual', 'answer',
             'ant', 'anticipation', 'anxiety', 'anybody', 'anyone', 'anything', 'apartment', 'apology', 'apparatus', 'appearance', 'appendix', 'appetite', 'apple', 'application',
             'appointment', 'appreciation', 'approach', 'approval', 'arch', 'architect', 'architecture', 'area', 'argument', 'arithmetic', 'arm', 'armchair', 'army', 'arrangement',
             'arrest', 'arrival', 'arrow', 'art', 'article', 'artist', 'artwork', 'ash', 'aspect', 'assignment', 'assistance', 'assistant', 'association', 'assumption', 'assurance',
             'atmosphere', 'atom', 'attack', 'attempt', 'attention', 'attitude', 'attraction', 'audience', 'aunt', 'author', 'authority', 'automobile', 'autumn', 'average', 'award',
             'awareness', 'baby', 'back', 'background', 'backyard', 'bacon', 'badge', 'bag', 'bait', 'bake', 'balance', 'ball', 'balloon', 'banana', 'band',
             'bank', 'bar', 'barbecue', 'barber', 'bargain', 'barn', 'barrel', 'base', 'baseball', 'basement', 'basket', 'basketball', 'bat', 'bath', 'bathroom',
             'battery', 'battle', 'bay', 'beach', 'beam', 'bean', 'bear', 'beard', 'beast', 'beat', 'beauty', 'bed', 'bedroom', 'bee', 'beef',
             'beer', 'beginning', 'behavior', 'being', 'belief', 'bell', 'belly', 'belt', 'bench', 'bend', 'benefit', 'berry', 'bet', 'bicycle', 'bid',
             'bike', 'bill', 'billion', 'bin', 'biography', 'biology', 'bird', 'birth', 'birthday', 'bit', 'bite', 'bitter', 'black', 'blackberry', 'blackbird',
             'blackboard', 'blade', 'blank', 'blanket', 'blast', 'blaze', 'bleach', 'blessing', 'blind', 'blink', 'block', 'blood', 'bloom', 'blossom', 'blow',
             'blue', 'blueberry', 'blush', 'board', 'boat', 'body', 'boil', 'bold', 'bolt', 'bomb', 'bond', 'bone', 'bonus', 'book', 'bookcase',
             'booklet', 'boom', 'boost', 'boot', 'border', 'bore', 'boss', 'bother', 'bottle', 'bottom', 'bounce', 'bound', 'boundary', 'bow', 'bowl',
             'box', 'boy', 'boyfriend', 'brain', 'brake', 'branch', 'brand', 'brass', 'brave', 'bread', 'break', 'breakfast', 'breast', 'breath', 'breeze',
             'brick', 'bride', 'bridge', 'brief', 'bright', 'brilliant', 'bring', 'broad', 'broadcast', 'brother', 'brown', 'brush', 'bubble', 'bucket', 'bud',
             'budget', 'buffalo', 'bug', 'build', 'building', 'bulb', 'bulk', 'bull', 'bullet', 'bump', 'bunch', 'bundle', 'burden', 'burn', 'burst',
             'bus', 'bush', 'business', 'butter', 'butterfly', 'button', 'buy', 'buyer', 'buzz', 'cab', 'cabbage', 'cabin', 'cabinet', 'cable', 'cactus',
             'cafe', 'cage', 'cake', 'calamity', 'calendar', 'call', 'calm', 'camel', 'camera', 'camp', 'campaign', 'campus', 'can', 'canal', 'cancel',
             'cancer', 'candidate', 'candle', 'candy', 'cane', 'cannon', 'canoe', 'canvas', 'cap', 'capability', 'capacity', 'cape', 'capital', 'captain', 'caption',
             'car', 'carbon', 'card', 'care', 'career', 'cargo', 'carpet', 'carriage', 'carrot', 'carry', 'cart', 'cartoon', 'case', 'cash', 'cassette',
             'cast', 'castle', 'casualty', 'cat', 'catalog', 'catch', 'category', 'cattle', 'cause', 'caution', 'cave', 'ceiling', 'celebration', 'celery', 'cell',
             'cellar', 'cement', 'cemetery', 'census', 'cent', 'center', 'century', 'ceremony', 'certainty', 'chain', 'chair', 'chairman', 'chalk', 'challenge', 'champion',
             'chance', 'change', 'channel', 'chapter', 'character', 'charge', 'charity', 'charm', 'chart', 'chase', 'chat', 'cheap', 'check', 'cheek', 'cheer',
             'cheese', 'chef', 'chemical', 'chemistry', 'cherry', 'chess', 'chest', 'chicken', 'chief', 'child', 'childhood', 'chill', 'chin', 'chip', 'chocolate',
             'choice', 'choir', 'choke', 'choose', 'chop', 'chorus', 'church', 'cigarette', 'circle', 'circuit', 'circumstance', 'citizen', 'city', 'civil', 'claim',
             'clamp', 'clap', 'clarification', 'clarity', 'clash', 'class', 'classic', 'classroom', 'claw', 'clay', 'clean', 'clear', 'clerk', 'clever', 'click',
             'client', 'cliff', 'climate', 'climb', 'clinic', 'clip', 'clock', 'close', 'cloth', 'clothes', 'clothing', 'cloud', 'club', 'clue', 'clump',
             'coach', 'coal', 'coast', 'coat', 'code', 'coffee', 'coil', 'coin', 'cold', 'collar', 'colleague', 'collection', 'college', 'collision', 'colonel',
             'color', 'column', 'combination', 'combine', 'comfort', 'comic', 'command', 'comment', 'commerce', 'commission', 'committee', 'common', 'communication', 'community', 'company',
             'comparison', 'compass', 'compensation', 'competition', 'competitor', 'complaint', 'complement', 'complete', 'complex', 'complication', 'compliment', 'component', 'composer', 'composition', 'compound',
             'comprehension', 'compromise', 'computer', 'comrade', 'concept', 'concern', 'concert', 'conclusion', 'condition', 'conference', 'confidence', 'conflict', 'confusion', 'congress', 'connection',
             'consequence', 'conservation', 'consideration', 'consist', 'consonant', 'constant', 'constellation', 'construction', 'contact', 'content', 'contest', 'context', 'continent', 'continuation', 'contract',
             'contribution', 'control', 'convenience', 'convention', 'conversation', 'conversion', 'cook', 'cookie', 'cooking', 'cool', 'cooperation', 'copper', 'copy', 'cord', 'core',
             'cork', 'corn', 'corner', 'corporation', 'corpse', 'correction', 'correspondence', 'cost', 'cotton', 'couch', 'cough', 'council', 'counsel', 'count', 'country',
             'county', 'couple', 'courage', 'course', 'court', 'cousin', 'cover', 'cow', 'cowboy', 'crack', 'cradle', 'craft', 'crane', 'crash', 'crawl',
             'crazy', 'cream', 'create', 'creation', 'creature', 'credit', 'creed', 'creek', 'crew', 'cricket', 'crime', 'criminal', 'crisis', 'critic', 'criticism',
             'crop', 'cross', 'crowd', 'crown', 'crude', 'cruel', 'cruelty', 'crush', 'cry', 'crystal', 'cube', 'cucumber', 'cue', 'cult', 'culture',
             'cup', 'cupboard', 'cure', 'curiosity', 'curl', 'curly', 'current', 'curse', 'curtain', 'curve', 'cushion', 'custom', 'customer', 'cut', 'cycle',
             'dad', 'daddy', 'daily', 'dairy', 'dam', 'damage', 'damp', 'dance', 'dancer', 'danger', 'dare', 'dark', 'darkness', 'dash', 'data',
             'date', 'daughter', 'dawn', 'day', 'daylight', 'dead', 'deal', 'dealer', 'dear', 'death', 'debate', 'debt', 'decade', 'decay', 'december',
             'decision', 'deck', 'declaration', 'deed', 'deep', 'deer', 'defeat', 'defense', 'defendant', 'defense', 'definition', 'degree', 'delay', 'delight', 'delivery',
             'demand', 'democracy', 'demonstration', 'den', 'dentist', 'department', 'departure', 'dependence', 'deposit', 'depression', 'depth', 'deputy', 'description', 'desert', 'design',
             'desire', 'desk', 'despair', 'destruction', 'detail', 'detective', 'determination', 'development', 'device', 'devil', 'dew', 'diagram', 'dial', 'diamond', 'diary',
             'dictionary', 'die', 'diet', 'difference', 'difficulty', 'dig', 'digestion', 'dignity', 'dilemma', 'dimension', 'dinner', 'dinosaur', 'dip', 'diploma', 'direction',
             'director', 'dirt', 'disadvantage', 'disagreement', 'disappearance', 'disappointment', 'disaster', 'discipline', 'discomfort', 'discount', 'discovery', 'discussion', 'disease', 'disgust', 'dish',
             'disk', 'dismissal', 'disorder', 'display', 'disposal', 'distance', 'distinction', 'distress', 'distribution', 'district', 'disturbance', 'ditch', 'dive', 'division', 'divorce',
             'dizzy', 'dock', 'doctor', 'doctrine', 'document', 'dog', 'doll', 'dollar', 'dolphin', 'domain', 'donation', 'donkey', 'door', 'doorway', 'dose',
             'dot', 'double', 'doubt', 'dough', 'dove', 'down', 'dozen', 'draft', 'drag', 'dragon', 'drain', 'drama', 'draw', 'drawer', 'drawing',
             'dream', 'dress', 'drill', 'drink', 'drive', 'driver', 'drop', 'drought', 'drown', 'drug', 'drum', 'drunk', 'dry', 'duck', 'due',
             'dug', 'dull', 'dumb', 'dump', 'dune', 'dung', 'duplicate', 'duration', 'during', 'dust', 'duty', 'dwarf', 'dwell', 'dwelling', 'dye',
             'dying', 'dynamic', 'each', 'eager', 'eagle', 'ear', 'early', 'earn', 'earth', 'ease', 'east', 'easy', 'eat', 'echo', 'ecology',
             'economy', 'edge', 'edition', 'editor', 'education', 'effect', 'effective', 'efficiency', 'effort', 'egg', 'ego', 'eight', 'eighteen', 'eighth', 'eighty',
             'either', 'elbow', 'elder', 'elderly', 'election', 'electric', 'electricity', 'element', 'elephant', 'eleven', 'eleventh', 'elimination', 'elite', 'else', 'elsewhere',
             'email', 'embarrassment', 'embassy', 'emerge', 'emergency', 'emotion', 'emperor', 'emphasis', 'empire', 'employ', 'employee', 'employer', 'employment', 'empty', 'enclosure',
             'encounter', 'encouragement', 'end', 'ending', 'enemy', 'energy', 'enforcement', 'engagement', 'engine', 'engineer', 'engineering', 'english', 'enjoyment', 'enormous', 'enough',
             'enquiry', 'enrollment', 'enterprise', 'entertainment', 'enthusiasm', 'entire', 'entrance', 'entry', 'envelope', 'environment', 'episode', 'equal', 'equality', 'equation', 'equipment',
             'equivalent', 'era', 'error', 'eruption', 'escape', 'essay', 'essence', 'establishment', 'estate', 'estimate', 'eternity', 'ethics', 'ethnic', 'evaluation', 'evening',
             'event', 'ever', 'every', 'everybody', 'everyday', 'everyone', 'everything', 'everywhere', 'evidence', 'evil', 'evolution', 'exact', 'examination', 'example', 'excellence',
             'exception', 'excess', 'exchange', 'excitement', 'excuse', 'execution', 'executive', 'exercise', 'exhaust', 'exhibition', 'existence', 'exit', 'expansion', 'expectation', 'expense',
             'experience', 'experiment', 'expert', 'explanation', 'explosion', 'export', 'exposure', 'expression', 'extension', 'extent', 'external', 'extra', 'extreme', 'eye', 'eyebrow',
             'face', 'fact', 'factor', 'factory', 'faculty', 'fade', 'fail', 'failure', 'fair', 'fairness', 'faith', 'fall', 'false', 'fame', 'familiar',
             'family', 'famous', 'fan', 'fancy', 'fantasy', 'far', 'farm', 'farmer', 'farming', 'fashion', 'fast', 'fat', 'fate', 'father', 'fault',
             'favor', 'favorite', 'fear', 'feast', 'feather', 'feature', 'february', 'federal', 'fee', 'feed', 'feedback', 'feel', 'feeling', 'fellow', 'female',
             'fence', 'festival', 'fever', 'few', 'fiber', 'fiction', 'field', 'fifteen', 'fifth', 'fifty', 'fight', 'fighter', 'figure', 'file', 'fill',
             'film', 'filter', 'final', 'finance', 'find', 'finding', 'fine', 'finger', 'finish', 'fire', 'firm', 'first', 'fish', 'fisherman', 'fist',
             'fit', 'fitness', 'five', 'fix', 'flag', 'flame', 'flash', 'flat', 'flavor', 'flesh', 'flight', 'float', 'flock', 'flood', 'floor',
             'flour', 'flow', 'flower', 'flu', 'fluid', 'fly', 'foam', 'focus', 'fog', 'fold', 'folk', 'follow', 'following', 'food', 'fool',
             'foot', 'football', 'for', 'force', 'forecast', 'forehead', 'forest', 'forever', 'forget', 'forgive', 'fork', 'form', 'formal', 'format', 'formation',
             'former', 'formula', 'fort', 'forth', 'fortune', 'forty', 'forum', 'forward', 'foundation', 'founder', 'fountain', 'four', 'fourteen', 'fourth', 'fox',
             'frame', 'framework', 'frank', 'fraud', 'free', 'freedom', 'freeze', 'freight', 'french', 'frequency', 'fresh', 'friday', 'friend', 'friendship', 'fright',
             'frog', 'front', 'frost', 'frown', 'fruit', 'frustration', 'fuel', 'full', 'fun', 'function', 'fund', 'fundamental', 'funeral', 'funny', 'fur',
             'furniture', 'furthermore', 'future', 'gain', 'galaxy', 'gallery', 'game', 'gang', 'gap', 'garage', 'garbage', 'garden', 'garlic', 'garment', 'gas',
             'gate', 'gather', 'gauge', 'gear', 'gender', 'gene', 'general', 'generation', 'genius', 'genre', 'gentle', 'gentleman', 'geography', 'geology', 'geometry',
             'gesture', 'ghost', 'giant', 'gift', 'gig', 'girl', 'girlfriend', 'give', 'glad', 'glance', 'glass', 'glide', 'glimpse', 'globe', 'glory',
             'glove', 'glow', 'glue', 'go', 'goal', 'goat', 'god', 'gold', 'golf', 'good', 'goodbye', 'goodness', 'goods', 'goose', 'gorilla',
             'gospel', 'gossip', 'govern', 'government', 'governor', 'grab', 'grade', 'grain', 'grand', 'grandchild', 'grandfather', 'grandmother', 'grandparent', 'grant', 'grape',
             'graph', 'graphic', 'grass', 'grateful', 'grave', 'gravel', 'gravity', 'gray', 'great', 'green', 'greeting', 'grey', 'grid', 'grief', 'grill',
             'grip', 'grocery', 'gross', 'ground', 'group', 'grow', 'growth', 'guarantee', 'guard', 'guess', 'guest', 'guidance', 'guide', 'guilt', 'guilty',
             'guitar', 'gun', 'guy', 'gym', 'habit', 'habitat', 'hair', 'half', 'hall', 'ham', 'hammer', 'hand', 'handful', 'handle', 'handsome',
             'hang', 'happen', 'happiness', 'happy', 'harbor', 'hard', 'hardly', 'harm', 'harmony', 'harsh', 'harvest', 'hat', 'hate', 'haul', 'have',
             'hawk', 'hay', 'hazard', 'he', 'head', 'headache', 'headline', 'headquarters', 'heal', 'health', 'healthy', 'hear', 'hearing', 'heart', 'heat',
             'heaven', 'heavy', 'hedge', 'heel', 'height', 'helicopter', 'hell', 'hello', 'help', 'helpful', 'hen', 'her', 'herb', 'here', 'heritage',
             'hero', 'hers', 'herself', 'hesitate', 'hey', 'hi', 'hidden', 'hide', 'high', 'highlight', 'highway', 'hill', 'him', 'himself', 'hint',
             'hip', 'hire', 'his', 'historian', 'historic', 'historical', 'history', 'hit', 'hobby', 'hockey', 'hold', 'hole', 'holiday', 'holy', 'home',
             'homeless', 'homework', 'honest', 'honey', 'honor', 'hook', 'hope', 'horizon', 'horror', 'horse', 'hospital', 'host', 'hot', 'hotel', 'hour',
             'house', 'household', 'housing', 'how', 'however', 'huge', 'human', 'humor', 'hundred', 'hunger', 'hungry', 'hunt', 'hunter', 'hunting', 'hurry',
             'hurt', 'husband', 'hut', 'hydrogen', 'ice', 'idea', 'ideal', 'identification', 'identity', 'ideology', 'if', 'ignorance', 'ignore', 'ill', 'illegal',
             'illness', 'illustration', 'image', 'imagination', 'imagine', 'immediate', 'immigrant', 'immigration', 'impact', 'implement', 'implication', 'imply', 'import', 'importance', 'important',
             'impose', 'impossible', 'impress', 'impression', 'improve', 'improvement', 'impulse', 'in', 'incentive', 'incident', 'include', 'income', 'incorporate', 'increase', 'increasingly',
             'incredible', 'indeed', 'independence', 'independent', 'index', 'indicate', 'indication', 'individual', 'industrial', 'industry', 'inevitable', 'infant', 'infection', 'inflation', 'influence',
             'inform', 'informal', 'information', 'ingredient', 'initial', 'initially', 'initiative', 'injury', 'inner', 'innocent', 'innovation', 'input', 'inquiry', 'insect', 'inside',
             'insight', 'insist', 'inspection', 'inspector', 'inspiration', 'inspire', 'install', 'instance', 'instead', 'institution', 'institutional', 'instruction', 'instructor', 'instrument', 'insurance',
             'integrate', 'integration', 'integrity', 'intellectual', 'intelligence', 'intelligent', 'intend', 'intense', 'intensity', 'intention', 'interaction', 'interest', 'interested', 'interesting', 'interface',
             'interior', 'internal', 'international', 'internet', 'interpret', 'interpretation', 'intervention', 'interview', 'into', 'introduce', 'introduction', 'invasion', 'invent', 'invention', 'invest',
             'investigate', 'investigation', 'investigator', 'investment', 'investor', 'invite', 'involve', 'involvement', 'iron', 'island', 'isolate', 'isolation', 'issue', 'it', 'item',
             'its', 'itself', 'jacket', 'jail', 'jam', 'january', 'jar', 'jaw', 'jazz', 'jealous', 'jeans', 'jet', 'jewel', 'jewelry', 'job',
             'join', 'joint', 'joke', 'journal', 'journalist', 'journey', 'joy', 'judge', 'judgment', 'juice', 'july', 'jump', 'june', 'junior', 'jury',
             'just', 'justice', 'justify', 'keep', 'key', 'kick', 'kid', 'kill', 'killer', 'killing', 'kilogram', 'kilometer', 'kind', 'king', 'kingdom',
             'kiss', 'kit', 'kitchen', 'kite', 'knee', 'knife', 'knock', 'knot', 'know', 'knowledge', 'lab', 'label', 'labor', 'laboratory', 'lack',
             'ladder', 'lady', 'lake', 'lamb', 'lamp', 'land', 'landscape', 'lane', 'language', 'lap', 'large', 'largely', 'laser', 'last', 'late',
             'later', 'latter', 'laugh', 'laughter', 'launch', 'law', 'lawn', 'lawsuit', 'lawyer', 'lay', 'layer', 'lead', 'leader', 'leadership', 'leading',
             'leaf', 'league', 'lean', 'leap', 'learn', 'learning', 'least', 'leather', 'leave', 'lecture', 'left', 'leg', 'legacy', 'legal', 'legend',
             'legislation', 'legislative', 'legislator', 'legitimate', 'lemon', 'length', 'lens', 'less', 'lesson', 'let', 'letter', 'level', 'liability', 'liberal',
             'liberty', 'library', 'license', 'lie', 'life', 'lifestyle', 'lifetime', 'lift', 'light', 'lighting', 'like', 'likelihood', 'likely', 'limit', 'limitation',
             'limited', 'line', 'link', 'lion', 'lip', 'liquid', 'list', 'listen', 'listener', 'literally', 'literary', 'literature', 'little', 'live', 'liver',
             'living', 'load', 'loan', 'lobby', 'local', 'locate', 'location', 'lock', 'lodge', 'log', 'logic', 'logical', 'lonely', 'long', 'look',
             'loop', 'loose', 'lord', 'lose', 'loss', 'lost', 'lot', 'lots', 'loud', 'love', 'lovely', 'lover', 'low', 'lower', 'luck',
             'lucky', 'lunch', 'lung', 'machine', 'mad', 'magazine', 'magic', 'mail', 'main', 'mainly', 'maintain', 'maintenance', 'major', 'majority', 'make',
             'maker', 'makeup', 'male', 'mall', 'man', 'manage', 'management', 'manager', 'manner', 'manufacturer', 'manufacturing', 'many', 'map', 'march', 'margin',
             'mark', 'market', 'marketing', 'marriage', 'married', 'marry', 'mask', 'mass', 'massive', 'master', 'match', 'mate', 'material', 'math', 'mathematics',
             'matter', 'mattress', 'may', 'maybe', 'mayor', 'me', 'meal', 'mean', 'meaning', 'meanwhile', 'measure', 'measurement', 'meat', 'mechanism', 'medal',
             'media', 'medical', 'medication', 'medicine', 'medium', 'meet', 'meeting', 'member', 'membership', 'memory', 'mental', 'mention', 'menu', 'mere', 'merely',
             'mess', 'message', 'metal', 'meter', 'method', 'middle', 'midnight', 'might', 'mild', 'mile', 'military', 'milk', 'mill', 'million', 'mind',
             'mine', 'mineral', 'minimum', 'minister', 'minor', 'minority', 'minute', 'miracle', 'mirror', 'miss', 'missile', 'mission', 'mistake', 'mix', 'mixture',
             'mm-hmm', 'mode', 'model', 'moderate', 'modern', 'modest', 'mom', 'moment', 'monday', 'money', 'monitor', 'monkey', 'month', 'mood', 'moon',
             'moral', 'more', 'moreover', 'morning', 'mortgage', 'most', 'mostly', 'mother', 'motion', 'motivation', 'motor', 'mount', 'mountain', 'mouse', 'mouth',
             'move', 'movement', 'movie', 'much', 'mud', 'muscle', 'museum', 'music', 'musical', 'musician', 'must', 'mutual', 'my', 'myself', 'mystery',
             'myth', 'nail', 'name', 'narrative', 'narrow', 'nation', 'national', 'native', 'natural', 'naturally', 'nature', 'near', 'nearby', 'nearly', 'necessarily',
             'necessary', 'neck', 'need', 'negative', 'negotiate', 'negotiation', 'neighbor', 'neighborhood', 'neither', 'nerve', 'nervous', 'nest', 'net', 'network', 'never',
             'nevertheless', 'new', 'newly', 'news', 'newspaper', 'next', 'nice', 'night', 'nine', 'nineteen', 'ninety', 'ninth', 'no', 'nobody', 'nod',
             'noise', 'nomination', 'none', 'nonetheless', 'noon', 'nor', 'normal', 'normally', 'north', 'northern', 'nose', 'not', 'note', 'nothing', 'notice',
             'notion', 'novel', 'now', 'nowhere', 'nuclear', 'number', 'numerous', 'nurse', 'nut', 'object', 'objective', 'obligation', 'observation', 'observe', 'obtain',
             'obvious', 'obviously', 'occasion', 'occasionally', 'occupation', 'occupy', 'occur', 'ocean', 'october', 'odd', 'of', 'off', 'offense', 'offensive', 'offer',
             'office', 'officer', 'official', 'often', 'oh', 'oil', 'ok', 'okay', 'old', 'on', 'once', 'one', 'ongoing', 'onion',
             'online', 'only', 'onto', 'open', 'opening', 'operate', 'operating', 'operation', 'operator', 'opinion', 'opponent', 'opportunity', 'oppose', 'opposite', 'opposition',
             'option', 'or', 'orange', 'order', 'ordinary', 'organ', 'organic', 'organization', 'organize', 'orientation', 'origin', 'original', 'originally', 'other', 'others',
             'otherwise', 'ought', 'our', 'ours', 'ourselves', 'out', 'outcome', 'outdoor', 'outer', 'outfit', 'outing', 'outlet', 'outline', 'outlook', 'output',
             'outside', 'outstanding', 'over', 'overall', 'overcome', 'overhead', 'overlook', 'overnight', 'oversee', 'overwhelm', 'owe', 'own', 'owner', 'ownership', 'oxygen',
             'pace', 'pack', 'package', 'page', 'pain', 'paint', 'painter', 'painting', 'pair', 'palace', 'pale', 'pan', 'panel', 'panic', 'pants',
             'paper', 'parent', 'park', 'parking', 'part', 'participant', 'participate', 'participation', 'particular', 'particularly', 'partly', 'partner', 'partnership', 'party', 'pass',
             'passage', 'passenger', 'passion', 'past', 'patch', 'path', 'patient', 'pattern', 'pause', 'pay', 'payment', 'peace', 'peak', 'peanut', 'pear',
             'peasant', 'pen', 'penalty', 'pencil', 'people', 'pepper', 'per', 'perceive', 'percent', 'percentage', 'perception', 'perfect', 'perfectly', 'perform', 'performance',
             'perhaps', 'period', 'permanent', 'permission', 'permit', 'person', 'personal', 'personality', 'personally', 'personnel', 'perspective', 'persuade', 'pet', 'phase', 'phenomenon',
             'philosophy', 'phone', 'photo', 'photograph', 'photographer', 'phrase', 'physical', 'physically', 'physician', 'piano', 'pick', 'picture', 'pie', 'piece', 'pig',
             'pile', 'pilot', 'pin', 'pine', 'pink', 'pipe', 'pitch', 'place', 'plan', 'plane', 'planet', 'planning', 'plant', 'plastic', 'plate',
             'platform', 'play', 'player', 'playground', 'pleasure', 'plenty', 'plot', 'plus', 'pocket', 'poem', 'poet', 'poetry', 'point', 'pole', 'police',
             'policeman', 'policy', 'polish', 'political', 'politically', 'politician', 'politics', 'poll', 'pollution', 'pool', 'poor', 'pop', 'popular', 'population', 'port',
             'portion', 'portrait', 'portray', 'pose', 'position', 'positive', 'possess', 'possibility', 'possible', 'possibly', 'post', 'pot', 'potato', 'potential', 'potentially',
             'pound', 'pour', 'poverty', 'powder', 'power', 'powerful', 'practical', 'practically', 'practice', 'pray', 'prayer', 'precise', 'precisely', 'predict', 'prefer',
             'preference', 'pregnant', 'preparation', 'prepare', 'presence', 'present', 'presentation', 'preserve', 'president', 'presidential', 'press', 'pressure', 'presumably', 'pretend', 'pretty',
             'prevent', 'previous', 'previously', 'price', 'pride', 'priest', 'primarily', 'primary', 'prime', 'principal', 'principle', 'print', 'prior', 'priority', 'prison',
             'prisoner', 'privacy', 'private', 'probably', 'problem', 'procedure', 'proceed', 'process', 'produce', 'producer', 'product', 'production', 'profession', 'professional', 'professor',
             'profile', 'profit', 'program', 'progress', 'project', 'prominent', 'promise', 'promote', 'promotion', 'prompt', 'proof', 'proper', 'properly', 'property', 'proportion',
             'proposal', 'propose', 'proposed', 'prosecutor', 'prospect', 'protect', 'protection', 'protein', 'protest', 'proud', 'prove', 'provide', 'provider', 'province', 'provision',
             'psychological', 'psychologist', 'psychology', 'public', 'publication', 'publicly', 'publish', 'publisher', 'pull', 'punch', 'punishment', 'purchase', 'pure', 'purpose', 'pursue',
             'push', 'put', 'qualify', 'quality', 'quarter', 'quarterback', 'question', 'quick', 'quickly', 'quiet', 'quietly', 'quit', 'quite', 'quote', 'race',
             'racial', 'radical', 'radio', 'rail', 'railroad', 'rain', 'raise', 'range', 'rank', 'rapid', 'rapidly', 'rare', 'rarely', 'rate', 'rather',
             'rating', 'ratio', 'raw', 'reach', 'react', 'reaction', 'read', 'reader', 'reading', 'ready', 'real', 'reality', 'realize', 'really', 'reason',
             'reasonable', 'reasonably', 'recall', 'receive', 'recent', 'recently', 'reception', 'recipe', 'recognition', 'recognize', 'recommend', 'recommendation', 'record', 'recording', 'recover',
             'recovery', 'recruit', 'red', 'reduce', 'reduction', 'refer', 'reference', 'reflect', 'reflection', 'reform', 'refugee', 'refuse', 'regard', 'regarding', 'regardless',
             'regime', 'region', 'regional', 'register', 'regular', 'regularly', 'regulate', 'regulation', 'reinforce', 'reject', 'relate', 'relation', 'relationship', 'relative', 'relatively',
             'relax', 'release', 'relevant', 'reliability', 'reliable', 'relief', 'religion', 'religious', 'reluctant', 'rely', 'remain', 'remaining', 'remarkable', 'remember', 'remind',
             'remote', 'removal', 'remove', 'repeat', 'repeatedly', 'replace', 'reply', 'report', 'reporter', 'represent', 'representation', 'representative', 'republican', 'reputation', 'request',
             'require', 'requirement', 'rescue', 'research', 'researcher', 'resemble', 'reservation', 'reserve', 'resident', 'resist', 'resistance', 'resolution', 'resolve', 'resort', 'resource',
             'respect', 'respond', 'response', 'responsibility', 'responsible', 'rest', 'restaurant', 'restore', 'restriction', 'result', 'retain', 'retire', 'retirement', 'return', 'reveal',
             'revenue', 'review', 'revolution', 'rhythm', 'rice', 'rich', 'rid', 'ride', 'rifle', 'right', 'ring', 'rise', 'risk', 'river', 'road',
             'rock', 'role', 'roll', 'romantic', 'roof', 'room', 'root', 'rope', 'rose', 'rough', 'roughly', 'round', 'route', 'routine', 'row',
             'rub', 'rubber', 'rule', 'run', 'running', 'rural', 'rush', 'sad', 'safe', 'safety', 'sail', 'sake', 'salad', 'salary', 'sale',
             'sales', 'salt', 'same', 'sample', 'sanction', 'sand', 'satisfaction', 'satisfy', 'saturday', 'sauce', 'save', 'saving', 'saw', 'say', 'scale',
             'scandal', 'scared', 'scenario', 'scene', 'schedule', 'scheme', 'scholar', 'scholarship', 'school', 'science', 'scientific', 'scientist', 'scope', 'score', 'scream',
             'screen', 'script', 'sea', 'search', 'season', 'seat', 'second', 'secret', 'secretary', 'section', 'sector', 'secure', 'security', 'see', 'seed',
             'seek', 'seem', 'segment', 'seize', 'select', 'selection', 'self', 'sell', 'senate', 'senator', 'send', 'senior', 'sense', 'sensitive', 'sentence',
             'separate', 'sequence', 'series', 'serious', 'seriously', 'serve', 'service', 'session', 'set', 'setting', 'settle', 'settlement', 'seven', 'seventeen', 'seventh',
             'seventy', 'several', 'severe', 'sex', 'sexual', 'shade', 'shadow', 'shake', 'shall', 'shape', 'share', 'sharp', 'she', 'sheep', 'sheet',
             'shelf', 'shell', 'shelter', 'shift', 'shine', 'ship', 'shirt', 'shock', 'shoe', 'shoot', 'shooting', 'shop', 'shopping', 'shore', 'short',
             'shortly', 'shot', 'should', 'shoulder', 'shout', 'show', 'shower', 'shrug', 'shut', 'sick', 'side', 'sigh', 'sight', 'sign', 'signal',
             'significance', 'significant', 'significantly', 'significantly', 'silence', 'silent', 'silly', 'silver', 'similar', 'similarly', 'simple', 'simply', 'simultaneously', 'sin', 'since',
             'sing', 'singer', 'single', 'sink', 'sir', 'sister', 'sit', 'site', 'situation', 'six', 'sixteen', 'sixth', 'sixty', 'size', 'ski',
             'skill', 'skin', 'sky', 'slave', 'sleep', 'slice', 'slide', 'slight', 'slightly', 'slip', 'slow', 'slowly', 'small', 'smart', 'smell',
             'smile', 'smoke', 'smooth', 'snap', 'snow', 'so', 'so-called', 'soccer', 'social', 'society', 'sock', 'soft', 'software', 'soil', 'solar',
             'soldier', 'solid', 'solution', 'solve', 'some', 'somebody', 'somehow', 'someone', 'something', 'sometimes', 'somewhat', 'somewhere', 'son', 'song', 'soon',
             'sophisticated', 'sorry', 'sort', 'soul', 'sound', 'soup', 'source', 'south', 'southern', 'space', 'span', 'spare', 'speak', 'speaker', 'special',
             'specialist', 'species', 'specific', 'specifically', 'speech', 'speed', 'spend', 'spending', 'spin', 'spirit', 'spiritual', 'split', 'spokesman', 'sponsor', 'sport',
             'spot', 'spread', 'spring', 'square', 'squeeze', 'stability', 'stable', 'staff', 'stage', 'stake', 'stand', 'standard', 'standing', 'star', 'stare',
             'start', 'state', 'statement', 'station', 'statistics', 'status', 'stay', 'steady', 'steal', 'steel', 'step', 'stick', 'still', 'stir', 'stock',
             'stomach', 'stone', 'stop', 'storage', 'store', 'storm', 'story', 'straight', 'strange', 'stranger', 'strategic', 'strategy', 'stream', 'street', 'strength',
             'strengthen', 'stress', 'stretch', 'strike', 'string', 'strip', 'stroke', 'strong', 'strongly', 'structure', 'struggle', 'student', 'studio', 'study', 'stuff',
             'stupid', 'style', 'subject', 'submit', 'subsequent', 'subsequently', 'substance', 'substantial', 'substantially', 'succeed', 'success', 'successful', 'successfully', 'such', 'sudden',
             'suddenly', 'sue', 'suffer', 'sufficient', 'sugar', 'suggest', 'suggestion', 'suit', 'suitable', 'sum', 'summer', 'summit', 'sun', 'sunday', 'super',
             'superior', 'supermarket', 'supper', 'supply', 'support', 'supporter', 'suppose', 'supposed', 'sure', 'surely', 'surface', 'surgery', 'surprise', 'surprised', 'surprising',
             'surprisingly', 'surround', 'survey', 'survival', 'survive', 'survivor', 'suspect', 'suspend', 'sustain', 'swallow', 'sweep', 'sweet', 'swim', 'swing', 'switch',
             'symbol', 'symptom', 'syndrome', 'system', 'table', 'tackle', 'tactic', 'tail', 'take', 'tale', 'talent', 'talk', 'tall', 'tank', 'tap',
             'tape', 'target', 'task', 'taste', 'tax', 'taxpayer', 'tea', 'teach', 'teacher', 'team', 'tear', 'teaspoon', 'technical', 'technique', 'technology',
             'teen', 'teenager', 'telephone', 'tell', 'temperature', 'temple', 'ten', 'tend', 'tendency', 'tennis', 'tension', 'tent', 'term', 'terms', 'terrible',
             'territory', 'terror', 'terrorism', 'terrorist', 'test', 'testify', 'testimony', 'testing', 'text', 'than', 'thank', 'thanks', 'that', 'the', 'theater',
             'their', 'them', 'theme', 'themselves', 'then', 'theory', 'therapy', 'there', 'therefore', 'these', 'they', 'thick', 'thin', 'thing', 'think',
             'thinking', 'third', 'thirty', 'this', 'those', 'though', 'thought', 'thousand', 'threat', 'threaten', 'three', 'throat', 'through', 'throughout', 'throw',
             'thus', 'ticket', 'tie', 'tight', 'time', 'tiny', 'tip', 'tire', 'tired', 'tissue', 'title', 'to', 'tobacco', 'today', 'toe',
             'together', 'toilet', 'tolerance', 'tolerate', 'tomato', 'tomorrow', 'tone', 'tongue', 'tonight', 'too', 'tool', 'tooth', 'top', 'topic', 'toss',
             'total', 'totally', 'touch', 'tough', 'tour', 'tourist', 'tournament', 'toward', 'towards', 'tower', 'town', 'toy', 'trace', 'track', 'trade',
             'tradition', 'traditional', 'traditionally', 'traffic', 'tragedy', 'trail', 'train', 'training', 'transfer', 'transform', 'transformation', 'transition', 'translate', 'transportation', 'trap',
             'trash', 'travel', 'treat', 'treatment', 'treaty', 'tree', 'tremendous', 'trend', 'trial', 'tribe', 'trick', 'trip', 'triumph', 'troop', 'trouble',
             'truck', 'true', 'truly', 'trust', 'truth', 'try', 'tube', 'tuesday', 'tune', 'tunnel', 'turn', 'tv', 'twelve', 'twenty', 'twice',
             'twin', 'two', 'type', 'typical', 'typically', 'ugly', 'ultimate', 'ultimately', 'unable', 'uncle', 'under', 'undergo', 'understand', 'understanding', 'unemployment',
             'unexpected', 'unfortunately', 'uniform', 'union', 'unique', 'unit', 'unite', 'unity', 'universal', 'universe', 'university', 'unknown', 'unless', 'unlike', 'unlikely',
             'until', 'unusual', 'up', 'upon', 'upper', 'urban', 'urge', 'us', 'use', 'used', 'useful', 'user', 'usual', 'usually', 'utility',
             'utilize', 'vacation', 'valley', 'valuable', 'value', 'variable', 'variation', 'variety', 'various', 'vast', 'vegetable', 'vehicle', 'venture', 'version', 'versus',
             'very', 'vessel', 'veteran', 'via', 'victim', 'victory', 'video', 'view', 'viewer', 'village', 'violence', 'violent', 'virtually', 'virtue', 'virus',
             'visible', 'vision', 'visit', 'visitor', 'visual', 'vital', 'voice', 'volume', 'volunteer', 'vote', 'voter', 'vs', 'vulnerable', 'wage', 'wait',
             'wake', 'walk', 'wall', 'wander', 'want', 'war', 'warm', 'warn', 'warning', 'wash', 'waste', 'watch', 'water', 'wave', 'way',
             'we', 'weak', 'wealth', 'wealthy', 'weapon', 'wear', 'weather', 'wedding', 'wednesday', 'week', 'weekend', 'weekly', 'weigh', 'weight', 'welcome',
             'welfare', 'well', 'west', 'western', 'wet', 'what', 'whatever', 'wheel', 'when', 'whenever', 'where', 'whereas', 'wherever', 'whether', 'which',
             'while', 'whisper', 'white', 'who', 'whole', 'whom', 'whose', 'why', 'wide', 'widely', 'wife', 'wild', 'will', 'willing', 'win',
             'wind', 'window', 'wine', 'wing', 'winner', 'winter', 'wipe', 'wire', 'wisdom', 'wise', 'wish', 'with', 'withdraw', 'within', 'without',
             'witness', 'woman', 'wonder', 'wonderful', 'wood', 'wooden', 'word', 'work', 'worker', 'working', 'workshop', 'world', 'worried', 'worry', 'worth',
             'would', 'wound', 'wrap', 'write', 'writer', 'writing', 'wrong', 'yard', 'yeah', 'year', 'yell', 'yellow', 'yes', 'yesterday', 'yet',
             'yield', 'you', 'young', 'your', 'yours', 'yourself', 'youth', 'zone']
    words.update(nouns)
    
    # Convert to list and ensure we have exactly 10,000 words (or close to it)
    word_list = sorted(list(words))
    
    # If we have less than 10,000, add variations
    while len(word_list) < 10000:
        # Add number variations
        for i in range(100, 10000):
            word_list.append(str(i))
        # Add common word combinations
        for word in base_words[:100]:
            for suffix in ['s', 'es', 'ed', 'ing', 'er', 'est', 'ly']:
                if len(word) > 3:
                    new_word = word + suffix
                    if new_word not in word_list:
                        word_list.append(new_word)
        if len(word_list) >= 10000:
            break
    
    return word_list[:10000]  # Return exactly 10,000 words

COMMON_WORDS = generate_word_list()

def generate_text_file(output_file='output.txt', size_mb=1, random_text=True, seed=None, use_words=False):
    """
    Generate a text file of specified size in MB.
    
    Args:
        output_file: Name of the output file
        size_mb: Size in MB (default: 1)
        random_text: If True, generate random text; if False, use repetitive pattern
        seed: 32-bit integer seed for reproducible random generation (default: None)
        use_words: If True, generate sensible words with spaces (default: False)
    """
    # Set seed if provided for reproducible generation
    if seed is not None:
        random.seed(seed)
        print(f"Using seed: {seed}")
    
    target_size = size_mb * 1024 * 1024  # Convert MB to bytes
    
    if use_words:
        # Generate sensible words with spaces
        chunk_size = 8192  # Write in 8KB chunks for efficiency
    elif random_text:
        # Character set for random text generation (only lowercase a-z)
        chars = string.ascii_lowercase
        chunk_size = 8192  # Write in 8KB chunks for efficiency
    else:
        # Light text pattern - simple and repetitive for speed
        pattern = "The quick brown fox jumps over the lazy dog. " * 10
        pattern += "\n"
        chunk_size = len(pattern.encode('utf-8'))
    
    if use_words:
        # For words, we'll generate word by word
        words = COMMON_WORDS
        written = 0
        print(f"Generating {size_mb} MB of sensible words...")
        print(f"Target file: {output_file}")
        
        with open(output_file, 'w', encoding='utf-8') as f:
            last_progress = 0
            while written < target_size:
                # Generate a word
                word = random.choice(words)
                text_to_write = word + ' '
                
                # Check if adding this word would exceed target
                text_bytes = text_to_write.encode('utf-8')
                if written + len(text_bytes) > target_size:
                    # Fill remaining with spaces if needed
                    remaining = int(target_size - written)
                    if remaining > 0:
                        f.write(' ' * remaining)
                    written = target_size
                    break
                
                f.write(text_to_write)
                written += len(text_bytes)
                
                # Progress indicator every 10%
                progress = (written / target_size) * 100
                if progress - last_progress >= 10:
                    print(f"Progress: {progress:.1f}% ({written / (1024*1024):.2f} MB)")
                    last_progress = progress
    else:
        chunks_needed = int(target_size // chunk_size)
        
        text_type = 'random' if random_text else 'repetitive'
        print(f"Generating {size_mb} MB of {text_type} text...")
        print(f"Target file: {output_file}")
        
        written = 0
        with open(output_file, 'w', encoding='utf-8') as f:
            for i in range(chunks_needed):
                if random_text:
                    # Generate random chunk
                    chunk = ''.join(random.choice(chars) for _ in range(chunk_size))
                    f.write(chunk)
                else:
                    f.write(pattern)
                written += chunk_size
                
                # Progress indicator every 10%
                progress_interval = max(1, int(chunks_needed // 10))
                if (i + 1) % progress_interval == 0:
                    progress = (written / target_size) * 100
                    print(f"Progress: {progress:.1f}% ({written / (1024*1024):.2f} MB)")
        
        # Fill remaining bytes if needed
        remaining = int(target_size - written)
        if remaining > 0:
            if random_text:
                # Fill with random characters
                remaining_text = ''.join(random.choice(chars) for _ in range(remaining))
                with open(output_file, 'a', encoding='utf-8') as f:
                    f.write(remaining_text)
            else:
                with open(output_file, 'ab') as f:
                    f.write(b' ' * remaining)
    
    actual_size = os.path.getsize(output_file)
    print(f"\nDone! Generated {actual_size / (1024*1024):.2f} MB")
    print(f"File: {output_file}")
    if seed is not None:
        print(f"Seed: {seed} (use --seed {seed} to regenerate this exact file)")

if __name__ == '__main__':
    # Parse arguments: python generate_text.py [filename] [size_mb] [--repetitive] [--words] [--seed SEED]
    random_text = True
    output_file = 'output.txt'
    size_mb = 1.0
    seed = None
    use_words = False
    
    if len(sys.argv) > 1:
        args = sys.argv[1:]
        
        # Check for --words flag
        if '--words' in args:
            use_words = True
            random_text = False  # Words mode overrides random_text
            args.remove('--words')
        
        # Check for --repetitive flag
        if '--repetitive' in args:
            random_text = False
            args.remove('--repetitive')
        
        # Check for --seed or -s flag
        seed_idx = -1
        if '--seed' in args:
            seed_idx = args.index('--seed')
        elif '-s' in args:
            seed_idx = args.index('-s')
        
        if seed_idx >= 0:
            if seed_idx + 1 < len(args):
                try:
                    seed = int(args[seed_idx + 1])
                    # Validate 32-bit integer range
                    if seed < -2147483648 or seed > 2147483647:
                        print(f"Error: Seed must be a 32-bit integer (-2147483648 to 2147483647)")
                        sys.exit(1)
                    # Remove seed flag and value from args
                    args.pop(seed_idx)
                    args.pop(seed_idx)
                except ValueError:
                    print(f"Error: Seed must be a 32-bit integer")
                    sys.exit(1)
            else:
                print("Error: --seed requires a value")
                sys.exit(1)
        
        if args:
            # Check if first arg is a number (size) or filename
            try:
                size_mb = float(args[0])
                output_file = args[1] if len(args) > 1 else 'output.txt'
            except ValueError:
                # First arg is filename
                output_file = args[0]
                size_mb = float(args[1]) if len(args) > 1 else 1.0
    
    generate_text_file(output_file, size_mb, random_text, seed, use_words)

