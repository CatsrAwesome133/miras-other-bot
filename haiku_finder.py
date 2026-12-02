import nltk
from nltk.corpus import cmudict
import syllables as s


nltk.download('cmudict')
d = cmudict.dict()


# syllables - it's called haiku for a reason
def get_syllables(word):
    word = word.lower()
    if word in d:
        # Returns a list of phonemes for the first pronunciation variant
        phonemes = d[word][0]
        # Count phonemes that end with a digit (vowel stress markers)
        return len([ph for ph in phonemes if ph[-1].isdigit()])
    else:
        return None  # Word not in dictionary


def haiku_phrase(phrase):
    temp = phrase.split(' ')
    words = []
    for i in temp:
        for j in i.split('\n'):
            words.append(j)
    print(words)
    counter = 0
    syllables = 0
    temp = ""
    bar = []

    for i in range(len(words)):
        words[i] = words[i].replace("\n", "")

    for word in words:
        counter += 1

        if any(c.isalpha() for c in word) and word[0] != '<':
            temp = "".join([c for c in word if c.isalpha()])
            try:
                syllables += get_syllables(temp)
                print('with nltk:', temp, get_syllables(temp))
            except TypeError:
                # fallback with syllables
                syllables += s.estimate(temp)
                print('with syllables:', temp, s.estimate(temp))
            if syllables in [5, 12, 17]:
                bar.append(counter)
            if syllables >= 18:
                return False, ""

    if len(bar) == 3:
        print("Yep haiku")
        lines = []
        lines.append("".join([w+" " for w in words[:bar[0]]]))
        lines.append("".join([w+" " for w in words[bar[0]:bar[1]]]))
        lines.append("".join([w+" " for w in words[bar[1]:]]))
        return True, "".join([line+"\n" for line in lines])
    else: 
        print("Nop :(")
        return False, ""

if __name__ == '__main__':
    text = "HEllo!"

    print(s.estimate("ajdfnglb"))

    '''
    print(haiku_phrase("and today i had a cake"))
    print(haiku_phrase("An old silent pond,\nA frog jumps into the pond,\nSplash! Silence again. ajdfnglb"))
    print(haiku_phrase("An old silent, ponder frog jumps into the pond, Splash! Silence again."))
    print(haiku_phrase("also can't believe the\nplaceholder name is now like official"))
    print(haiku_phrase("For today like I said, that split cost us around 1m and like 25~ seconds, we could've gotten a lower time, especially with 0 home delay."))
    '''

    print(haiku_phrase("Don’t think I’ll be here this reset, arrived late from the party and a 3 hour long movie, so have not slept . :sukiBedge: "))
    print(haiku_phrase('A FEW MINS TURNED INTO AN HOUR CAUSE I COULDNT FIND A RIDE HOME AT THIS HOUR '))
    #print(get_syllables("".join([char for char in text if char.isalpha()])))