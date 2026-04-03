# oh my god bruh i have to translate this whole thing

import random

simple_time = {
    "ta": 0,
    "ka": 1,
    "di": 2,
    "mi": 3
}


def generate_simple_time():
    vowels = ["ta"]
    syllables = list(simple_time.keys())
    for s in syllables[1:]:
        if random.random() < 0.5:
            vowels.append(s)
    return vowels

def get_simple_duration(beat):
    syllable_duration = []
    if len(beat) == 1:
        return [4]
    for syllable in beat:
        syllable_duration.append(simple_time.get(syllable))
    syllable_duration.append(4)
    temp_list = []
    for i in range(1, len(syllable_duration)):
        # print(f"{syllable_duration[i]} - {syllable_duration[i-1]}")
        temp_list.append(syllable_duration[i]-syllable_duration[i-1])
    return temp_list

def generate_simple_measure(numerator):
    measure = []
    for _ in range(numerator):
        beat = generate_simple_time()
        durations = get_simple_duration(beat)
        measure.append(list(zip(beat, durations)))
    return measure

def generate_simple_part(bars, numerator):
    part = []
    for _ in range(bars):
        part.append(generate_simple_measure(numerator))
    return part


print(generate_simple_part(4,4))