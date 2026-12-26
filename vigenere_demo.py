"""2026.12.26 - v2.0: import-safe demonstrations and corrected key alignment."""
from vigenere import vigenere, Method

ORIGINAL_CIPHERTEXT = 'Wiqsfxes topo tiks ju siqumf bf csicmff! Hju uofesyebt it jaoiioi oo vhf nanr. Hju rbkndqau ks ujesg io vhf qvftsuwfggd djajt, Aof tig cicis ks cgcpoioi qvktf oudmy bpd ecmq. Jit yosmbpqk ju wffgff io vhf yiofox, Jit uwfctft bfgn ujrpyn pp tig fmqos. Jit ucbtf bpd ppe tmi bte cgnfcti vhf VV, Bpd iks qcnuu hbxe cgeo easglfusma hvpg pp tig dpqr. Iks cqolu asg amn jbomff io vhf elpueu, Jit xetv hbu bfgn mgfu kn uje iclm. C ljbasf nboee Gd ju atnefr io jit dee, Cne jit umfnlz qle uodm hbu bfgn tvudm tp vhf yamn. Wiqsfxes topo tiks ju siqumf bf csicmff! Ypw sba iu’u mjpe? Pj, dfcr, J mnfy iu nopmee hankljcr!'

def main():
    for text,key in [('HelloWorld','PHD'),('Programming Project 1','XDA')]:
        encrypted = vigenere(text,key,Method.ENCRYPT)
        print(f'Plaintext: {text}\nCiphertext: {encrypted}\nDecrypted: {vigenere(encrypted,key,Method.DECRYPT)}\n')
    key = vigenere(ORIGINAL_CIPHERTEXT,None,Method.CRACK)
    print(f'Estimated key: {key}\nPlaintext: {vigenere(ORIGINAL_CIPHERTEXT,key,Method.DECRYPT)}')

if __name__ == '__main__':
    main()
