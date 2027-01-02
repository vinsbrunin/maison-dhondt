"""Chiffre ou déchiffre le catalogue. Usage :
  python coffre.py ouvrir CLE dossier_source     (coffre/ -> fichiers lisibles)
  python coffre.py fermer CLE dossier_source     (fichiers lisibles -> coffre/)
Le dossier source et la clé ne doivent JAMAIS être ajoutés au dépôt public."""
import sys,os,json,glob,base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
act,cle,src=sys.argv[1:4]
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','coffre')
a=AESGCM(base64.urlsafe_b64decode(cle+'=='))
N=('cigares','accessoires','agenda','infos','pipes','magasin')
if act=='fermer':
    os.makedirs(C,exist_ok=True)
    faits=set()
    def w(n,b):
        faits.add(n);p=f'{C}/{n}.bin'
        if os.path.exists(p):  # inchangé : on garde le fichier tel quel
            o=open(p,'rb').read()
            try:
                if a.decrypt(o[:12],o[12:],None)==b:return
            except Exception:pass
        iv=os.urandom(12);open(f'{C}/{n}.bin','wb').write(iv+a.encrypt(iv,b,None))
    w('catalogue',json.dumps({k:json.load(open(f'{src}/{k}.json',encoding='utf-8')) for k in N},ensure_ascii=False,separators=(',',':')).encode())
    for f in glob.glob(src+'/cig/*.webp'):w(os.path.basename(f)[:-5],open(f,'rb').read())
    for f in glob.glob(C+'/*.bin'):
        if os.path.basename(f)[:-4] not in faits:os.remove(f)
else:
    os.makedirs(src+'/cig',exist_ok=True)
    for f in glob.glob(C+'/*.bin'):
        b=open(f,'rb').read();b=a.decrypt(b[:12],b[12:],None);n=os.path.basename(f)[:-4]
        if n=='catalogue':
            for k,v in json.loads(b).items():json.dump(v,open(f'{src}/{k}.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
        else:open(f'{src}/cig/{n}.webp','wb').write(b)
