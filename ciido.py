import sys

def engine():
    if len(sys.argv) < 2:
        print("Ciido Code: Fadlan sii faylka .ciido")
        return
    
    try:
        with open(sys.argv[1], 'r', encoding='utf-8') as f:
            xogta = {}
            for line in f:
                line = line.strip()
                if not line or line.startswith('//'): continue
                
                if " waa " in line:
                    fure, qiimo = line.split(" waa ", 1)
                    xogta[fure.strip()] = qiimo.strip().replace('"', '')
                elif line.startswith("daabac "):
                    nuxur = line[7:].strip()
                    print(xogta.get(nuxur, nuxur.replace('"', '')))
    except Exception as e:
        print(f"Cilad: {e}")

if __name__ == "__main__":
    engine()
