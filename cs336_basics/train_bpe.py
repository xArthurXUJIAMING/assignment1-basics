import re
from typing import Dict, List, Tuple, Optional
from collections import Counter
GPT2_PATTERN = re.compile(r"""'(?:[sdmt]|ll|ve|re)| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+""")

def train_bpe(
    input_path:str,
    vocab_size:int,
    special_tokens:list[str],
)->Tuple[Dict[int,bytes],List[Tuple[bytes,bytes]]]:
    
#初始化 
 vocab:Dict[int,bytes]= {i:bytes([i])for i in range(256)}
 merges:list[Tuple[bytes,bytes]] = []
 
 current_id = 256
 if special_tokens:
  for token in special_tokens:
     vocab[current_id] = token.encode('utf-8')
     current_id +=1
 
 num_merges = vocab_size - current_id
 if num_merges < 0:
        raise ValueError("vocab_size 必须大于初始词表（256 + special_tokens 的数量）的大小！")

 with open(input_path ,'r',encoding='utf-8') as f:
    raw_text = f.read()
    
 if special_tokens:
     
    special_tokens = [re.escape(token) for token in special_tokens] #
         
    text_pattern = "|".join(special_tokens)
    text_chunks = [ chunk for chunk in re.split(text_pattern,raw_text) if chunk] #这里依旧是生成器表达式
 else:
     text_chunks = [raw_text]

 
 
 word_counters = Counter()
 for chunk in text_chunks:
     for match in re.finditer(GPT2_PATTERN, chunk):
         word_str = match.group
         raw_bytes = word_str.encode('utf-8')
         word_tuple = [bytes([b]) for b in raw_bytes]
         word_counters[word_tuple]+=1

 
 pair_counters = get_pair_counter(word_counters)
 
 max_pair = max(pair_counters,key = lambda p:(pair_counters[p],p))
    
         
         
 
         
         
     
     
 


      
 
 
       
         
     
    


   



 
def get_pair_counter(current_word_counters:Dict[tuple[bytes,...],int])->Dict[tuple[bytes,...],int]:

    
    pair_count = Counter()
    
    for word, count in current_word_counters.items:
        
        if len(word)<2:
          continue
        if len(word)>2:
            for pair in zip(word[:-1],word[:1]):
                pair_count[pair]+=count
                
    return pair_count
        