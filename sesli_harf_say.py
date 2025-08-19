def sesli_harf_say(dize):
    sesli_harfler = "aeiouöüı"
    say = sum(1 for harf in dize.lower() if harf in sesli_harfler)
    return say

dize = input("Bir dize girin: ")
say = sesli_harf_say(dize)
print(f"Dizede {say} tane sesli harf vardır.")

sesli_harf_say_lambda = lambda dize:  sum(1 for harf in dize.lower() if harf in "aeiouöüı")
say_lambda = sesli_harf_say_lambda(dize)
print(f"Dizede {say_lambda} tane sesli harf vardır.")

def sesli_harf_say_for(dize):
    sesli_harfler = "aeiouöüı"
    say = 0
    for harf in dize.lower():
        if harf in sesli_harfler:
            say += 1
            
    return say
say_for = sesli_harf_say_for(dize)

print(f"Dizede {say_for} tane sesli harf vardır.")    

def sesli_harf_say_while(dize):
    sesli_harfler = "aeiouöüı"
    say = 0
    i = 0
    while i < len(dize):
        harf = dize.lower()[i]
        if harf in sesli_harfler:
            say += 1
        i +=1
    return say

say_while = sesli_harf_say_while(dize)
print(f"Dizede {say_while} tane sesli harf vardır.")
    
    
