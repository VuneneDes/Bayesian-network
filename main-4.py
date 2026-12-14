import math
import re


def clean_text(text):
    input_text=text.lower()
    output_text=re.sub(r'[^a-z\s]', '', input_text)
    output=re.sub(r'\s+', ' ', output_text).strip()

    return output


def wordbag(textfile):

    word_count={}
    word_total=0

    with open(textfile, 'r', encoding='utf-8') as file:
        for line in file:
            cleaned_line=clean_text(line)
            words=cleaned_line.split()
            for word in words:
                word_count[word]=word_count.get(word,0) + 1
                word_total+=1
    return word_count,word_total

def build_wordbag(plays):
    model={}
    vocabulary=set()

    for play,file in plays.items():
        word_count,word_total= wordbag(file)
        model[play]= (word_count,word_total)
        vocabulary.update(word_count.keys())

    vocabulary_size=len(vocabulary)
    sentence = clean_text(input())
    words = sentence.split()

    score_list = {}
    logs={}

    for play in model:
        word_count,word_total=model[play]
        score=math.log(1/len(plays))
        for word in words:
            if word not in vocabulary:
                continue
            count=word_count.get(word,0)
            prob = (count + 1) / (word_total + vocabulary_size)
            score += math.log(prob)
        score_list[play]=score

    max_score = max(score_list.values())
    log= max_score + math.log(sum(math.exp(score - max_score) for score in score_list.values()))

    probs = {}

    for play in score_list:
        log_prob = score_list[play] - log
        prob = math.exp(log_prob)
        probs[play] = prob

    sort_prob= sorted(probs.items(), key=lambda x: x[1], reverse=True)

    for play,prob in sort_prob:
        percent= round(prob *100)
        print(play + ":" + str(percent) + "%")



if __name__ == '__main__':


    plays = {
        "The Merchant of Venice": "merchant.txt",
        "Romeo and Juliet": "romeo.txt",
        "The Tempest": "tempest.txt",
        "Much Ado About Nothing": "ado.txt",
        "Twelfth Night": "twelfth.txt",
        "Othello": "othello.txt",
        "King Lear": "lear.txt",
        "Midsummer Night’s Dream": "midsummer.txt",
        "Macbeth": "macbeth.txt",
        "Hamlet": "hamlet.txt"
    }
    build_wordbag(plays)



