from collections import Counter

def find_lumos_step(runes_sequence):
   
    
   
    target = "LUMOS"
    target_counter = Counter(target.upper())
    
    print(f"🪄 Hermione's LUMOS Spell Challenge 🪄")
    print(f"Target spell: {target}")
    print(f"Required runes: {dict(target_counter)}")
    print(f"Rune sequence: {runes_sequence}")
    print("\n" + "="*50)
    
    
    collected_runes = Counter()
    
    print("Step-by-step rune collection:")
    
    for step, rune in enumerate(runes_sequence, 1):
       
        collected_runes[rune.upper()] += 1
        
        print(f"Step {step}: Collected '{rune}' -> Available runes: {dict(collected_runes)}")
        
      
        can_form_lumos = True
        for letter, needed_count in target_counter.items():
            if collected_runes[letter] < needed_count:
                can_form_lumos = False
                break
        
        if can_form_lumos:
            print(f"✨ SUCCESS! Can form LUMOS at step {step}!")
            
          
            used_runes = []
            remaining_runes = collected_runes.copy()
            
            for letter in target:
                used_runes.append(letter)
                remaining_runes[letter.upper()] -= 1
            
            
            remaining_runes = {k: v for k, v in remaining_runes.items() if v > 0}
            
            print(f"Used runes: {used_runes}")
            print(f"Remaining runes: {dict(remaining_runes) if remaining_runes else 'None'}")
            
            return step
        else:
           
            missing = []
            for letter, needed in target_counter.items():
                available = collected_runes[letter]
                if available < needed:
                    missing.append(f"{letter}({needed - available} more)")
            
            print(f"   Still need: {', '.join(missing)}")
    
    print(f"\n❌ Cannot form LUMOS from the given sequence!")
    return -1

def analyze_sequence_detailed(runes_sequence):
   
    target_counter = Counter("LUMOS")
    sequence_counter = Counter(runes_sequence.upper())
    
    print(f"\n📊 DETAILED ANALYSIS")
    print(f"Sequence length: {len(runes_sequence)}")
    print(f"Unique runes in sequence: {sorted(sequence_counter.keys())}")
    print(f"Rune frequency: {dict(sequence_counter)}")
    
    
    print(f"\nRequired vs Available:")
    possible = True
    for letter, needed in target_counter.items():
        available = sequence_counter[letter]
        status = "✅" if available >= needed else "❌"
        print(f"  {letter}: need {needed}, have {available} {status}")
        if available < needed:
            possible = False
    
    if possible:
        print(f"\n✅ Sequence contains enough runes to form LUMOS!")
    else:
        print(f"\n❌ Sequence doesn't have enough runes to form LUMOS!")
    
    return possible

def test_examples():
   
    
    test_cases = [
        "LMUOSX",    
        "XYLUMOSQ",  
        "SOLUMABC",    
        "ABCDEFG",    
        "lumosss",    
        "MSOLUL",     
        "ZYXWVU",     
    ]
    
    print("🧪 TESTING MULTIPLE EXAMPLES")
    print("="*60)
    
    for i, sequence in enumerate(test_cases, 1):
        print(f"\nTest Case {i}: '{sequence}'")
        result = find_lumos_step(sequence)
        analyze_sequence_detailed(sequence)
        print(f"Result: {result}")
        print("-" * 40)


if __name__ == "__main__":
   
    rune_sequence = "LMUOSX"
    
    print("🏰 Welcome to Hogwarts - Hermione's Spell Challenge! 🏰\n")
    
    
    result = find_lumos_step(rune_sequence)
    analyze_sequence_detailed(rune_sequence)
    
    print(f"\n🎯 FINAL ANSWER: {result}")
    
    if result != -1:
        print(f"Hermione can cast LUMOS after collecting {result} runes! ✨")
    else:
        print("Hermione needs to find more runes to cast LUMOS! 🔍")
    
    