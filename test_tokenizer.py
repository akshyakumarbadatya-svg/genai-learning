import tiktoken
enc = tiktoken.get_encoding('cl100k_base')
# get_encoding :it loads the specific rulebook for the model u choose It maps words and parts of words to their exact numerical ideas so the tokenizer knows how to breakdown text for that specific model

tokens = enc.encode("i'm learning Generative AI")
print(tokens)
print(len(tokens))
# ! Decode translates tokens into string
print(enc.decode(tokens))
# bytes_list = [t for t in tokens]
    
# print(enc.decode_single_token_bytes(t))
for t in tokens:
    print(enc.decode_single_token_bytes(t))
    
#! Syntax: decode_single_token_bytes(Single value) #not a list

 
    